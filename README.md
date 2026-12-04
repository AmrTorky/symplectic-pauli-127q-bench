# Symplectic Pauli 127Q Bench — Torky Symplectic Bitmask Engine

A reference architecture and benchmark suite for backward Heisenberg operator dynamics using **Symplectic Bitmasks** across the 127-qubit Heavy-Hex lattice (144 connected links), integrated within the **Torky Master Scale Non-Singular Continuum** and the **Protocol A** cryptographic evidence lifecycle.

---

## 1. Symplectic Architecture & Algebraic Adjoint Transformations

In an $N$-qubit system, any Pauli string $P \in \{\mathbb{I}, X, Y, Z\}^{\otimes N}$ is represented algebraically by a pair of 128-bit unsigned integer bitmasks:

$$P \longleftrightarrow (\mathbf{x}_{\text{mask}}, \mathbf{z}_{\text{mask}})$$

- $\mathbb{I} \longleftrightarrow (x_k = 0, z_k = 0)$
- $X \longleftrightarrow (x_k = 1, z_k = 0)$
- $Z \longleftrightarrow (x_k = 0, z_k = 1)$
- $Y \longleftrightarrow (x_k = 1, z_k = 1)$

During each Trotter step, the system evolves under alternating single-qubit transverse rotations $R_X(\theta_h) = \exp\left(-i\frac{\theta_h}{2}X\right)$ and two-qubit entangling gates $U_{ZZ}(J) = \exp\left(-i\frac{J}{2}Z\otimes Z\right)$ along the 144 links of the Heavy-Hex topology. At $J = -\pi/2$, backward Heisenberg evolution is evaluated via bitwise `XOR` and shift transitions over the 16-element symplectic commutation group without storing statevectors or applying lossy truncations:

$$U_{ZZ}^\dagger (P_i \otimes P_j) U_{ZZ} = \mathcal{G}_{\text{Torky}}(P_i, P_j)$$

- $Z \otimes \mathbb{I} \longrightarrow Z \otimes \mathbb{I}$
- $\mathbb{I} \otimes Z \longrightarrow \mathbb{I} \otimes Z$
- $X \otimes \mathbb{I} \longrightarrow -Y \otimes Z$
- $\mathbb{I} \otimes X \longrightarrow -Z \otimes Y$
- $Y \otimes \mathbb{I} \longrightarrow X \otimes Z$
- $\mathbb{I} \otimes Y \longrightarrow Z \otimes X$

Because transitions are governed strictly by bitwise operations, the canonical operator norm ($\|U^\dagger O U\| = \|O\|$) and exact algebraic unitarity ($\mathcal{U}^\dagger \mathcal{U} = \mathbb{I}$) are preserved without numerical clamping functions such as `numpy.clip`. For shallow depths ($S \le 3$), the causal Lieb–Robinson light cone around `{Q_61, Q_62, Q_63, Q_64}` spans 15 qubits and 14 links ($2^{15} = 32,768$ amplitudes).

---

## 2. Master Scale Invariants, Quantum Covariance, & Degree-2 Bridge Invariance

- **Master Scale Invariant Triple:**
  - Universal Scale Floor: $l_a := e^{-1}\text{ nm} \approx 0.3678794411714423\text{ nm}$
  - Finite-Core Regularizer: $\epsilon := 0.016\text{ nm}^2$, bounding $V_{\text{Torky-Core}}(r) = 1/\sqrt{r^2 + \epsilon}$ at $V_{\text{Torky-Core}}(0) = 1/\sqrt{\epsilon} \approx 7.905694\text{ nm}^{-1} \equiv 11.38419\text{ eV}$
  - Emergence Scale Factor: $\Xi_{T,\text{norm}} = \pi^2 (r_{\text{CNT}}/l_P)^2 M_{\text{flux}} \approx 1.0205 \times 10^{60}$
- **Zero-Division Tensor Operator & Fisher Metric Floor:**
  - $\mathbf{A} \oslash_\epsilon \mathbf{B} \equiv \mathbf{A}\mathbf{B}^\dagger(\mathbf{B}\mathbf{B}^\dagger + \epsilon\mathbf{I})^{-1/2}$
  - $\lambda_{\min}(F^\epsilon) = 1/l_a^2 = e^2 \approx 7.389056\text{ nm}^{-2} > 0$, enforcing non-vanishing gradient variance $\operatorname{Var}_\theta(\partial_k E) \ge \frac{27\epsilon^2}{4C_0} > 0$.
- **Quantum Covariance Law:** Refutes separable product-state factorizations ($\rho_{\text{sep}} = \bigotimes_{k=1}^{127}\rho_k$) by demonstrating strictly positive connected covariance across coupled lattice links:
  $$\text{Cov}(Z_i, Z_j) = \langle Z_i Z_j \rangle - \langle Z_i \rangle \langle Z_j \rangle > 0$$
  For example, at $\theta_h = \pi/4$, local magnetizations decay to $+0.030673$ and $+0.024456$ at Step 60 while $\text{Cov}(Z_{62}, Z_{63}) = \mathbf{+0.052766} > 0$ (and $+0.229590$ at $\theta_h = \pi/8$).
