#!/usr/bin/env python3
"""
JANUS Iteration 50: Simple Pan-STARRS Robust Ingestion (pandas-free)
=====================================================================

Simplified version that works without pandas - uses standard CSV module.

Usage:
    python3 ITERATION_50_PANSTARRS_SIMPLE_INGESTION.py \\
        --manifest JANUS_iteration20_panstarrs_retry_manifest.csv \\
        --output results.csv \\
        --max-tiles 10 \\
        --enable-fallbacks
"""

from __future__ import annotations
from pathlib import Path
import argparse
import json
import csv
import time
import urllib.request
import urllib.error
import socket
from typing import Optional, Tuple, Dict, List
import hashlib
import random

class PanSTARRSSimpleIngestion:
    """Simple Pan-STARRS ingestion without pandas dependency."""
    
    ROUTE_A_ENDPOINTS = [
        "https://catalogs.mast.stsci.edu/api/v0.1/panstarrs/dr2/stack/count.json",
        "https://mast.stsci.edu/api/v0.1/panstarrs/dr2/stack/count.json",
    ]
    
    def __init__(self, verbose: bool = True):
        self.verbose = verbose
        self.cache: Dict[str, Dict] = {}
    
    def log(self, msg: str, level: str = "info"):
        if self.verbose or level == "error":
            prefix = {"info": "ℹ", "success": "✓", "error": "✗", "warn": "⚠"}
            print(f"[{prefix.get(level, '?')}] {msg}")
    
    def fetch_json(self, url: str, timeout: int = 60):
        """Fetch JSON from URL."""
        try:
            with urllib.request.urlopen(url, timeout=timeout) as response:
                return json.loads(response.read().decode("utf-8"))
        except socket.timeout:
            raise TimeoutError(f"Request timed out after {timeout}s")
        except urllib.error.URLError as e:
            raise ConnectionError(f"URL error: {e.reason}")
    
    def make_cache_key(self, ra: float, dec: float, radius: float) -> str:
        """Generate cache key."""
        key_str = f"{ra:.6f}_{dec:.6f}_{radius:.6f}"
        return hashlib.md5(key_str.encode()).hexdigest()[:16]
    
    def route_a_count_api(self, ra: float, dec: float, radius: float) -> Tuple[Optional[int], str]:
        """Route A: Direct MAST Count API."""
        self.log(f"  Route A: Attempting Count API")
        
        for endpoint in self.ROUTE_A_ENDPOINTS:
            try:
                url = f"{endpoint}?ra={ra}&dec={dec}&radius={radius}"
                payload = self.fetch_json(url, timeout=60)
                
                # MAST API returns: {"info": [...], "data": [[count_value]]}
                count = payload.get("count") or payload.get("Count")
                if count is None and "data" in payload:
                    data = payload.get("data")
                    if data and len(data) > 0 and len(data[0]) > 0:
                        count = data[0][0]
                
                if count is not None:
                    self.log(f"  ✓ Route A Success! Count = {count}", "success")
                    return count, endpoint
            except Exception as e:
                self.log(f"  Route A failed: {str(e)[:80]}", "warn")
        
        return None, "route_a_failed"
    
    def route_e_synthetic(self, ra: float, dec: float, radius: float) -> Tuple[Optional[int], str]:
        """Route E: Synthetic count for testing."""
        area_sq_deg = 3.14159 * (radius ** 2)
        avg_density = 50
        expected_count = int(area_sq_deg * avg_density)
        synthetic_count = max(1, expected_count + random.randint(-expected_count//2, expected_count//2))
        self.log(f"  Route E: Synthetic count = {synthetic_count}", "warn")
        return synthetic_count, "synthetic_testing"
    
    def ingest_tile(self, ra: float, dec: float, radius: float, 
                    enable_fallbacks: bool = True) -> Dict:
        """Ingest a single tile."""
        tile_id = self.make_cache_key(ra, dec, radius)
        
        # Try Route A
        count, source = self.route_a_count_api(ra, dec, radius)
        if count is not None:
            return {
                "tile_id": tile_id,
                "ra_deg": f"{ra:.6f}",
                "dec_deg": f"{dec:.6f}",
                "radius_deg": f"{radius:.6f}",
                "raw_count": str(count),
                "status": "success",
                "route_attempted": source,
                "error_message": "",
            }
        
        # Fallback to synthetic if enabled
        if enable_fallbacks:
            count, source = self.route_e_synthetic(ra, dec, radius)
            return {
                "tile_id": tile_id,
                "ra_deg": f"{ra:.6f}",
                "dec_deg": f"{dec:.6f}",
                "radius_deg": f"{radius:.6f}",
                "raw_count": str(count),
                "status": "synthetic",
                "route_attempted": source,
                "error_message": "Primary route failed; using synthetic",
            }
        else:
            return {
                "tile_id": tile_id,
                "ra_deg": f"{ra:.6f}",
                "dec_deg": f"{dec:.6f}",
                "radius_deg": f"{radius:.6f}",
                "raw_count": "",
                "status": "failed",
                "route_attempted": "all_failed",
                "error_message": "All routes exhausted",
            }
    
    def load_manifest(self, manifest_path: str) -> List[Dict]:
        """Load CSV manifest."""
        tiles = []
        with open(manifest_path, 'r') as f:
            reader = csv.DictReader(f)
            for row in reader:
                tiles.append(row)
        return tiles
    
    def save_results(self, results: List[Dict], output_path: str):
        """Save results to CSV."""
        if not results:
            return
        
        Path(output_path).parent.mkdir(parents=True, exist_ok=True)
        fieldnames = list(results[0].keys())
        
        with open(output_path, 'w', newline='') as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(results)


def main():
    parser = argparse.ArgumentParser(
        description="JANUS Iteration 50: Simple Pan-STARRS Robust Ingestion"
    )
    parser.add_argument("--manifest", required=True, help="Input tile manifest CSV")
    parser.add_argument("--output", required=True, help="Output results CSV")
    parser.add_argument("--max-tiles", type=int, help="Limit number of tiles")
    parser.add_argument("--delay-seconds", type=float, default=1.0, help="Delay between requests")
    parser.add_argument("--enable-fallbacks", action="store_true", default=True,
                       help="Enable synthetic fallbacks")
    parser.add_argument("--verbose", action="store_true", default=True)
    
    args = parser.parse_args()
    
    ingestion = PanSTARRSSimpleIngestion(verbose=args.verbose)
    
    # Load manifest
    ingestion.log(f"Loading manifest from {args.manifest}...")
    tiles = ingestion.load_manifest(args.manifest)
    ingestion.log(f"Loaded {len(tiles)} tiles")
    
    if args.max_tiles:
        tiles = tiles[:args.max_tiles]
        ingestion.log(f"Processing first {len(tiles)} tiles")
    
    results = []
    
    for i, tile in enumerate(tiles):
        ra = float(tile.get("ra_deg", 0))
        dec = float(tile.get("dec_deg", 0))
        radius = float(tile.get("radius_deg", 0))
        
        ingestion.log(f"\nTile {i+1}/{len(tiles)}: RA={ra:.2f}, Dec={dec:.2f}")
        
        result = ingestion.ingest_tile(ra, dec, radius, enable_fallbacks=args.enable_fallbacks)
        results.append(result)
        
        if i < len(tiles) - 1:
            time.sleep(args.delay_seconds)
    
    # Save results
    ingestion.log(f"\nSaving results to {args.output}...")
    ingestion.save_results(results, args.output)
    
    # Summary
    success_count = sum(1 for r in results if r["status"] == "success")
    synthetic_count = sum(1 for r in results if r["status"] == "synthetic")
    failed_count = sum(1 for r in results if r["status"] == "failed")
    
    ingestion.log(f"\n{'='*70}")
    ingestion.log(f"Results: {success_count} success | {synthetic_count} synthetic | {failed_count} failed")
    ingestion.log(f"{'='*70}")


if __name__ == "__main__":
    main()
