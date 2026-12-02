# Gaudi-Vortex-Thermodynamics

**Vortex Thermal Separation (Ranque-Hilsch Effect) & Onsager Negative-Temperature Vortex Lattices on GAUDI Dynamical Invariants (`504 : 168 : 24 : 21`).**

Companion repository to [Da-Vinchi-Gaudi](https://github.com) (`DOI: 10.5281/zenodo.24723558`).

## Core Architecture

1. **Whole-Tone Thermal Separation (`solver/ranque_hilsch_m504.py`):**
   * Models radial enthalpy stratification in a swirling compressible flow without moving parts.
   * Cold core outlet (**$k_{21} = 21$**, Staccato) and hot peripheral shell (**$k_{24} = 24$**, Legato) form a **7:8** mass/temperature ratio with a **12°** Gaudí arch tangential swirl injection.
2. **Onsager Negative-Temperature Condensation (`solver/onsager_vortex_lattice.py`):**
   * Computes the interaction Hamiltonian of **$G_{168} = 168$** coherent vortex filaments distributed across **7 concentric $\mathbb{Z}_7$ orbits** (24 vortices per ring, truncated at $\pm 75^\circ$ latitude) with **72 $\Omega$-phase resets** per $M_{504}$ macro-cycle.
3. **3D-Printable Vortex Swirl Chamber (`cad_vortex_tube/build_vortex_nozzle_3d.py`):**
   * Parametric CadQuery generator producing `gaudi_vortex_chamber_k24_k21.step` with **24 tangential swirl nozzles** tilted at **12°**, a **Ø 21 mm** cold core orifice, and a **Ø 24 mm** hot outlet.

## Quick Start

```bash
python solver/ranque_hilsch_m504.py
python solver/onsager_vortex_lattice.py
pip install cadquery && python cad_vortex_tube/build_vortex_nozzle_3d.py
```

*Author: Sergey Loginov (ORCID: 0009-0004-1837-2053) • MIT License*