- **Topological Degree-2 Bridge Invariance ($\theta_h = \pi/2$):** Degree-2 bridge nodes (such as $Q_{62}$ bridging degree-3 nodes $Q_{61}$ and $Q_{63}$) map backward under Clifford driving into transverse Pauli components ($\sigma_x^{(62)} \otimes \sigma_z^{(61)} \otimes \sigma_z^{(63)}$), yielding $\langle Z_{62}(S) \rangle \equiv \mathbf{0.000000}$ for all $S \ge 1$ in $< 0.02\text{ s}$ per evaluation.

---

## 3. 60-Step Trajectory Verification on 127-Qubit Heavy-Hex ($Q_{62}, Q_{63}$)

| Drive Angle ($\theta_h$) | Trotter Step ($S$) | $\langle Z_{62}\rangle$ | $\langle Z_{63}\rangle$ | $\langle Z_{62}Z_{63}\rangle$ | $\langle Z_{62}\rangle\langle Z_{63}\rangle$ | $\text{Cov}(Z_{62},Z_{63})$ | Execution Time |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| $\pi/8$ (0.392699 rad) | Step 1 | +0.923880 | +0.923880 | +0.853553 | +0.853553 | +0.000000 | 0.00 s |
| $\pi/8$ | Step 2 | +0.978553 | +0.853553 | +0.853553 | +0.835248 | +0.018306 | 0.00 s |
| $\pi/8$ | Step 3 | +0.889267 | +0.904065 | +0.822148 | +0.803956 | +0.018192 | 0.04 s |
| $\pi/8$ | Step 5 | +0.881248 | +0.922004 | +0.856996 | +0.812514 | +0.044482 | 0.92 s |
| $\pi/8$ | Step 10 | +0.904648 | +0.904833 | +0.893207 | +0.818555 | +0.074651 | 10.73 s |
| $\pi/8$ | Step 15 | +0.906484 | +0.846000 | +0.794514 | +0.766885 | +0.027628 | 24.81 s |
| $\pi/8$ | Step 20 | +0.916639 | +0.850956 | +0.821892 | +0.780019 | +0.041873 | 31.46 s |
| $\pi/8$ | Step 25 | +0.860772 | +0.876666 | +0.878968 | +0.754609 | +0.124359 | 37.02 s |
| $\pi/8$ | Step 30 | +0.853331 | +0.873218 | +0.840197 | +0.745144 | +0.095053 | 43.46 s |
| $\pi/8$ | Step 40 | +0.771613 | +0.821751 | +0.796381 | +0.634073 | +0.162308 | 64.85 s |
| $\pi/8$ | Step 50 | +0.790847 | +0.772164 | +0.752203 | +0.610663 | +0.141540 | 87.85 s |
| $\pi/8$ | Step 60 | +0.682897 | +0.736330 | +0.732428 | +0.502838 | **+0.229590** | 120.46 s |
| $\pi/4$ (0.785398 rad) | Step 1 | +0.707107 | +0.707107 | +0.500000 | +0.500000 | +0.000000 | 0.00 s |
| $\pi/4$ | Step 2 | +0.750000 | +0.500000 | +0.500000 | +0.375000 | **+0.125000** | 0.00 s |
| $\pi/4$ | Step 3 | +0.464039 | +0.530330 | +0.351563 | +0.246094 | **+0.105469** | 0.03 s |
| $\pi/4$ | Step 5 | +0.380829 | +0.487690 | +0.351776 | +0.185727 | +0.166050 | 8.24 s |
| $\pi/4$ | Step 10 | +0.501393 | +0.470027 | +0.382308 | +0.235668 | +0.146640 | 59.96 s |
| $\pi/4$ | Step 15 | +0.256759 | +0.292473 | +0.302508 | +0.075095 | +0.227413 | 97.41 s |
| $\pi/4$ | Step 20 | +0.257958 | +0.227020 | +0.219088 | +0.058562 | +0.160526 | 123.49 s |
| $\pi/4$ | Step 25 | +0.150259 | +0.159910 | +0.190418 | +0.024028 | +0.166390 | 136.19 s |
| $\pi/4$ | Step 30 | +0.143812 | +0.115506 | +0.157676 | +0.016611 | +0.141065 | 147.39 s |
| $\pi/4$ | Step 40 | +0.082904 | +0.065109 | +0.111475 | +0.005398 | +0.106077 | 175.40 s |
| $\pi/4$ | Step 50 | +0.050159 | +0.038411 | +0.077608 | +0.001927 | +0.075682 | 176.21 s |
| $\pi/4$ | Step 60 | +0.030673 | +0.024456 | +0.053516 | +0.000750 | **+0.052766** | 172.66 s |
| $3\pi/8$ (1.178097 rad) | Step 1 | +0.382683 | +0.382683 | +0.146447 | +0.146447 | +0.000000 | 0.00 s |
| $3\pi/8$ | Step 2 | +0.271447 | +0.146447 | +0.146447 | +0.039752 | +0.106694 | 0.00 s |
| $3\pi/8$ | Step 3 | +0.068152 | +0.103878 | +0.039131 | +0.007079 | +0.032052 | 0.03 s |
| $3\pi/8$ | Step 5 | +0.019482 | +0.060571 | +0.022868 | +0.001180 | +0.021688 | 14.14 s |
| $3\pi/8$ | Step 10 | +0.002872 | +0.006305 | +0.003080 | +0.000018 | +0.003062 | 120.24 s |
| $3\pi/8$ | Step 15 | +0.000000 | +0.000634 | +0.000177 | +0.000000 | +0.000177 | 120.57 s |
| $3\pi/8$ | Steps 20–60 | +0.000000 | +0.000000 | +0.000000 | +0.000000 | +0.000000 | ~118 s/step |
| $\pi/2$ (1.570796 rad) | Steps 1–60 | +0.000000 | +0.000000 | +0.000000 | +0.000000 | +0.000000 | **0.05 s total** |

