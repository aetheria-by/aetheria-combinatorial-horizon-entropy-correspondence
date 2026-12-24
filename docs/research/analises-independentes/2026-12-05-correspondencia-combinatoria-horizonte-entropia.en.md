> **Note on language:** Portuguese is the authoritative original. This English version is a translation; in case of any discrepancy, the Portuguese text prevails.
>
**Languages:**

| 🇧🇷<br>**[Português](2026-12-05-correspondencia-combinatoria-horizonte-entropia.md)** | 🇮🇹<br>**[Italiano](2026-12-05-correspondencia-combinatoria-horizonte-entropia.it.md)** | 🇷🇺<br>**[Русский](2026-12-05-correspondencia-combinatoria-horizonte-entropia.ru.md)** | <a href="2026-12-05-correspondencia-combinatoria-horizonte-entropia.sco.md"><img alt="🏴󠁧󠁢󠁳󠁣󠁴󠁿 Scots" src="https://img.shields.io/badge/Scots-0065BF?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCA2MCAzNiI%2BPHJlY3Qgd2lkdGg9IjYwIiBoZWlnaHQ9IjM2IiBmaWxsPSIjMDA2NUJGIi8%2BPHBhdGggZD0iTTAgMCBMNjAgMzYgTTYwIDAgTDAgMzYiIHN0cm9rZT0iI2ZmZiIgc3Ryb2tlLXdpZHRoPSI3Ii8%2BPC9zdmc%2B"></a> | 🇬🇧<br>**[English](2026-12-05-correspondencia-combinatoria-horizonte-entropia.en.md)** | 🇪🇸<br>**[Català](2026-12-05-correspondencia-combinatoria-horizonte-entropia.ca.md)** |
|:---:|:---:|:---:|:---:|:---:|:---:|
# Combinatorial Horizon-Entropy Correspondence: what the correspondence demonstrates — and what it does not yet demonstrate

## Independent scientific analysis

**Prepared on 5 December 2026**
**Scope:** the mathematical correspondence between Bekenstein–Hawking area entropy and the factorial counting Ω = Γ(n + 1), and the postulated dynamical law that follows from it. This analysis does not evaluate any other cosmological hypothesis and does not seek to determine the origin of the Universe, the nature of dark matter or the existence of horizons with this dynamics.

---

## Summary

There is a decisive difference between saying that **a factorial function can be calibrated to reproduce an area entropy** and saying that **the horizon is counted by a factorial and evolves according to the postulated law**. The first proposition is a verifiable mathematical result: with the appropriate inversion, ln Γ(n + 1) reproduces A = S_BH/k_B with extreme precision. The second remains a hypothesis. It has not been demonstrated that n counts physical microstates, that the law dx/dτ = 1 − Q describes a real horizon, or that the equilibria of the law correspond to objects or epochs of the Universe.

The available calculations show that the Stirling inversions, the dynamical integral and the λ robustness test are internally coherent and numerically correct at the values verified. The independent re-audit of 5 December 2026, with arithmetic at 50 to 80 digits, confirmed the central numbers of revision v4. That internal coherence, however, does not automatically convert into physical content: recovering A with extreme precision is a consequence of the construction, since n is defined by the inversion of A. Any comparable monotonically growing function, calibrated in the same way, would recover A with similar precision.

Even the existence of stable equilibria would not amount to a cosmological prediction. What would be needed is an operational definition of n and of the degrees of freedom counted, treatment of the integrality of n, correct identification of the horizon in each equation, an independent origin for the volume counting, a dynamical law derived and not merely postulated, and confrontation with observations. And, even if a mathematical equilibrium were exact, that alone would not establish that the Universe passes through it, reaches it or avoids it: equilibria of a chosen family of equations and equilibria of a physical system are distinct questions.

## 1. The first boundary: calibrating an entropy is not counting a horizon

The statistical hypothesis is Ω = Γ(n + 1) and S_fat/k_B = ln Γ(n + 1). With A ≡ A_H/(4ℓ_P²) = πR_H²/ℓ_P² = S_BH/k_B, three inversions solve different problems and must not be mixed:

| Branch | Definition | What it solves |
|---|---|---|
| n₀ | n ln n = A | First approximation, omits −n in the Stirling expansion |
| n₁ | n (ln n − 1) = A | Second approximation, retains −n |
| n* | ln Γ(n* + 1) = A | Exact equality, by construction |

For non-integer n, the gamma function is the mathematical continuation of the factorial; it does not automatically follow from this that it is a number of integer states. This caveat is in the v4 texts themselves and is decisive for everything that follows: Ω = Γ(n + 1) is a counting of microstates only when n is an integer.

The numerical verification of the calibration, for the hypothetical example A = 10¹²², with rounding, was independently re-audited and confirmed:

| Quantity | v4 value | Recomputed in the re-audit |
|---|---|---|
| Relative deficit of n₀ | ~0.363243362% | 0.3632433621770637% |
| n₁ | 3.64562810885 × 10¹¹⁹ | 3.6456281088451679 × 10¹¹⁹ |
| Residual ln Γ(n₁+1) − A | 138.569515902 | 138.56951590199336 |
| n* − n₁ | ≈ −0.50334 | n₁ − n* = 0.5033379392617536 |

The residual of n₁, 138.57 in A = 10¹²², is 1.39 × 10⁻¹²⁰ in relative terms. The relative difference between n* and n₁ is about 1.38 × 10⁻¹²⁰. The numerical precision of the parametrisation, however, does not provide an independent derivation of n, of Ω or of the microstates. The n₁ branch gives a logarithmic coefficient +½ ln A; the n* branch gives zero by construction. While the model moves between branches, it does not commit to any coefficient — and it neither gains nor loses points in the test against the predictions of quantum gravity, many of which give −3/2.

It is also important not to turn a calibration fit into a derivation. Bekenstein–Hawking entropy is the input to the calculation, not its output: n is chosen so that ln Γ(n + 1) equals A. What the calculations demonstrate is that the inversion is well behaved and that the Stirling approximations have controlled residuals; what they do not demonstrate is that nature counts states in this way.

## 2. The dynamical law: postulated, not derived

The counts postulated in the base documents are N_surface = 4πR_H²/ℓ_P² = 4πx² and N_volume = 3V_H/(ℓ_P³ ln n) = 4πx³/ln n, with x = R_H/ℓ_P. Neither of these counts is derived from physical degrees of freedom, and N_volume must not be replaced by n₁. The dynamical law is postulated as dV/dt = cℓ_P²(N_surface − N_volume), whence dx/dτ = F(x) = 1 − x/ln n, with τ = t/t_P.

The integration of this law was verified. For contraction from x₀ = √(10¹²²/π) = 5.64189583548 × 10⁶⁰ to x_f, in the n₁ branch:

| x_f | Δτ (v4) | Recomputed |
|---|---|---|
| 10 | 19085.4496 t_P | 19085.449649272169 t_P |
| 10³ | 19041.7050 t_P | 19041.704965706278 t_P |
| 10¹⁰ | between 18592.6055238035 and 18592.6056045850 t_P | 18592.605524010089 t_P |

The leading term is (ln x₀)², not (ln x₀)²/2 — the /2 was an earlier error, already corrected. The arrival time at the stable equilibrium diverges logarithmically; these are times for explicitly chosen intervals, not the total time to equilibrium. The initial instantaneous scale, τ_inst ≈ 275.3011547376 t_P, is neither the total contraction time nor the equilibrium time.

The merit of the work is mathematical: the quadrature is exact where it applies, the asymptotic decomposition at large radii is controlled, and the boundary x → 0 is treated with explicit expansions. Its limit is equally concrete: a postulated law does not reproduce a cosmological dynamics. The law was not derived from a theory of gravity, from a thermodynamics of horizons or from a model of microstates; it was imposed on the counts. Nor does it test whether real horizons obey it. Comparison with cosmological times depends on hypotheses external to the calculation.

## 3. Equilibria: two branches, two sets of equilibria

In the approximate n₁ branch there is a single positive equilibrium, stable. In the exact n* branch, there are two positive equilibria in the original case λ = 1: one unstable and one stable. Values independently verified:

| Branch | x_eq | A = πx_eq² | n | F′(x_eq) | Classification |
|---|---|---|---|---|---|
| n₁ | 2.583362879643837 | 20.9662472251 | 13.2415932536 | −0.2034155869 | stable |
| n* | 0.165787751073324 | 0.0863484912 | 1.1803225529 | +3.9563847270 | unstable |
| n* | 2.442757744697504 | 18.7460888219 | 11.5047241273 | −0.1896509809 | stable |

In the approximate field, every positive initial condition tends to the single equilibrium. In the exact branch, below the smaller equilibrium the field is negative and the boundary is reached in finite time; between them, the field is positive; above the larger, negative, and the solution tends to the larger equilibrium, reached only in the limit of infinite time. The boundary x = 0 is a singular boundary, not an equilibrium: the reduced equation is not defined there, even if the volume rate is extended continuously.

A point verified by the re-audit and by Catalina's independent verification deserves emphasis: at the n₁ equilibrium, ln Γ(n₁+1) − A ≈ 2.21691208, about 10.57% of A. This is not experimental error: it is evidence that the truncated approximation does not coincide with the exact equality at this scale. The n₁ equilibrium is an equilibrium of the approximate law, not of the exact equality. The two sets of equilibria belong to different laws and must not be merged into a single physical picture.

