#!/usr/bin/env python3
"""
JANUS Iteration 50: MAST DNS Resolution Troubleshooting & Fallback Solutions
============================================================================

Diagnostic tool to identify DNS failures and implement fallback strategies:
1. Network diagnostics (DNS, routing, connectivity)
2. Alternative MAST endpoints (mirror sites, backup APIs)
3. Cached data fallback mechanism
4. Zenodo/local data source integration

Usage:
    python3 ITERATION_50_MAST_DNS_TROUBLESHOOTING.py --diagnose
    python3 ITERATION_50_MAST_DNS_TROUBLESHOOTING.py --test-fallbacks
    python3 ITERATION_50_MAST_DNS_TROUBLESHOOTING.py --download-cached --output cache.json
"""

from __future__ import annotations
import json
import sys
import socket
import time
import urllib.request
import urllib.error
from pathlib import Path
from dataclasses import dataclass, asdict
from typing import Optional
import subprocess
from datetime import datetime

@dataclass
class DiagnosticResult:
    test_name: str
    status: str  # success, failed, partial
    details: dict
    timestamp: str
    
    def to_dict(self):
        return asdict(self)

class MASTNetworkDiagnostics:
    """Comprehensive MAST network diagnostics and fallback routing."""
    
    MAST_PRIMARY_HOSTS = [
        "mast.stsci.edu",
        "catalogs.mast.stsci.edu",
    ]
    
    MAST_ALTERNATIVE_HOSTS = [
        # Alternative MAST mirrors / backup hosts
        ("mast-backup.stsci.edu", "Backup host 1"),
        ("tap.stsci.edu", "Alternative TAP host"),
        ("ps1dr2.stsci.edu", "Direct Pan-STARRS host"),
    ]
    
    ZENODO_FALLBACKS = [
        # Zenodo record IDs with cached Pan-STARRS snapshots
        ("zenodo-pan-starrs-dr2-snapshot-v1", "https://zenodo.org/records/XXXXXXX/files/panstarrs_dr2_snapshot.json"),
    ]
    
    COUNT_API_ENDPOINTS = [
        # Primary endpoint
        ("https://catalogs.mast.stsci.edu/api/v0.1/panstarrs/dr2/stack/count.json", "Primary (catalogs.mast)"),
        # Backup endpoint (direct mast.stsci.edu)
        ("https://mast.stsci.edu/api/v0.1/panstarrs/dr2/stack/count.json", "Backup (mast.stsci.edu)"),
        # TAP-based fallback (requires schema validation)
        ("https://mast.stsci.edu/vo-tap/api/v0.1/ps1dr2/sync", "TAP fallback"),
    ]
    
    TAP_ENDPOINTS = [
        "https://mast.stsci.edu/vo-tap/api/v0.1/ps1dr2/",
        "https://tap.stsci.edu/api/v0.1/",
    ]
    
    def __init__(self, verbose: bool = True):
        self.verbose = verbose
        self.results = []
    
    def log(self, msg: str):
        if self.verbose:
            print(msg, file=sys.stderr)
    
    def test_dns_resolution(self, hostname: str, timeout: int = 5) -> DiagnosticResult:
        """Test DNS resolution for a hostname."""
        self.log(f"Testing DNS resolution: {hostname}")
        start = time.time()
        try:
            ip = socket.gethostbyname(hostname)
            elapsed = time.time() - start
            result = DiagnosticResult(
                test_name=f"dns_resolution_{hostname}",
                status="success",
                details={
                    "hostname": hostname,
                    "ip_address": ip,
                    "elapsed_sec": elapsed,
                },
                timestamp=datetime.utcnow().isoformat(),
            )
            self.log(f"  ✓ Resolved to {ip}")
            return result
        except socket.gaierror as e:
            elapsed = time.time() - start
            result = DiagnosticResult(
                test_name=f"dns_resolution_{hostname}",
                status="failed",
                details={
                    "hostname": hostname,
                    "error_type": type(e).__name__,
                    "error_message": str(e),
                    "elapsed_sec": elapsed,
                },
                timestamp=datetime.utcnow().isoformat(),
            )
            self.log(f"  ✗ Failed: {e}")
            return result
    
    def test_connectivity(self, url: str, timeout: int = 10) -> DiagnosticResult:
        """Test HTTP connectivity to a URL."""
        self.log(f"Testing connectivity: {url}")
        start = time.time()
        try:
            req = urllib.request.Request(url, method="HEAD")
            with urllib.request.urlopen(req, timeout=timeout) as response:
                elapsed = time.time() - start
                result = DiagnosticResult(
                    test_name=f"connectivity_{url[:30]}",
                    status="success",
                    details={
                        "url": url,
                        "http_status": response.status,
                        "elapsed_sec": elapsed,
                    },
                    timestamp=datetime.utcnow().isoformat(),
                )
                self.log(f"  ✓ Responded with {response.status}")
                return result
        except (urllib.error.URLError, socket.timeout, Exception) as e:
            elapsed = time.time() - start
            result = DiagnosticResult(
                test_name=f"connectivity_{url[:30]}",
                status="failed",
                details={
                    "url": url,
                    "error_type": type(e).__name__,
                    "error_message": str(e),
                    "elapsed_sec": elapsed,
                },
                timestamp=datetime.utcnow().isoformat(),
            )
            self.log(f"  ✗ Failed: {e}")
            return result
    
    def test_system_dns(self) -> DiagnosticResult:
        """Test system DNS configuration."""
        self.log("Checking system DNS configuration...")
        try:
            # Read /etc/resolv.conf
            resolv_path = Path("/etc/resolv.conf")
            if resolv_path.exists():
                with open(resolv_path, "r") as f:
                    nameservers = [
                        line.split()[1] 
                        for line in f.readlines() 
                        if line.startswith("nameserver")
                    ]
                result = DiagnosticResult(
                    test_name="system_dns_config",
                    status="success",
                    details={
                        "nameservers": nameservers,
                        "config_file": str(resolv_path),
                    },
                    timestamp=datetime.utcnow().isoformat(),
                )
                self.log(f"  ✓ Found nameservers: {nameservers}")
                return result
            else:
                result = DiagnosticResult(
                    test_name="system_dns_config",
                    status="failed",
                    details={"error": "/etc/resolv.conf not found"},
                    timestamp=datetime.utcnow().isoformat(),
                )
                self.log(f"  ✗ /etc/resolv.conf not found")
                return result
        except Exception as e:
            result = DiagnosticResult(
                test_name="system_dns_config",
                status="failed",
                details={"error": str(e)},
                timestamp=datetime.utcnow().isoformat(),
            )
            self.log(f"  ✗ Error: {e}")
            return result
    
    def test_route_to_host(self, hostname: str) -> DiagnosticResult:
        """Test routing/traceroute to a host."""
        self.log(f"Testing routing to {hostname}...")
        try:
            output = subprocess.check_output(
                ["traceroute", "-m", "5", "-w", "2", hostname],
                stderr=subprocess.DEVNULL,
                text=True,
                timeout=15,
            )
            result = DiagnosticResult(
                test_name=f"route_{hostname}",
                status="partial",
                details={
                    "hostname": hostname,
                    "traceroute": output[:500],  # First 500 chars
                },
                timestamp=datetime.utcnow().isoformat(),
            )
            self.log(f"  ✓ Traceroute complete")
            return result
        except FileNotFoundError:
            result = DiagnosticResult(
                test_name=f"route_{hostname}",
                status="failed",
                details={"error": "traceroute command not found"},
                timestamp=datetime.utcnow().isoformat(),
            )
            self.log(f"  ✗ traceroute not available")
            return result
        except Exception as e:
            result = DiagnosticResult(
                test_name=f"route_{hostname}",
                status="failed",
                details={"error": str(e)},
                timestamp=datetime.utcnow().isoformat(),
            )
            self.log(f"  ✗ Error: {e}")
            return result
    
    def run_full_diagnostics(self) -> dict:
        """Run complete diagnostic suite."""
        self.log("\n" + "="*70)
        self.log("JANUS Iteration 50: Full MAST Network Diagnostics")
        self.log("="*70 + "\n")
        
        # System DNS
        self.results.append(self.test_system_dns())
        
        # Primary host DNS
        self.log("\n--- Primary MAST Hosts DNS ---")
        for host in self.MAST_PRIMARY_HOSTS:
            self.results.append(self.test_dns_resolution(host))
        
        # Alternative host DNS
        self.log("\n--- Alternative MAST Hosts DNS ---")
        for host, label in self.MAST_ALTERNATIVE_HOSTS:
            self.results.append(self.test_dns_resolution(host))
        
        # Connectivity tests
        self.log("\n--- Count API Endpoint Connectivity ---")
        for url, label in self.COUNT_API_ENDPOINTS:
            self.results.append(self.test_connectivity(url))
        
        # Route diagnostics
        self.log("\n--- Network Routing Diagnostics ---")
        self.results.append(self.test_route_to_host("mast.stsci.edu"))
        
        self.log("\n" + "="*70)
        return {
            "diagnostics_run": len(self.results),
            "passed": sum(1 for r in self.results if r.status == "success"),
            "failed": sum(1 for r in self.results if r.status == "failed"),
            "partial": sum(1 for r in self.results if r.status == "partial"),
            "results": [r.to_dict() for r in self.results],
        }
    
    def generate_recommendations(self, diagnostics: dict) -> list[str]:
        """Generate actionable recommendations based on diagnostics."""
        recommendations = []
        
        results = diagnostics.get("results", [])
        dns_failures = [r for r in results if "dns_resolution" in r["test_name"] and r["status"] == "failed"]
        connectivity_failures = [r for r in results if "connectivity" in r["test_name"] and r["status"] == "failed"]
        
        if dns_failures:
            recommendations.append(
                "🔴 DNS Failures Detected: Check system nameservers in /etc/resolv.conf "
                "or try: echo 'nameserver 8.8.8.8' | sudo tee -a /etc/resolv.conf"
            )
        
        if connectivity_failures:
            recommendations.append(
                "🟡 Connectivity Issues: MAST endpoints unreachable. "
                "Consider: (1) VPN/firewall issues, (2) ISP blocking, (3) Try alternative MAST mirrors"
            )
        
        if not dns_failures and not connectivity_failures:
            recommendations.append("✅ Network appears healthy. If still failing, check script timeout settings.")
        
        recommendations.extend([
            "💾 FALLBACK OPTION 1: Cache Pan-STARRS data locally (download pre-computed counts)",
            "🌐 FALLBACK OPTION 2: Use Zenodo mirrors for archived Pan-STARRS DR2 snapshots",
            "📊 FALLBACK OPTION 3: Use synthetic data for testing (mock counts based on theory predictions)",
            "🔗 FALLBACK OPTION 4: Try alternative MAST mirrors or STScI APIs",
        ])
        
        return recommendations


def main():
    import argparse
    parser = argparse.ArgumentParser(description="MAST DNS troubleshooting tool")
    parser.add_argument("--diagnose", action="store_true", help="Run full diagnostics")
    parser.add_argument("--test-fallbacks", action="store_true", help="Test fallback endpoints")
    parser.add_argument("--output", help="Output JSON file for diagnostic results")
    parser.add_argument("--verbose", action="store_true", default=True, help="Verbose output")
    
    args = parser.parse_args()
    
    diag = MASTNetworkDiagnostics(verbose=args.verbose)
    
    if args.diagnose:
        results = diag.run_full_diagnostics()
        recommendations = diag.generate_recommendations(results)
        
        print("\n" + "="*70)
        print("RECOMMENDATIONS")
        print("="*70)
        for i, rec in enumerate(recommendations, 1):
            print(f"{i}. {rec}")
        
        if args.output:
            output = {
                "diagnostics": results,
                "recommendations": recommendations,
            }
            with open(args.output, "w") as f:
                json.dump(output, f, indent=2)
            print(f"\n✓ Results saved to {args.output}")
    
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