---

## 4. Hardware Metrology, Autopoietic Condition Clamping, & Protocol A Lifecycle

- **Blind Noise Inversion & IQM Emerald 54Q Telemetry:** Extracts decay rates ($p_{\text{decay}}$) solely from empirical identity baselines ($\theta_h = 0$). On IQM Emerald 54Q (`Job 01a21e2b-5e61-722a-8994-c0a9811e1ec9`, 5.1822 s dwell time, 1,000 shots) preparing $|\Psi_{\text{GHZ}}\rangle = (|000\rangle + |111\rangle)/\sqrt{2}$ with stabilizers $S_1 = Z_0 Z_1 = +1$ and $S_2 = Z_1 Z_2 = +1$:
  - Raw Physical GHZ Yield: **96.10%** (`|000>`: 460 shots / 46.00%, `|111>`: 501 shots / 50.10%, 961/1,000 valid coincidences).
  - Post-Selected Stabilizer Subspace Yield: **100.00%** (961/961 retained after isolating 39 leakage shots / 3.90%).
  - Shot-Noise Audit: $p_{\text{measured}}(000) \approx 0.478668$, $\sigma_{\text{shot}} \approx 0.016114$, $Z \approx 1.32 < 3.00$.
- **Autopoietic Condition Clamping & Cardano–Viète Solver:** Evaluates the Hessian spectrum every $\Delta t = 20\text{ ms}$ and enforces $\kappa_{\text{clamped}}(H) = \frac{\lambda_{\max}(H) + \alpha}{\lambda_{\min}(H) + \alpha} \le 18.50$ using Tikhonov parameter $\alpha = \frac{\lambda_{\max}(H) - 18.50\lambda_{\min}(H)}{17.50}$, paired with closed-form $\mathcal{O}(1)$ Viète trigonometric root projection for $x^3 - x + \frac{\epsilon}{4}h_{\text{eff}} = 0$.
- **Protocol A 6-Stage Evidence Lifecycle & Merkle-DAG:** `FREEZE` $\to$ `RUN` $\to$ `SEAL` (SHA-256 JSON) $\to$ `ADJUDICATE` $\to$ `FALSIFY` $\to$ `PRESERVE`.
  - Leaf 1: `ibm_127_eagle_causal_lightcone_exact_receipt.json`
  - Leaf 2: `ibm_127_eagle_part1_steps1_to_60_receipt.json`
  - Leaf 3: `iqm_live_hardware_protocol_a_test_receipt.json`
  - Leaf 4: `iqm_comparison_report.csv` (24-circuit star-cluster calibration, 196,608 shots)
  - Root Seal: `SOVEREIGN_MERKLE_IMMUTABLE_SEALS.json` — CERN Zenodo Deposition ID `24633750` (`DOI: 10.5281/zenodo.24633750`).

---

## 5. Archival References & Repositories

1. Torky, A. (2026). *Sovereign Protocol A: Symplectic Heisenberg Dynamics (127Q Heavy-Hex) and Star-Cluster Blind Mitigation (IQM Emerald 54Q)*. CERN Zenodo Open Archive. `DOI: 10.5281/zenodo.24633750`.
2. Torky, A. (2026). *The Master Scale Invariant Monograph and Pure Quantum Operator Continuum*. OSF Collections (`https://osf.io/7m3kb/`).
3. IBM Quantum Collaboration. (2023). *Evidence for the utility of quantum computing before fault tolerance*. *Nature*, 618(7965), 500–505.
4. Tindall, J., et al. (2024). *Efficient tensor network simulation of IBM's Eagle kicked Ising experiment*. *PRX Quantum*, 5(1), 010308.
5. Begušić, T., & Chan, G. K.-L. (2023). *Fast classical simulation of evidence for the utility of quantum computing before fault tolerance*. `arXiv:2306.16372`.
6. Kechedzhi, K., et al. (2024). *Effective quantum volume, fidelity and computational cost of noisy quantum processing experiments*. *Quantum Science and Technology*, 9(2), 025008.
7. IQM Quantum Computers. (2026). *Resonance Architecture & 54-Qubit Emerald Transmon Physical Calibration Dossier*. Espoo Metrology Reports.