The global proof of uniqueness, audited with no flaw found — formula for G‴, term-by-term differentiation on compacts, positivity and Rolle's argument and convexity — sustains exactly two distinct positive roots in the exact branch, for λ = 1. It is a conditional mathematical result, on the chosen family of equations, not physical evidence. The numerical search by intervals shows roots in those intervals; it does not prove that they are the only ones — uniqueness comes from the global proof, not from the scan. The interval certification done in the re-audit is by high-precision evaluation with bounds on the variation of the derivative, not a formal proof by interval arithmetic.

## 4. The λ test: mathematical robustness, not physical uncertainty

The test modifies only the weight of the volume counting in the postulated law: dx/dτ = F_λ(x) = 1 − λx/ln n*, with λ > 0. λ = 1 recovers the original law. λ is a mathematical parameter introduced to test robustness, not a measured physical quantity, an experimental error bar or an estimated physical uncertainty. The results demonstrate only properties of the chosen family of equations.

Threshold values, independently verified:

| Quantity | Value |
|---|---|
| u_c | 0.825717110820802 |
| x_c | 0.555688203734805 |
| λ_c | 1.485936007406890 |
| H′(u_c) | 1.1213802316 |
| Λ_uu(u_c) | −1.0401105336 |
| F_{λc,xx}(x_c) | −1.5455376936 |

For 0 < λ < λ_c there are two equilibria, one unstable and one stable; at λ = λ_c there is one, semi-stable, with saddle-node coalescence; for λ > λ_c there is none, and all positive trajectories reach the boundary in finite time. By varying the volume weight, the test shows that the counting and type of equilibria change in the chosen family. It does not, however, measure sensitivity to known physical errors; nor does it derive the law, validate the counts, establish a cosmological transition or prove collapse, remnant, formation or evolution of a real horizon. Extrapolation to radii of the order of ℓ_P is particularly uncertain.

## 5. The discretisation of n: the point that most weakens the equilibria

Ω = Γ(n + 1) is a counting of microstates only when n is an integer. The gamma function is a mathematical continuation; non-integer n* and n₁ are not numbers of states. The examination done in the re-audit is direct: at A ≈ 20, no integer satisfies ln Γ(n + 1) = A.

| Equilibrium | A | Continuous n | Neighbouring integers |
|---|---|---|---|
| x_eq (n₁) | 20.9662472251 | 13.2415932536 | n = 12: 19.987; n = 13: 22.552 |
| x* stable | 18.7460888219 | 11.5047241273 | n = 11: 17.502; n = 12: 19.987 |
| x* unstable | 0.0863484912 | 1.1803225529 | n = 0: 0; n = 1: 0; n = 2: 0.693 |

Consequence: the exact equilibria have no integer counterpart. They are artefacts of the gamma continuation, not fixed points of a discrete counting. A dynamics with integer n would be discontinuous, with jumps at each integer; the continuous law is a smoothing that needs to be declared as such.

At A = 10¹²² the picture reverses: a single integer step changes ln Γ by ~ln n₁ ≈ 275.3, that is, 2.75 × 10⁻¹²⁰ in relative terms — negligible. Discretisation is irrelevant in the cosmological calibration and decisive at the small-scale equilibria. It is exactly there that v4 makes its strongest claims — two equilibria, λ threshold — and it is there that the continuous-n hypothesis least sustains itself as a counting. Either continuous n is declared by convention, accepting that the equilibria are those of the continuation, or an integer-jump dynamics is constructed and what survives of it is verified.

## 6. Thermodynamics: which horizon?

The same formal expressions in the base files are E_H = c⁴R_H/(2G_N), S_BH = k_BπR_H²c³/(ℏG_N), V_H = 4πR_H³/3. For a Schwarzschild black hole, R_H = R_S and T_H = ℏc/(4πk_BR_H); the standard first law closes in these variables with no pressure term, and w = 1/3 is not deduced from this. For the pure de Sitter cosmological horizon, with T_GH = ℏc/(2πk_BR_H), formally imposing dE_H = T_GHdS_BH − P_path dV_H gives P_path/ρ_H = 1/3. This pressure is formal and depends on the energy, temperature, volume and convention adopted; it is not an established local physical pressure, nor does it demonstrate radiation or an equation of state. For the de Sitter vacuum content, p_dS = −ρ_H and w = −1. Do not mix the two horizon identifications.

The horizon/thermodynamics coherence — Schwarzschild versus de Sitter, the Gibbons–Hawking factor of 2, the work term — was recorded in the memorandum, not re-examined in the re-audit. Before any new calculation, it is necessary to fix which horizon is in use in each equation and which definition of energy, temperature and volume accompanies it. Without this, the dynamical law and the thermodynamics may be speaking of different objects under the same symbol R_H.

## 7. What is excluded

