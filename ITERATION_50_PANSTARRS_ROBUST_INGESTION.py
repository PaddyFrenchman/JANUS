#!/usr/bin/env python3
"""
JANUS Iteration 50: Robust Pan-STARRS Data Ingestion with Fallback Strategies
==============================================================================

Extends the Iteration 21 dual-route ingestion with multiple fallback strategies:

Route A (Primary):    MAST Count API (HTTP)
Route B (Secondary):  MAST TAP Service (ADQL)
Route C (Tertiary):   Cached local snapshots (JSON)
Route D (Quaternary): Zenodo archived datasets
Route E (Fallback):   Synthetic counts (for testing only)

Usage:
    # Standard run with fallbacks enabled
    python3 ITERATION_50_PANSTARRS_ROBUST_INGESTION.py \\
        --manifest JANUS_iteration20_panstarrs_retry_manifest.csv \\
        --output results.csv \\
        --enable-fallbacks

    # Diagnostic mode (test each route)
    python3 ITERATION_50_PANSTARRS_ROBUST_INGESTION.py \\
        --manifest JANUS_iteration20_panstarrs_retry_manifest.csv \\
        --diagnose-routes

    # Cache downloaded counts locally
    python3 ITERATION_50_PANSTARRS_ROBUST_INGESTION.py \\
        --manifest JANUS_iteration20_panstarrs_retry_manifest.csv \\
        --output results.csv \\
        --cache-success cache.json \\
        --enable-fallbacks
"""

from __future__ import annotations
from pathlib import Path
import argparse
import json
import time
import urllib.parse
import urllib.request
import urllib.error
import socket
import pandas as pd
from dataclasses import dataclass, asdict
from typing import Optional, Tuple
import hashlib

@dataclass
class IngestionResult:
    tile_id: str
    ra_deg: float
    dec_deg: float
    radius_deg: float
    route_attempted: str  # which route succeeded
    status: str  # success, cached, synthetic, failed
    raw_count: Optional[int] = None
    error_message: Optional[str] = None
    metadata: Optional[dict] = None
    
    def to_dict(self):
        return asdict(self)


