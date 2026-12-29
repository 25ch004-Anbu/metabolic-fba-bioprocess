from __future__ import annotations

import argparse
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from fba_bio.fba import pareto_growth_ethanol, solve_fba


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--out-dir", default="results")
    out_dir = Path(p.parse_args().out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    wt = pareto_growth_ethanol(o2_max=4.0)
    anaer = solve_fba(obj_vec=__import__("numpy").array([0, 0, 0, 1, 0, 0]), o2_max=0.0)
    plt.figure(figsize=(8.4, 4.3), dpi=180)
    plt.plot(wt["biomass"], wt["ethanol"], "o-", lw=2, color="#0f766e", label="Micro-aerobic (O₂ ≤ 4)")
    plt.xlabel("Biomass Flux (mmol/gDW·h)")
    plt.ylabel("Ethanol Flux (mmol/gDW·h)")
    plt.title("FBA Growth-vs-Ethanol Production Envelope (HiGHS)")
    plt.legend(fontsize=8)
    plt.grid(alpha=0.25)
    plt.tight_layout()
    plt.savefig(out_dir / "overview.png", dpi=180, bbox_inches="tight")
    plt.close()
    summary = {"project_id": "C-04", "data_origin": "stoichiometric_toy_network", "anaerobic_max_ethanol": anaer["ethanol"], "sv_residual": anaer["mass_residual"], "pareto": wt}
    (out_dir / "summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    (out_dir / "VERIFICATION_REPORT.md").write_text(f"# C-04 Verification Report\n\n- **Anaerobic max ethanol flux:** {anaer['ethanol']:.2f} mmol/gDW·h\n- **Stoichiometric residual `||Sv||∞`:** {anaer['mass_residual']:.2e}\n", encoding="utf-8")


if __name__ == "__main__":
    main()
