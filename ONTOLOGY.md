# Public Data & Verification Ontology

![k-Q-BECK & k-Q-BESC Physics & Dataset Ontology](dataset_ontology.png)

Explicit provenance mapping for all figures, tables, Supporting Information audits, macroscopic benchmark datasets, and live API verification endpoints supporting:

> **Quantum Boltzmann Equation for Static Correlation in Crystalline Solids**  
> Romit Chakraborty, Point Reyes Sound, Inc. (2026)  
> **GitHub / Zenodo Archive:** `point-reyes-sound/kqbe-solid-state-data` (`v1.0.3`) | **Live Compute Interface:** `https://api.pointreyessound.com/docs` | **OpenAPI Schema:** `tier2_live_api/openapi.json`

---

## 1. Two-Tier Reproducibility & IP Boundary

| Tier | Access | What Is Provided | What Is Withheld |
| :--- | :--- | :--- | :--- |
| **Tier 1 — Offline Archival Suite** | Open (`python verify_archive.py`) | Cryptographically hashed macroscopic observables (`suite*/*.json`, `timings_rss.csv`, `manifest.json`), `MANIFEST.sha256`, and standalone PySCF/additivity/trace verification scripts | Raw periodic AO 1-RDM / Fock tensors and internal solver implementations |
| **Tier 2 — Live Non-Invertible Compute Interface** | Open (`https://api.pointreyessound.com/docs`, `tier2_live_api/reviewer_api_client.py`) | Zero-installation single-point `k-Q-BECK` and `k-Q-BESC` verification on reported periodic benchmarks with signed macroscopic observables | Internal scattering-kernel implementations and compiled solver code (`IN 202634144024`; `US 64/033,274`) |

---

## 2. Figure, Table & Supporting Information Provenance Map

### FIG 1 & TABLE 1: 1D Periodic Hydrogen Chain — Mott Dissociation, $S_{\mathrm{config}}(k_z)$, Peierls Dimerization & $\mathrm{H}_{10}$ Parity (`gth-dzvp-molopt-sr`)
* **Data Artifacts:**
  * `suite1_hchain/suite1a_symmetric_stretch.json` — 13-point symmetric stretch ($R \in [1.2, 3.6]\,a_0$, $1\times1\times25$ mesh) across `KRHF`, `KPBE`, `KCCSD` ($1\times1\times7$), `k-Q-BECK`, and TDL AFQMC/DMRG references, plus momentum-resolved $S_{\mathrm{config}}(k_z)$
  * `suite1_hchain/suite1b_h10_exact_parity.json` — $\Gamma$-point $\mathrm{H}_{10}$ parity across `CASSCF(10,10)`, `k-Q-BESC(10,10)` ($|\Delta E| \le 7.2\times 10^{-10}\,E_{\mathrm{h}}$), and `k-Q-BECK`, with exact $\operatorname{Tr}[\tilde{\Delta}_2]/\mathrm{H}$
  * `suite1_hchain/suite1c_peierls_dimerization.json` — Peierls dimerization sweeps ($\delta \in [0.00, 0.40]\,a_0$ at $\bar{R} = 1.8$ and $2.8\,a_0$) for `KPBE`, `k-Q-BECK`, and $\mathrm{H}_{10}$ `k-Q-BESC(10,10)`
* **Offline Audit:** `python verify_archive.py`
* **Live Compute Interface:** `python tier2_live_api/reviewer_api_client.py --suite hchain`

### FIG 2 & TABLE 2: Zero-Temperature Graphene Dirac Cone & Folded $\sqrt{3}\times\sqrt{3}$ `k-Q-BESC(6e,6o)` (`gth-dzvp-molopt-sr`)
* **Data Artifacts:**
  * `suite2_graphene/suite2_graphene_dirac.json` — Five Dirac-hitting meshes ($6\times6\times1$ through symmetry-reduced $36\times36\times1$, $N_k^{\mathrm{IBZ}} = 127$) comparing un-smeared `KPBE` against `k-Q-BECK`, seven-method $12\times12\times1$ ablation (SI Section S4), and folded 6-atom $\sqrt{3}\times\sqrt{3}\,R30^\circ$ spin-pure singlet `k-Q-BESC(6e,6o)` natural occupations and correlation energy