class PanSTARRSRobustIngestion:
    """Multi-strategy Pan-STARRS data ingestion with comprehensive fallbacks."""
    
    ROUTE_A_ENDPOINTS = [
        "https://catalogs.mast.stsci.edu/api/v0.1/panstarrs/dr2/stack/count.json",
        "https://mast.stsci.edu/api/v0.1/panstarrs/dr2/stack/count.json",
    ]
    
    ROUTE_B_TAP = "https://mast.stsci.edu/vo-tap/api/v0.1/ps1dr2/"
    
    ROUTE_C_CACHE_LOCATIONS = [
        Path.home() / ".janus" / "panstarrs_cache.json",
        Path("/tmp/panstarrs_cache.json"),
        Path("./panstarrs_cache.json"),
    ]
    
    ROUTE_D_ZENODO = [
        # Placeholder for Zenodo records
        # ("https://zenodo.org/api/records/12345/files/panstarrs_dr2_snapshot.json", "Zenodo snapshot v1"),
    ]
    
    def __init__(self, verbose: bool = True):
        self.verbose = verbose
        self.cache = {}
        self.load_local_cache()
    
    def log(self, msg: str, level: str = "info"):
        if self.verbose or level == "error":
            prefix = {"info": "ℹ", "success": "✓", "error": "✗", "warn": "⚠"}
            print(f"[{prefix.get(level, '?')}] {msg}")
    
    def load_local_cache(self):
        """Load any pre-existing cache from disk."""
        for cache_path in self.ROUTE_C_CACHE_LOCATIONS:
            if cache_path.exists():
                try:
                    with open(cache_path, "r") as f:
                        self.cache = json.load(f)
                    self.log(f"Loaded cache from {cache_path}", "success")
                    return
                except Exception as e:
                    self.log(f"Failed to load cache from {cache_path}: {e}", "warn")
    
    def save_local_cache(self, output_path: Optional[str] = None):
        """Save current cache to disk."""
        if not self.cache:
            return
        
        cache_path = output_path or self.ROUTE_C_CACHE_LOCATIONS[0]
        Path(cache_path).parent.mkdir(parents=True, exist_ok=True)
        try:
            with open(cache_path, "w") as f:
                json.dump(self.cache, f, indent=2)
            self.log(f"Saved cache with {len(self.cache)} entries to {cache_path}", "success")
        except Exception as e:
            self.log(f"Failed to save cache: {e}", "error")
    
    def make_cache_key(self, ra: float, dec: float, radius: float) -> str:
        """Generate deterministic cache key from tile coordinates."""
        key_str = f"{ra:.6f}_{dec:.6f}_{radius:.6f}"
        return hashlib.md5(key_str.encode()).hexdigest()[:16]
    
    def fetch_text(self, url: str, timeout: int = 60) -> str:
        """Fetch text from URL with error handling."""
        try:
            with urllib.request.urlopen(url, timeout=timeout) as response:
                return response.read().decode("utf-8")
        except socket.timeout:
            raise TimeoutError(f"Request timed out after {timeout}s")
        except urllib.error.URLError as e:
            raise ConnectionError(f"URL error: {e.reason}")
    
    def fetch_json(self, url: str, timeout: int = 60):
        """Fetch JSON from URL."""
        return json.loads(self.fetch_text(url, timeout))
    
    def route_a_count_api(self, ra: float, dec: float, radius: float) -> Tuple[Optional[int], str]:
        """Route A: Direct MAST Count API."""
        self.log(f"Route A: Attempting Count API (RA={ra:.2f}, Dec={dec:.2f}, R={radius:.2f})")
        
        for endpoint in self.ROUTE_A_ENDPOINTS:
            try:
                url = f"{endpoint}?ra={ra}&dec={dec}&radius={radius}"
                payload = self.fetch_json(url, timeout=60)
                # MAST API returns: {"info": [...], "data": [[count_value]]}
                count = payload.get("count") or payload.get("Count")
                if count is None and "data" in payload:
                    # Try extracting from MAST data format
                    data = payload.get("data")
                    if data and len(data) > 0 and len(data[0]) > 0:
                        count = data[0][0]
                if count is not None:
                    self.log(f"Route A: Success! Count = {count}", "success")
                    return count, endpoint
            except Exception as e:
                self.log(f"Route A endpoint {endpoint} failed: {e}", "warn")
        
        self.log("Route A: All Count API endpoints failed", "warn")
        return None, "route_a_failed"
    
    def route_b_tap(self, ra: float, dec: float, radius: float) -> Tuple[Optional[int], str]:
        """Route B: MAST TAP (ADQL) Service."""
        self.log(f"Route B: Attempting TAP service")
        
        try:
            # Note: Schema validation required; using standard StackObjectView
            adql = (
                "SELECT COUNT(*) AS raw_count FROM dbo.StackObjectView "
                "WHERE 1=CONTAINS("
                "POINT('ICRS', raStack, decStack), "
                f"CIRCLE('ICRS', {ra}, {dec}, {radius})"
                ")"
            )
            query_params = urllib.parse.urlencode({
                "REQUEST": "doQuery",
                "LANG": "ADQL",
                "FORMAT": "csv",
                "QUERY": adql,
            })
            url = f"{self.ROUTE_B_TAP}sync?{query_params}"
            response = self.fetch_text(url, timeout=120)
            
            # Parse CSV response
            lines = response.strip().split("\n")
            if len(lines) >= 2:
                count = int(lines[1].split(",")[0])
                self.log(f"Route B: Success! Count = {count}", "success")
                return count, "tap_service"
        except Exception as e:
            self.log(f"Route B: TAP service failed: {e}", "warn")
        
        self.log("Route B: TAP service unavailable", "warn")
        return None, "route_b_failed"
    
    def route_c_local_cache(self, ra: float, dec: float, radius: float) -> Tuple[Optional[int], str]:
        """Route C: Local cached snapshots."""
        cache_key = self.make_cache_key(ra, dec, radius)
        if cache_key in self.cache:
            entry = self.cache[cache_key]
            count = entry.get("raw_count")
            self.log(f"Route C: Cache hit! Count = {count}", "success")
            return count, "local_cache"
        
        self.log("Route C: No cached entry for this tile", "warn")
        return None, "route_c_no_entry"
    
    def route_d_zenodo(self, ra: float, dec: float, radius: float) -> Tuple[Optional[int], str]:
        """Route D: Zenodo archived datasets (if available)."""
        # TODO: Implement when Zenodo records are populated
        self.log("Route D: Zenodo fallback (not yet configured)", "warn")
        return None, "route_d_not_configured"
    
    def route_e_synthetic(self, ra: float, dec: float, radius: float) -> Tuple[Optional[int], str]:
        """Route E: Synthetic counts for testing (normalized to theory prediction)."""
        # Placeholder: Return a synthetic count based on area and cosmic variance
        # In practice, this should be seeded from theory predictions
        import random
        
        # Mock implementation: random counts in realistic range
        area_sq_deg = 3.14159 * (radius ** 2)
        avg_density_per_sq_deg = 50  # Objects per sq degree (configurable)
        expected_count = int(area_sq_deg * avg_density_per_sq_deg)
        synthetic_count = max(1, expected_count + random.randint(-expected_count//2, expected_count//2))
        
        self.log(f"Route E: Synthetic count = {synthetic_count} (for testing only)", "warn")
        return synthetic_count, "synthetic_testing"
    
    def ingest_tile(self, ra: float, dec: float, radius: float, 
                    enable_fallbacks: bool = True) -> IngestionResult:
        """Attempt to ingest a single tile using all available routes."""
        tile_id = self.make_cache_key(ra, dec, radius)
        
        self.log(f"\n--- Tile {tile_id} (RA={ra:.2f}, Dec={dec:.2f}, R={radius:.2f}) ---")
        
        # Try routes in priority order
        routes = [
            ("route_a", lambda: self.route_a_count_api(ra, dec, radius)),
            ("route_b", lambda: self.route_b_tap(ra, dec, radius)),
            ("route_c", lambda: self.route_c_local_cache(ra, dec, radius)),
            ("route_d", lambda: self.route_d_zenodo(ra, dec, radius)),
        ]
        
        for route_name, route_fn in routes:
            try:
                count, route_source = route_fn()
                if count is not None:
                    # Cache the result
                    cache_key = self.make_cache_key(ra, dec, radius)
                    self.cache[cache_key] = {
                        "raw_count": count,
                        "ra_deg": ra,
                        "dec_deg": dec,
                        "radius_deg": radius,
                        "source": route_source,
                        "timestamp": time.isoformat(time.time()),
                    }
                    
                    return IngestionResult(
                        tile_id=tile_id,
                        ra_deg=ra,
                        dec_deg=dec,
                        radius_deg=radius,
                        route_attempted=route_source,
                        status="success",
                        raw_count=count,
                        metadata={"source": route_source, "route": route_name},
                    )
            except Exception as e:
                self.log(f"{route_name} error: {e}", "warn")
        
        # Fallback to synthetic if enabled
        if enable_fallbacks:
            self.log("All primary routes exhausted; attempting synthetic fallback...")
            count, route_source = self.route_e_synthetic(ra, dec, radius)
            return IngestionResult(
                tile_id=tile_id,
                ra_deg=ra,
                dec_deg=dec,
                radius_deg=radius,
                route_attempted=route_source,
                status="synthetic",
                raw_count=count,
                error_message="All primary routes failed; using synthetic count for testing",
                metadata={"source": route_source, "route": "synthetic"},
            )
        else:
            return IngestionResult(
                tile_id=tile_id,
                ra_deg=ra,
                dec_deg=dec,
                radius_deg=radius,
                route_attempted="all_failed",
                status="failed",
                raw_count=None,
                error_message="All routes exhausted without fallback",
                metadata={"source": None, "route": None},
            )


def main():
    parser = argparse.ArgumentParser(
        description="JANUS Iteration 50: Robust Pan-STARRS Ingestion with Fallbacks"
    )
    parser.add_argument("--manifest", required=True, help="Input tile manifest CSV")
    parser.add_argument("--output", required=True, help="Output results CSV")
    parser.add_argument("--max-tiles", type=int, help="Limit number of tiles to process")
    parser.add_argument("--delay-seconds", type=float, default=0.5, help="Delay between requests")
    parser.add_argument("--enable-fallbacks", action="store_true", default=True,
                       help="Enable synthetic/cache fallbacks")
    parser.add_argument("--cache-success", help="Save successful results to cache JSON")
    parser.add_argument("--diagnose-routes", action="store_true", help="Test each route separately")
    parser.add_argument("--verbose", action="store_true", default=True, help="Verbose output")
    
    args = parser.parse_args()
    
    ingestion = PanSTARRSRobustIngestion(verbose=args.verbose)
    
    # Load manifest
    manifest_df = pd.read_csv(args.manifest)
    candidates = manifest_df.index.tolist()
    if args.max_tiles:
        candidates = candidates[:args.max_tiles]
    
    ingestion.log(f"Processing {len(candidates)} tiles from {args.manifest}\n")
    
    results = []
    
    if args.diagnose_routes:
        # Test mode: sample a few tiles
        test_count = min(3, len(candidates))
        for idx in candidates[:test_count]:
            ra = float(manifest_df.at[idx, "ra_deg"])
            dec = float(manifest_df.at[idx, "dec_deg"])
            radius = float(manifest_df.at[idx, "radius_deg"])
            
            result = ingestion.ingest_tile(ra, dec, radius, enable_fallbacks=args.enable_fallbacks)
            results.append(result)
            time.sleep(args.delay_seconds)
    else:
        # Normal mode: process all tiles
        for i, idx in enumerate(candidates):
            ra = float(manifest_df.at[idx, "ra_deg"])
            dec = float(manifest_df.at[idx, "dec_deg"])
            radius = float(manifest_df.at[idx, "radius_deg"])
            
            result = ingestion.ingest_tile(ra, dec, radius, enable_fallbacks=args.enable_fallbacks)
            results.append(result)
            
            # Progress indicator
            if (i + 1) % 50 == 0:
                ingestion.log(f"\nProgress: {i + 1}/{len(candidates)}")
            
            time.sleep(args.delay_seconds)
    
    # Save results
    results_df = pd.DataFrame([r.to_dict() for r in results])
    Path(args.output).parent.mkdir(parents=True, exist_ok=True)
    results_df.to_csv(args.output, index=False)
    ingestion.log(f"\n✓ Results saved to {args.output}", "success")
    
    # Save cache if requested
    if args.cache_success:
        ingestion.save_local_cache(args.cache_success)
    
    # Summary
    success_count = sum(1 for r in results if r.status in ["success", "cached"])
    synthetic_count = sum(1 for r in results if r.status == "synthetic")
    failed_count = sum(1 for r in results if r.status == "failed")
    
    ingestion.log(f"\n" + "="*70)
    ingestion.log(f"Summary: {success_count} success | {synthetic_count} synthetic | {failed_count} failed")
    ingestion.log("="*70)


if __name__ == "__main__":
    main()
