import numpy as np

from fba_bio.fba import solve_fba


def test_stoichiometric_closure_exact():
    r = solve_fba(np.array([0, 0, 1, 0, 0, 0]))
    assert r["mass_residual"] < 1e-9
    assert r["biomass"] > 0.0
