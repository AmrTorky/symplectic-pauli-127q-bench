[![Quantum Invariant CI](https://github.com)](https://github.com)

# Symplectic Pauli-Path 127Q Solver & Blind QPU Mitigation Suite

**Author:** Amr Torky  
**Zenodo Archive:** [DOI: 10.5281/zenodo.24633750](https://doi.org)  
**OSF Repository:** [https://osf.io](https://osf.io/7m3kb/)

## Overview
An open-source, lightweight **128-bit integer bitmask Heisenberg Pauli-Path solver** for 127-qubit Heavy-Hex Kicked Ising dynamics (verified up to 60 Trotter steps) paired with a **blind $\theta_h = 0$ QPU decay calibration** and **stabilizer post-selection audit suite**.

### Key Features
* **Bitwise Symplectic Propagation (`(z_mask, x_mask)`):** Evolves multi-qubit Pauli operators backward across all 144 edges of the 127-qubit Heavy-Hex lattice without allocating a $2^{127}$ statevector array.
* **Verified Multi-Qubit Entanglement:** Matches exact causal light-cone quantum covariance ($\text{Cov}(Z_{62}, Z_{63}) = +0.125000$ at Depth 2, $+0.105469$ at Depth 3 for $\theta_h = \pi/4$) and tracks non-vanishing entanglement through 60 Trotter steps.
* **Blind QPU Mitigation & Stabilizer Verification:** Extracts physical decay envelopes solely from $\theta_h = 0$ identity baselines and audits live QPU shot statistics against binomial shot-noise bounds (verified on IQM Emerald 54Q, Job `01a21e2b`, 96.10% raw GHZ yield, 100.00% post-selected stabilizer subspace yield, $Z = 1.32 < 3.00$).

## Quickstart
```bash
pip install -r requirements.txt
pytest -v
```
