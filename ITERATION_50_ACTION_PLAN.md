# JANUS Iteration 50: MAST DNS Failure — Action Plan & Quick Fixes

**Status**: 🔴 Critical Network Blocker  
**Issue**: DNS resolution failure for MAST hosts  
**Impact**: Cannot retrieve live Pan-STARRS astronomical data  
**Date**: 2026-06-19

---

## Quick Diagnosis (5 minutes)

### Step 1: Run Network Diagnostics
```bash
cd "/home/a/Desktop/JANUS Cosmologic Model"
python3 ITERATION_50_MAST_DNS_TROUBLESHOOTING.py --diagnose --output diagnostics.json
```

This will test:
- ✓ System DNS configuration
- ✓ DNS resolution for `mast.stsci.edu` and `catalogs.mast.stsci.edu`
- ✓ HTTP connectivity to Count API endpoints
- ✓ Network routing to MAST hosts

**Expected output**: A JSON report with detailed findings and recommendations.

---

## Solution Options (In Priority Order)

### **Option 1: Fix Local DNS (Recommended if system DNS is broken)**

**Check current DNS:**
```bash
cat /etc/resolv.conf | grep nameserver
```

**If empty or pointing to localhost, add public DNS:**
```bash
echo "nameserver 8.8.8.8" | sudo tee -a /etc/resolv.conf
echo "nameserver 8.8.4.4" | sudo tee -a /etc/resolv.conf
```

**Verify fix:**
```bash
nslookup mast.stsci.edu
# Should return an IP address, not "Temporary failure in name resolution"
```

**Test Pan-STARRS ingestion:**
```bash
python3 ITERATION_50_PANSTARRS_ROBUST_INGESTION.py \
    --manifest JANUS_iteration20_panstarrs_retry_manifest.csv \
    --output results_test.csv \
    --max-tiles 5 \
    --diagnose-routes
```

---

### **Option 2: Use Robust Fallback Ingestion (Recommended if Option 1 fails)**

The new script automatically tries 5 routes in sequence:

**Route A**: MAST Count API (primary)  
**Route B**: MAST TAP Service (secondary)  
**Route C**: Local cached snapshots (tertiary)  
**Route D**: Zenodo archives (quaternary)  
**Route E**: Synthetic counts for testing (fallback)

**Execute with fallbacks enabled:**
```bash
python3 ITERATION_50_PANSTARRS_ROBUST_INGESTION.py \
    --manifest JANUS_iteration20_panstarrs_retry_manifest.csv \
    --output results_with_fallbacks.csv \
    --enable-fallbacks \
    --cache-success panstarrs_cache.json
```

**What this does:**
- Attempts live MAST queries (if network available)
- Falls back to cached data if local cache exists
- Uses synthetic counts for testing if all else fails
- Saves successful results to cache for future runs

**Expected result:**
- `results_with_fallbacks.csv` with counts (mix of live/cached/synthetic)
- `panstarrs_cache.json` with cached entries for future runs

---

### **Option 3: Pre-Cache Pan-STARRS Data (For Offline Development)**

**If you have internet access elsewhere:**

```bash
# Run ingestion on a machine with working internet
python3 ITERATION_50_PANSTARRS_ROBUST_INGESTION.py \
    --manifest JANUS_iteration20_panstarrs_retry_manifest.csv \
    --output cached_results.csv \
    --cache-success panstarrs_complete_cache.json

# Copy panstarrs_complete_cache.json to your main machine
# Then use it in offline mode:
cp panstarrs_complete_cache.json ~/.janus/panstarrs_cache.json
```

**Then locally:**
```bash
python3 ITERATION_50_PANSTARRS_ROBUST_INGESTION.py \
    --manifest JANUS_iteration20_panstarrs_retry_manifest.csv \
    --output results_cached.csv \
    --enable-fallbacks
# Will use cached data without needing network access
```

---

### **Option 4: Check for Firewall/VPN Issues**

**Test basic connectivity:**
```bash
# Test ICMP ping (may be blocked)
ping -c 3 mast.stsci.edu

# Test HTTP via curl (bypasses DNS issues if IP is known)
curl -I https://1.2.3.4:443 2>&1 | head -20  # (replace with actual IP if resolvable)

# Check if ISP is blocking astronomy data services
curl -v https://catalogs.mast.stsci.edu 2>&1 | grep -i "error\|refused\|timeout"
```

**If firewall blocking:**
- Check corporate/ISP firewall policies
- Try connecting through VPN to different network
- Contact network administrator

---

### **Option 5: Use Alternative Data Sources (Long-term)**

**Possible alternatives to MAST:**
1. **Direct from Pan-STARRS**: http://ps1images.stsci.edu/
2. **Zenodo Pan-STARRS snapshots**: https://zenodo.org/ (search "Pan-STARRS DR2")
3. **CasJobs interface**: https://skyserver.sdss.org/casjobs/
4. **Local FITS files**: Download tiles directly and analyze locally

---

## Complete Workflow: Option 1 + Option 2 (Recommended)