* **Offline Audit:** `python verify_archive.py`
* **Live Compute Interface:** `python tier2_live_api/reviewer_api_client.py --suite graphene`

### FIG 3 & TABLE 3: Diamond & Silicon Equations of State and $[111]$ Covalent-Bond Wigner Distributions (`gth-dzvp-molopt-sr`, `gth-tzvp`)
* **Data Artifacts:**
  * `suite3_eos/suite3_eos_diamond_si.json` — 7-point ($\pm 6\%$ strain) third-order Birch–Murnaghan EOS fits ($a_0$, $B_0$, $E_{\mathrm{coh}}$) on $3\times3\times3$ and $4\times4\times4$ meshes, verifying single-reference Hartree–Fock idempotency ($\operatorname{Tr}_{\mathrm{BZ}}[\tilde{\Delta}_2] < 10^{-14}$) and pairing with $[111]$ Bloch-space Wigner distributions ($p_{\mathrm{rms}} = 1.33$ vs. $0.63\,a_0^{-1}$)
* **Offline Audit:** `python verify_archive.py`
* **Live Compute Interface:** `python tier2_live_api/reviewer_api_client.py --suite eos`

### FIG 4 & TABLE 4a: Antiferromagnetic Rock-Salt $\mathrm{NiO}$ — Streamed Wannier `k-Q-BESC(28e,16o)` & $[100]$ Superexchange Wigner Negativity (`2×2×2 RSGDF`)
* **Data Artifacts:**
  * `suite4a_nio/suite4a_nio_afm2.json` — AFM-II $\mathrm{NiO}$ local moments $|m_{\mathrm{Ni}}|$, Madelung-corrected orbital and $\Delta\mathrm{SCF}$ fundamental gaps across `KPBE`, `KUHF`, and `k-Q-BECK`, plus streamed out-of-core Wannier `k-Q-BESC(16e,10o)` ($22.85\,\mathrm{eV}$) and `k-Q-BESC(28e,16o)` ($8.90\,\mathrm{eV}$, $1.36\,\mathrm{GB}$ peak RSS, $19.9\%$ Wigner-negative volume along $\mathrm{Ni}_2(\downarrow)\text{--}\mathrm{O}_1\text{--}\mathrm{Ni}_1(\uparrow)$)
* **Offline Audit:** `python verify_archive.py`
* **Live Compute Interface:** `python tier2_live_api/reviewer_api_client.py --suite nio`

### FIG 5 & TABLE 4b: Unrelaxed $T_d$ Neutral Carbon Vacancy $V_{\mathrm{C}}^0$ in Diamond & Cross-Suite Memory Footprint
* **Data Artifacts:**
  * `suite4b_diamond_vacancy/suite4b_diamond_vc0.json` — 16-atom $2\times2\times2$ supercell ($15\,\mathrm{C}$, $195\,\mathrm{AOs}$) symmetric $t_2^2$ ensemble occupations ($n_i = 1/3$, $\operatorname{Tr}[\tilde{\Delta}_2] = 4/3$ at $\Gamma$, $0.2129$ at $2\times2\times2$), high-spin $^3T_1$ triplet, and exact `k-Q-BESC(2,3)` multiplet ladder ($^3T_1$, $^1E$, $^1T_2$, $^1A_1$)
  * `timings_rss.csv` — Median and peak resident memory (strictly $< 5.72\,\mathrm{GB}$) and wall-clock timings across all five suites
* **Offline Audit:** `python verify_archive.py`
* **Live Compute Interface:** `python tier2_live_api/reviewer_api_client.py --suite vc0`

### SUPPORTING INFORMATION (Sections S1–S5): Consistency Invariants & 125-Point Seven-Channel Energy Audit
* **Data Artifacts:**
  * `manifest.json` — Supercell-to-$\mathbf{k}$-mesh parity ($3.62\times 10^{-10}\,E_{\mathrm{h}}$), molecular vacuum parity ($7.77\times 10^{-7}\,E_{\mathrm{h}}$), and 125-point seven-channel `Q-KEDA` additivity audit ($\max|\Delta E| = 1.78\times 10^{-14}\,E_{\mathrm{h}}$, max trace error $8.67\times 10^{-13}$)
  * `MANIFEST.sha256` — Cryptographic SHA-256 checksums for every file in the public archive
