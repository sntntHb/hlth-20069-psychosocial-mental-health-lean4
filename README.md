# HLTH-20069: Lean 4 Mathematical Model Formalization for HLTH-20069: HLTH-20069: Formal Population-Impact Theory of Psychosocial Research for Mental Health (Lean 4)

[![Verify Lean 4](https://github.com/sntntHb/hlth-20069-psychosocial-mental-health-lean4/actions/workflows/verify-lean4.yml/badge.svg)](https://github.com/sntntHb/hlth-20069-psychosocial-mental-health-lean4/actions/workflows/verify-lean4.yml)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25469147.svg)](https://doi.org/10.5281/zenodo.25469147)

Machine-checked, standalone **Lean 4** (`leanprover/lean4:v4.36.0`, zero external dependencies, `Init`-only) theoretical model formalization inspired by **HLTH-20069** (Bethany A. Teachman, Dean McKay, Deanna M. Barch, Mitchell J. Prinstein, Steven D. Hollon, and Dianne L. Chambless, *"How psychosocial research can help the National Institute of Mental Health achieve its grand challenge to reduce the burden of mental illnesses and psychological disorders"*, *American Psychologist*, 2019, `doi:10.1037/amp0000361`).

## Main Formalized Theorems (`PsychosocialMentalHealthResolution.lean`)
1. `population_impact_reach_efficacy_identity`, `psychosocial_reach_witness`: Reach × Efficacy population impact dominance ($3/10 > 2/25$).
2. `relapse_prevention_longrun_dominance`: Cutting relapse rate $r_1 \to r_2$ lowers steady-state prevalence strictly by $\frac{a(r_1 - r_2)}{(a+r_1)(a+r_2)} > 0$.
3. `implementation_voltage_drop_bound`: Multi-stage translation cascade strictly loses impact ($e a f s < e$) without implementation fidelity.
4. `biomedical_psychosocial_sos_portfolio`: Exact SOS optimality for NIMH biomedical vs. psychosocial research allocation.

## Citation

- **Version DOI (v1.0.0):** [10.5281/zenodo.25469147](https://doi.org/10.5281/zenodo.25469147)
- **Concept DOI (all versions):** [10.5281/zenodo.25469146](https://doi.org/10.5281/zenodo.25469146)
- **Zenodo Record:** https://zenodo.org/records/25469147

## Scope & Limitations

This repository provides a standalone Lean 4 (`v4.36.0`, `Init`-only) formalization of a theoretical mathematical model inspired by the cited literature. The machine-checked proofs establish properties of the formal mathematical model itself and **do not claim to resolve the underlying empirical, clinical, epidemiological, or public-health policy open problems** discussed in the referenced work.
