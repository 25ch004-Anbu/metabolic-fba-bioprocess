"""Core fermentation stoichiometric matrix S*v=0 solved via SciPy HiGHS LP."""
from __future__ import annotations

import numpy as np
from scipy.optimize import linprog

# Reactions: v0=Glc_in, v1=Glycolysis, v2=Biomass, v3=EtOH, v4=Acetate, v5=O2_resp
# Metabolites: Glc, Pyr, ATP, NADH (steady-state balances S*v = 0)
S_MATRIX = np.array([
    [1.0, -1.0,  0.0,  0.0,  0.0,  0.0],  # Glc
    [0.0,  2.0, -2.0, -1.0, -1.0, -1.0],  # Pyr
    [0.0,  2.0, -8.0,  0.0,  1.0,  5.0],  # ATP
    [0.0,  2.0, -1.0, -1.0,  0.0, -2.0],  # NADH
])


def solve_fba(obj_vec: np.ndarray, extra_bounds: dict[int, tuple[float, float]] | None = None, o2_max: float = 8.0) -> dict[str, object]:
    bounds = [(0.0, 10.0), (0.0, 20.0), (0.0, 20.0), (0.0, 40.0), (0.0, 40.0), (0.0, o2_max)]
    if extra_bounds:
        for idx, b in extra_bounds.items():
            bounds[idx] = b
    res = linprog(-obj_vec, A_eq=S_MATRIX, b_eq=np.zeros(S_MATRIX.shape[0]), bounds=bounds, method="highs")
    if not res.success:
        raise RuntimeError(res.message)
    return {"success": True, "fluxes": res.x.tolist(), "biomass": float(res.x[2]), "ethanol": float(res.x[3]), "mass_residual": float(np.max(np.abs(S_MATRIX @ res.x)))}


def pareto_growth_ethanol(o2_max: float = 4.0) -> dict[str, list[float]]:
    max_bio = solve_fba(np.array([0, 0, 1, 0, 0, 0]), o2_max=o2_max)["biomass"]
    bios = np.linspace(0.0, max_bio * 0.999, 15)
    etohs = [solve_fba(np.array([0, 0, 0, 1, 0, 0]), extra_bounds={2: (float(b), float(b))}, o2_max=o2_max)["ethanol"] for b in bios]
    return {"biomass": bios.tolist(), "ethanol": etohs}