The interpretation of the stable equilibria as Planck-mass dark-matter remnants, with an induced gravitational-wave peak at ~56 Hz, was rejected on 2026-12-04 and is not part of this project. It is not revived here, not even as a secondary hypothesis: in the verified calculations there is no basis for associating the equilibria with remnants, with dark matter or with a gravitational signal.

## 8. A chain of results does not by itself produce a cosmological theory

It is useful to decompose the question into conditional levels: (i) there being a microstate counting that the gamma function represents; (ii) that counting being Bekenstein–Hawking entropy; (iii) the postulated dynamical law describing a real horizon; (iv) the equilibria of the law corresponding to states or epochs of the Universe; (v) there being observations that distinguish this proposal from other calibrations. Evidence for one level does not substitute for evidence for another. The product of these steps would only be a quantitative theory if each term were estimated for representative definitions and conditions, with dependencies and uncertainties treated. The material examined here provides no basis for asserting a cosmological dynamics, a microstate counting or a horizon transition.

A parameter called λ in this model requires particular caution: it represents the weight of the volume counting in the postulated law, according to the operational definition of the test. It is not, by itself, a physical uncertainty, an error bar, a constant of nature or a probability. To convert any threshold of this type into a physical statement, additional factors, empirically or theoretically justified, and a clear definition of what λ measures in the world would be needed.

## Conclusion

The evidential picture is asymmetric. **Factorial calibration of area entropy: demonstrated as a mathematical construction, with controlled residuals.** **Inversions, dynamical integral, equilibria and λ threshold: numerically verified and, in the case of the global proof, audited with no flaw found — as conditional mathematics.** **Physical counting of microstates, dynamical law of a real horizon, cosmological equilibria and horizon transitions: not demonstrated.**

This conclusion is not a proof of impossibility. It is a delimitation of what the calculations allow to be asserted. The hypothesis deserves investigation because the correspondence is mathematically sharp and the calculations are verifiable; but "mathematically coherent" does not mean "physically true", and "close fit" does not mean "demonstrated mechanism". Decisive progress depends on an operational definition of n, treatment of integrality, an independent origin for N_volume, a derived law and confrontation with observations.

---

## Primary sources examined

The interpretations above were checked against the sources below. Where access to the full text was limited, the analysis restricts its statements to the material actually examined, without filling gaps by inference.

1. **Combinatorial Horizon-Entropy Correspondence, revision v4.** "Three-part analysis, revision 4" and "Calculation in equations, revision 4", docs/current/analysis-v4.md and calculations-v4.md in the project repository, with the corresponding PDFs. Sources for the special identities: NIST DLMF, Stirling (https://dlmf.nist.gov/5.11), Euler product (https://dlmf.nist.gov/5.8.E2) and digamma (https://dlmf.nist.gov/5.4.E14).
2. **Independent re-audit v4, 5 December 2026.** Verification with mpmath at 50 and 80 digits of the inversions, the dynamical integral, the equilibria, the λ threshold, the global proof of Q‴ > 0, interval certification and the discretisation of n. Local working report; the values cited here were recomputed in that audit.
3. **Jacobson, T.** "Introductory Lectures on Black Hole Thermodynamics." (https://www.physics.umd.edu/grt/taj/776b/lectures.pdf). Conventions of black-hole thermodynamics; grounds identities and conventions, does not validate the postulated dynamical model.
4. **Myung, Y. S. (2007).** "Thermodynamics of Schwarzschild-de Sitter black hole." arXiv:0712.3315 (https://arxiv.org/abs/0712.3315). Discussion of normalisation and energy in cosmological horizons.
5. **Bekenstein, J. D. (1973).** "Black holes and entropy." *Physical Review D* 7, 2333–2346. DOI: [10.1103/PhysRevD.7.2333](https://doi.org/10.1103/PhysRevD.7.2333). Origin of area entropy; cited as the source of the calibrated formula, not as validation of the factorial correspondence.
6. **Hawking, S. W. (1975).** "Particle creation by black holes." *Communications in Mathematical Physics* 43, 199–220. DOI: [10.1007/BF02345020](https://doi.org/10.1007/BF02345020). Hawking temperature; cited as the source of horizon thermodynamics.

## Limits of this analysis

This is an independent and delimited synthesis, not a systematic review nor a complete reanalysis of the project's historical documents. The v4 texts and the re-audit of 5 December 2026 were examined directly, within the limits stated for each point. The historical v2–v5 PDFs in the archive, the script src/equilibrium_checks.py, the arrival time at the boundary T − τ₀ ≈ 0.07237702458, and the example roots for λ = 0.5 and λ = 1.4 were not re-audited. Horizon/thermodynamics coherence was not re-examined here. All conclusions must remain conditional on the mathematical and modelling limits described. The informal name "Factorial Universe" designates the same project in working notes; the project name is Combinatorial Horizon-Entropy Correspondence.