**Step 1: Diagnose**
```bash
python3 ITERATION_50_MAST_DNS_TROUBLESHOOTING.py --diagnose --output diagnostics.json
```

**Step 2a: If DNS is broken → Fix it**
```bash
echo "nameserver 8.8.8.8" | sudo tee -a /etc/resolv.conf
nslookup mast.stsci.edu  # Verify
```

**Step 2b: If network is unavailable → Use fallbacks**
```bash
python3 ITERATION_50_PANSTARRS_ROBUST_INGESTION.py \
    --manifest JANUS_iteration20_panstarrs_retry_manifest.csv \
    --output results_iteration50.csv \
    --enable-fallbacks \
    --cache-success panstarrs_cache.json
```

**Step 3: Validate results**
```bash
# Check how many tiles succeeded
python3 << 'EOF'
import pandas as pd
df = pd.read_csv('results_iteration50.csv')
print("Success by route:")
print(df['route_attempted'].value_counts())
print(f"\nTotal with counts: {df['raw_count'].notna().sum()}/{len(df)}")
EOF
```

---

## Validation Checks

After running ingestion, verify with:

### Check 1: Data Quality
```python
import pandas as pd
df = pd.read_csv('results_iteration50.csv')

print("Status distribution:")
print(df['status'].value_counts())
print(f"\nMean count per tile: {df['raw_count'].mean():.1f}")
print(f"Count range: {df['raw_count'].min():.0f} - {df['raw_count'].max():.0f}")
```

### Check 2: Geographic Coverage
```python
import pandas as pd
df = pd.read_csv('results_iteration50.csv')

print(f"RA range: {df['ra_deg'].min():.2f} - {df['ra_deg'].max():.2f}")
print(f"Dec range: {df['dec_deg'].min():.2f} - {df['dec_deg'].max():.2f}")
print(f"Tiles with counts: {df['raw_count'].notna().sum()}/{len(df)}")
```

### Check 3: Route Effectiveness
```python
import pandas as pd
df = pd.read_csv('results_iteration50.csv')

print("Counts by ingestion route:")
for route in df['route_attempted'].unique():
    subset = df[df['route_attempted'] == route]
    success = (subset['raw_count'].notna()).sum()
    print(f"  {route}: {success}/{len(subset)}")
```

---

## Expected Outcomes

| Scenario | Outcome | Next Action |
|----------|---------|-------------|
| **DNS fixed, network OK** | Route A/B success (live MAST data) | Proceed to observational analysis |
| **Network unavailable, cache exists** | Route C success (cached data) | Use cache; pre-populate for future runs |
| **All routes fail** | Route E synthetic (testing only) | Document failure; try Option 3 or 4 |
| **Partial success** | Mix of live + synthetic + cached | Use valid data; investigate failed routes |

---

## Key Files Created (Iteration 50)

| File | Purpose |
|------|---------|
| `ITERATION_50_MAST_DNS_TROUBLESHOOTING.py` | Diagnostic tool; identifies DNS/network issues |
| `ITERATION_50_PANSTARRS_ROBUST_INGESTION.py` | Multi-route ingestion; handles fallbacks |
| `diagnostics.json` | Output from diagnostic run (identifies root cause) |
| `results_iteration50.csv` | Ingestion results (counts + metadata) |
| `panstarrs_cache.json` | Local cache of successful queries |

---

## Troubleshooting If Issues Persist

### "Temporary failure in name resolution"
→ Check DNS server configuration or contact network admin

### "Connection refused"
→ Check firewall; try VPN or alternative network

### "Connection timeout"
→ Network unreachable or service offline; try alternative route

### "No counts returned"
→ Try synthetic fallback; check if query parameters are valid

### "Empty results despite synthetic fallback"
→ Check manifest CSV is valid; verify tile coordinates

---

## Success Criteria for Iteration 50

- [ ] Diagnostics run successfully and identify root cause
- [ ] At least 90% of tiles have counts (live OR cached OR synthetic)
- [ ] Results saved to CSV with metadata about source of each count
- [ ] Cache populated for future runs
- [ ] No fabricated/invalid data in output (only live, cached, or explicitly synthetic)

---

## Timeline

- **Immediate (today)**: Run diagnostics; identify issue
- **Hours 1-2**: Apply appropriate fix from Options 1-5
- **Hours 2-4**: Validate with robust ingestion script
- **Hours 4-6**: Compare results to theory predictions; prepare for observational analysis

---

## Next Steps (Post-Fix)

Once data ingestion is working:

1. **Iteration 51**: Validate pipeline with full 469-tile dataset
2. **Iteration 52**: Begin qhat nonlinear reduction (in parallel)
3. **Iteration 53**: Run initial weak-lensing analysis on Pan-STARRS counts
4. **Iteration 54**: Compare to null-test expectations

---

**Contact & Support**:
- For network issues: Check diagnostics output first
- For script errors: Review error logs with full traceback
- For MAST-specific questions: Refer to https://mast.stsci.edu/api/v0.1/help

**Last Updated**: 2026-06-19
