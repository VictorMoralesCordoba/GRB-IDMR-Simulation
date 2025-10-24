# GRB–IDMR Scalar–Tensor Simulator

This module simulates the scalar–tensor dynamics of the IDMR–YM framework in the context of gamma-ray bursts (GRBs). It models the scalar field profile, metric modulation, dual mass mechanism, and geometric scalar connection, providing visual and quantitative insights into the physical structure of GRB sources.

## �� Physical Framework

The simulation is based on the extended IDMR–YM Lagrangian, incorporating:

- Scalar field modulation: \( \phi(r) = \phi_0 e^{-(r/w)^2} \)
- Metric deformation: \( g_{00}(r) = 1 + \epsilon \phi^2(r) \)
- Dual mass mechanism: \( m(\phi) = \alpha \phi^2 + \beta (\partial_r \phi)^2 \)
- Geometric scalar connection: \( \Gamma_r = \frac{\epsilon \phi \partial_r \phi}{1 + \epsilon \phi^2} \)

These components are computed over radial distances relevant to GRB astrophysics (0.1 km to several million km).

## ⚙️ Simulation Parameters

| Parameter | Value | Units |
|----------|-------|-------|
| `alpha`  | 8.45e-11 | GeV⁻¹ |
| `beta`   | 1.00e-15 | GeV⁻³ km⁻² |
| `epsilon`| 1.00e-10 | — |
| `phi_0`  | 2.46e+5  | GeV |
| `w`      | 1.00e+3  | km |

These values are calibrated to produce physically meaningful scalar profiles and metric deviations in GRB-scale environments.

## �� Output Overview

The simulator generates two high-resolution plots:

- `idmr_ym_complete_system.png`: Full scalar–tensor system visualization (6 subplots)
- `normalized_comparison.png`: Normalized radial evolution of key physical quantities

Each plot is publication-ready and suitable for integration into LaTeX documents, technical reports, or outreach materials.

## �� Central Results (r = 0.1 km)

- Scalar field: \( \phi = 2.46 \times 10^5 \, \text{GeV} \)
- Total mass: \( m(\phi) = 5.11 \, \text{GeV} \)
- Metric component: \( g_{00} = 7.05 \)
- Metric deviation: \( \delta g_{00} = 6.05 \)
- Scalar connection: \( \Gamma_r = -1.72 \times 10^{-7} \, \text{km}^{-1} \)
- Characteristic radius (1/e decay): \( 2.0 \times 10^3 \, \text{km} \)

## �� Directory Structure


## �� Integration

This simulator is part of the GRB–IDMR v2.3 module and can be linked to:

- Cosmological forecasting modules
- GRB observational datasets (e.g. Swift, Fermi)
- Metric deviation studies and scalar field detection protocols

## �� License and Citation

This module is released under the [CC BY 4.0 License](https://creativecommons.org/licenses/by/4.0/).  
Please cite as:

> Morales Córdoba, V. (2025). GRB–IDMR Scalar–Tensor Simulator. Zenodo. DOI: [pending]

---

Morales Córdoba, V. (2025). GRB–IDMR Scalar–Tensor Simulator. Zenodo. DOI: [pending] ORCID: 0009-0000-8787-6141 Contact: vmorales@uned.cr