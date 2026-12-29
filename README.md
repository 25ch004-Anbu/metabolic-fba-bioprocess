# `C-04` — Metabolic Flux Balance Analysis (FBA) Optimization of Bioethanol/Succinic Acid Yield

![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue.svg)
![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)
![Version](https://img.shields.io/badge/version-1.0.0-teal.svg)
![Cost](https://img.shields.io/badge/execution-₹0_open_source-brightgreen.svg)

> **Domain:** Biochemical & Bioprocess | **Tier:** Experimental | **Priority Score:** 7.54/10 (Rank #55)  
> **Contribution Class:** `Standard Implementation (LP-FBA)` | **Data Provenance:** `stoichiometric_toy_network`

## Engineering Problem
Strain engineering wastes lab cycles guessing gene knockouts empirically instead of computing stoichiometric flux caps and theoretical product yields first.

## Scope & Implementation Summary
Stoichiometric Flux Balance Analysis (FBA via SciPy HiGHS LP) on a toy core carbon fermentation network computing wild-type vs gene-knockout growth-coupled ethanol yield Pareto fronts.

## Mathematical Model & Governing Equations
- FBA LP: $\max c^T v \quad \mathrm{s.t.}\ S v = 0,\ v_{lb} \le v \le v_{ub}$
- Knockout screening: enforce $v_j = 0$ and trace biomass-vs-product Pareto envelope

## Verification Plot
![Verification Plot](results/overview.png)



## Quickstart (₹0 Local Reproduction)
```bash
git clone https://github.com/25ch004-Anbu/metabolic-fba-bioprocess.git
cd metabolic-fba-bioprocess
python -m pip install -e ".[dev]"
ruff check src tests
pytest -v
python -m fba_bio.cli --out-dir results
```

## Repository Layout
```text
metabolic-fba-bioprocess/
├── src/fba_bio/          # Pure typed engineering model & CLI
├── tests/                   # Unit tests, conservation & benchmark checks
├── docs/LIMITATIONS.md      # Honest scope, bounds & upgrade path
├── results/                 # Reproducible summary JSON, report & PNG figure
├── .github/workflows/ci.yml # Automated ruff + pytest CI
├── CITATION.cff
├── LICENSE
└── pyproject.toml
```

## Known Limitations & Honest Scope
See [docs/LIMITATIONS.md](docs/LIMITATIONS.md). All computational results are strictly separated from unperformed physical lab measurements; zero experimental/CFD/GPU data is fabricated.

## References
- Orth, J. D., Thiele, I., & Palsson, B. Ø. (2010). What is flux balance analysis? *Nat. Biotechnol.*, 28, 245-248.

## Citation
Cite using [`CITATION.cff`](CITATION.cff) — `https://github.com/25ch004-Anbu/metabolic-fba-bioprocess`.
