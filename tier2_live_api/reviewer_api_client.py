#!/usr/bin/env python3
"""
Tier-2 Public Reviewer Verification Client for kqbe-solid-state-data (v1.0.0).

Contains ZERO proprietary solver source code and requires only the Python
standard library. Supports:
  - Live Tier-2 verification against the Point Reyes Sound FastAPI gateway
    (GET /v1/p3_kqbe/health and POST /v1/p3_kqbe/evaluate) with HMAC-SHA256
    integrity checking.
  - Offline Tier-1 fallback directly against the SHA-256-verified archival
    JSON datasets in this repository.

Usage:
  python3 tier2_live_api/reviewer_api_client.py --offline --system nio_afm2
  python3 tier2_live_api/reviewer_api_client.py \\
      --endpoint https://api.pointreyessound.com \\
      --token "$PRS_REVIEWER_TOKEN" \\
      --system graphene_dirac --parameter 36x36x1
"""

import argparse
import hashlib
import hmac
import json
import os
import sys
import urllib.error
import urllib.request

ARCHIVE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

SYSTEM_FILES = {
    "hchain_stretch": "suite1_hchain/suite1a_symmetric_stretch.json",
    "h10_parity": "suite1_hchain/suite1b_h10_exact_parity.json",
    "hchain_peierls": "suite1_hchain/suite1c_peierls_dimerization.json",
    "graphene_dirac": "suite2_graphene/suite2_graphene_dirac.json",
    "diamond_eos": "suite3_eos/suite3_eos_diamond_si.json",
    "silicon_eos": "suite3_eos/suite3_eos_diamond_si.json",
    "nio_afm2": "suite4a_nio/suite4a_nio_afm2.json",
    "diamond_vc0": "suite4b_diamond_vacancy/suite4b_diamond_vc0.json",
}


def verify_hmac(response: dict, secret: str) -> bool:
    sig = response.get("hmac_sha256", "")
    envelope = {k: v for k, v in response.items() if k != "hmac_sha256"}
    canonical = json.dumps(envelope, sort_keys=True, separators=(",", ":")).encode("utf-8")
    expected = hmac.new(secret.encode("utf-8"), canonical, hashlib.sha256).hexdigest()
    return hmac.compare_digest(sig, expected)


def query_live(endpoint: str, token: str, system: str, parameter: str | None) -> dict:
    url = endpoint.rstrip("/") + "/v1/p3_kqbe/evaluate"
    body = json.dumps({"system": system, "parameter": parameter}).encode("utf-8")
    req = urllib.request.Request(
        url,
        data=body,
        headers={
            "Content-Type": "application/json",
            "X-Reviewer-Token": token,
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


def query_offline(system: str, parameter: str | None) -> dict:
    rel = SYSTEM_FILES[system]
    path = os.path.join(ARCHIVE_DIR, rel)
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)

    if system == "graphene_dirac":
        target = parameter or "36x36x1"
        hit = next(
            (m for m in data["meshes"] if "x".join(map(str, m["kmesh"])) == target),
            data["meshes"][-1],
        )
        return {
            "mode": "tier1_offline",
            "source_file": rel,
            "kmesh": hit["kmesh"],
            "E_tot_Eh": hit["kqbeck"]["e_tot_Eh"],
            "tr_delta2_bz": hit["kqbeck"]["tr_delta2_bz"],
            "cycles": hit["kqbeck"]["cycles"],
            "converged": hit["kqbeck"]["converged"],
            "peak_rss_mb": hit["peak_rss_mb"],
        }

    if system == "nio_afm2":
        q = data["k-Q-BECK"]
        out = {
            "mode": "tier1_offline",
            "source_file": rel,
            "E_tot_Eh": q["E_tot_Eh"],
            "abs_m_Ni_muB": q["m_Ni_abs_muB"],
            "tr_delta2_bz": q["tr_delta2_bz"],
            "cycles": q["cycles"],
            "converged": q["converged"],
            "keda_sum_rule_error_Eh": data["keda_partition"]["sum_rule_error_Eh"],
        }
        if "kqbesc_production_2x2x2" in data:
            p = data["kqbesc_production_2x2x2"]
            out["gap_kqbesc_ni3d_eV"] = p["ni_3d_cas16_10"]["fundamental_gap_eV"]
            out["gap_kqbesc_ni3d_o2p_eV"] = p["ni_3d_o_2p_cas28_16"]["fundamental_gap_eV"]
        return out

    if system == "diamond_vc0":
        return {
            "mode": "tier1_offline",
            "source_file": rel,
            "host_gap_k2_eV": data["host_gap_k2_eV"],
            "singlet_triplet_splitting_k1_eV": data["singlet_triplet_splitting_k1_eV"],
            "singlet_triplet_splitting_k2_eV": data["singlet_triplet_splitting_k2_eV"],
            "gamma_1E_tr_delta2": data["runs"]["vac_singlet_k1x1x1"]["tr_delta2_bz"],
            "mesh2x2x2_1E_tr_delta2": data["runs"]["vac_singlet_k2x2x2"]["tr_delta2_bz"],
        }

    return {"mode": "tier1_offline", "source_file": rel, "top_level_keys": sorted(data.keys())}


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Tier-2 FastAPI Reviewer Client & Tier-1 Offline Verifier (kqbe-solid-state-data)"
    )
    parser.add_argument("--system", choices=sorted(SYSTEM_FILES), default="nio_afm2")
    parser.add_argument("--parameter", default=None)
    parser.add_argument("--endpoint", default=os.environ.get("PRS_API_ENDPOINT", ""))
    parser.add_argument("--token", default=os.environ.get("PRS_REVIEWER_TOKEN", ""))
    parser.add_argument("--hmac-secret", default=os.environ.get("PRS_HMAC_SECRET", ""))
    parser.add_argument("--offline", action="store_true", help="Verify against local Tier-1 archive")
    args = parser.parse_args()

    if args.offline or not args.endpoint:
        res = query_offline(args.system, args.parameter)
        print(json.dumps(res, indent=2))
        sys.exit(0)

    try:
        res = query_live(args.endpoint, args.token, args.system, args.parameter)
        if args.hmac_secret:
            res["hmac_verified"] = verify_hmac(res, args.hmac_secret)
        print(json.dumps(res, indent=2))
    except (urllib.error.URLError, TimeoutError) as exc:
        print(f"[WARN] Live gateway unreachable ({exc}); falling back to Tier-1 offline archive.", file=sys.stderr)
        res = query_offline(args.system, args.parameter)
        print(json.dumps(res, indent=2))


if __name__ == "__main__":
    main()
