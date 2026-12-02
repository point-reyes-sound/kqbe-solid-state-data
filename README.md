# `kqbe-solid-state-data` (`v1.0.2`)

![k-Q-BECK & k-Q-BESC Solid-State Physics & Dataset Ontology](dataset_ontology.png)

**Two-Tier Archival Dataset & Verification Suite for:**
> **Quantum Boltzmann Equation for Static Correlation in Crystalline Solids**  
> Romit Chakraborty ([ORCID: 0000-0002-4638-6346](https://orcid.org/0000-0002-4638-6346))  
> Point Reyes Sound, Inc., San Francisco, California, United States

See **[`ONTOLOGY.md`](ONTOLOGY.md)** for the complete figure-by-figure, table-by-table, and Supporting Information provenance map.

---

## Two-Tier Reproducibility & IP Protection Architecture

This repository implements the Point Reyes Sound **Two-Tier Non-Invertible Data-Sharing Protocol**, providing complete scientific verifiability for peer reviewers and readers while protecting proprietary solver source code:

### Tier 1 — Public Static Observable Archive (Included Here)
All converged macroscopic observables, Birch–Murnaghan equation-of-state fits, iteration convergence traces, seven-channel periodic energy partitions (`Q-KEDA`), resident-memory telemetry (`timings_rss.csv`), and cryptographic SHA-256 manifests (`manifest.json`, `MANIFEST.sha256`):

| Directory / File | Contents |
| :--- | :--- |
| `suite1_hchain/` | 1D periodic hydrogen chain Mott stretch ($1\times1\times25$), $\Gamma$-point $\mathrm{H}_{10}$ `CASSCF(10,10)` / `k-Q-BESC(10,10)` parity, and Peierls dimerization sweeps |
| `suite2_graphene/` | Zero-temperature ($T_{\mathrm{smear}} = 0\,\mathrm{K}$) Dirac-cone graphene convergence from $6\times6\times1$ up to symmetry-reduced $36\times36\times1$ ($N_k^{\mathrm{IBZ}} = 127$) |
| `suite3_eos/` | 3D diamond and silicon Birch–Murnaghan EOS fits (`gth-dzvp-molopt-sr`, `gth-tzvp`; $3\times3\times3$ and $4\times4\times4$ meshes) and machine-precision idempotency audit |
| `suite4a_nio/` | AFM-II rock-salt $\mathrm{NiO}$ (`2×2×2 RSGDF`): `k-Q-BECK` local magnetism & $\Delta\mathrm{SCF}$ diagnostics plus streamed 32-spin-orbital `k-Q-BESC` charge-transfer gap collapse (`22.85 → 8.90 eV`) |
| `suite4b_diamond_vacancy/` | Unrelaxed $T_d$ neutral carbon vacancy $V_{\mathrm{C}}^0$ in 16-atom diamond (`^1E`, `^3T_1`, and `k-Q-BESC(2,3)` multiplet ladder) |
| `timings_rss.csv` | Wall-clock timing and peak resident memory (`< 5.72 GB` RSS) across all 125 archived periodic calculations |
| `verify_archive.py` | Standalone zero-dependency verifier checking SHA-256 digests, all 125 seven-channel KEDA sum rules (`< 1.78×10⁻¹⁴ E_h`), and electron trace conservation (`< 8.67×10⁻¹³`) |

Run offline verification in `< 2 s` (Python 3 standard library only):
```bash
python3 verify_archive.py
```

### Tier 2 — Live Reviewer FastAPI Verification Gateway (Non-Invertible)
Peer reviewers and editors may query live single-point evaluations through the authenticated Point Reyes Sound FastAPI gateway (`POST /v1/p3_kqbe/evaluate`) using the bundled zero-dependency client:

```bash
# Offline Tier-1 verification
python3 tier2_live_api/reviewer_api_client.py --offline --system nio_afm2

# Authenticated live Tier-2 verification (reviewer token provided upon request)
python3 tier2_live_api/reviewer_api_client.py \
  --endpoint https://api.pointreyessound.com \
  --token "$PRS_REVIEWER_TOKEN" \
  --system graphene_dirac --parameter 36x36x1
```

The Tier-2 gateway returns **HMAC-SHA256-signed macroscopic observables only** and never exposes proprietary solver source files or internal atomic-orbital density, Fock, or cumulant matrices. To request a peer-review verification token or academic/commercial license, contact `romit@pointreyessound.com`.

---

## Intellectual Property & Statutory Patent Notice

The periodic Bloch-space Quantum Boltzmann (`k-QBE-SCF`), cumulant-kernel (`k-Q-BECK`), and active-band embedding (`k-Q-BESC`) solver kernels and compiled simulation software are proprietary intellectual property of **Point Reyes Sound, Inc.**, protected by:
- **Indian Convention Patent Application No. IN 202634144024** (filed December 1, 2026, The Patent Office, Kolkata; Docket 42195, CBR 17596) — *Bloch-Space Quantum Boltzmann Solver with Autonomous $\mathcal{O}(N_k N_{\mathrm{AO}}^3)$ Cumulant-Kernel Closure, Out-of-Core Integral Streaming, and Automated Semiconductor TCAD Trap-Table Generation*
- **U.S. Provisional Patent Application No. US 64/033,274** (filed April 8, 2026)
- Co-pending **Indian Convention Patent Application No. IN 202634135090** (filed November 11, 2026) and **IN 202634144016** (filed December 1, 2026, `Q-KEDA`)

## License
- **Archival benchmark data (`*.json`, `timings_rss.csv`):** [CC-BY-4.0](LICENSE)
- **Standalone verification & API client scripts (`verify_archive.py`, `tier2_live_api/reviewer_api_client.py`):** [MIT](LICENSE)
- **Proprietary solver source code & patented methods:** All rights reserved by Point Reyes Sound, Inc.
