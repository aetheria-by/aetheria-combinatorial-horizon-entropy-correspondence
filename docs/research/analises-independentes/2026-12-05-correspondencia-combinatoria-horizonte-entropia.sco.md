> **Note on leid:** Portuguese is the authoritative oreeginal. This Scots version is an owersettin; gin there is ony discrepancy, the Portuguese text prevails.
>
**Leids:**

| 🇧🇷<br>**[Português](2026-12-05-correspondencia-combinatoria-horizonte-entropia.md)** | 🇮🇹<br>**[Italiano](2026-12-05-correspondencia-combinatoria-horizonte-entropia.it.md)** | 🇷🇺<br>**[Русский](2026-12-05-correspondencia-combinatoria-horizonte-entropia.ru.md)** | <a href="2026-12-05-correspondencia-combinatoria-horizonte-entropia.sco.md"><img alt="🏴󠁧󠁢󠁳󠁣󠁴󠁿 Scots" src="https://img.shields.io/badge/Scots-0065BF?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCA2MCAzNiI%2BPHJlY3Qgd2lkdGg9IjYwIiBoZWlnaHQ9IjM2IiBmaWxsPSIjMDA2NUJGIi8%2BPHBhdGggZD0iTTAgMCBMNjAgMzYgTTYwIDAgTDAgMzYiIHN0cm9rZT0iI2ZmZiIgc3Ryb2tlLXdpZHRoPSI3Ii8%2BPC9zdmc%2B"></a> | 🇬🇧<br>**[English](2026-12-05-correspondencia-combinatoria-horizonte-entropia.en.md)** | 🇪🇸<br>**[Català](2026-12-05-correspondencia-combinatoria-horizonte-entropia.ca.md)** |
|:---:|:---:|:---:|:---:|:---:|:---:|
# Combinatorial Horizon-Entropy Correspondence: whit the correspondence demonstrates — an whit it disna demonstrate yet

## Independent scientific analysis

**Prepared on 5 December 2026**
**Scope:** the mathematical correspondence atween Bekenstein–Hawking area entropy an the factorial coontin Ω = Γ(n + 1), an the postulated dynamical law that follows frae it. This analysis disna evaluate ony ither cosmological hypothesis an disna seek tae determine the origin o the Universe, the nature o dark matter or the existence o horizons wi this dynamics.

---

## Summary

There is a decisive difference atween sayin that **a factorial function can be calibrated tae reproduce an area entropy** an sayin that **the horizon is coontit bi a factorial an evolves accordin tae the postulated law**. The first proposition is a verifiable mathematical result: wi the appropriate inversion, ln Γ(n + 1) reproduces A = S_BH/k_B wi extreme precision. The second bides a hypothesis. It hasna been demonstrated that n coonts physical microstates, that the law dx/dτ = 1 − Q describes a real horizon, or that the equilibria o the law correspond tae objects or epochs o the Universe.

The available calculations shaw that the Stirling inversions, the dynamical integral an the λ robustness test are internally coherent an numerically correct at the values verified. The independent re-audit o 5 December 2026, wi arithmetic at 50 tae 80 digits, confirmed the central nummers o revision v4. That internal coherence, houiver, disna automatically convert intae physical content: recoverin A wi extreme precision is a consequence o the construction, seein n is defined bi the inversion o A. Ony comparable monotonically growin function, calibrated in the same wey, would recover A wi similar precision.

Even the existence o stable equilibria wouldna amoont tae a cosmological prediction. Whit would be needed is an operational definition o n an o the degrees o freedom coontit, treatment o the integrality o n, correct identification o the horizon in ilka equation, an independent origin for the volume coontin, a dynamical law derived an no juist postulated, an confrontation wi observations. An, even gin a mathematical equilibrium were exact, that alane wouldna establish that the Universe passes throu it, reaches it or avoids it: equilibria o a chosen family o equations an equilibria o a physical system are distinct questions.

## 1. The first boundary: calibratin an entropy isna coontin a horizon

The statistical hypothesis is Ω = Γ(n + 1) an S_fat/k_B = ln Γ(n + 1). Wi A ≡ A_H/(4ℓ_P²) = πR_H²/ℓ_P² = S_BH/k_B, three inversions solve different problems an maunna be mixed:

| Branch | Definition | Whit it solves |
|---|---|---|
| n₀ | n ln n = A | First approximation, omits −n in the Stirling expansion |
| n₁ | n (ln n − 1) = A | Second approximation, retains −n |
| n* | ln Γ(n* + 1) = A | Exact equality, bi construction |

For non-integer n, the gamma function is the mathematical continuation o the factorial; it disna automatically follow frae this that it is a nummer o integer states. This caveat is in the v4 texts thaimsels an is decisive for awthin that follows: Ω = Γ(n + 1) is a coontin o microstates juist whan n is an integer.

The numerical verification o the calibration, for the hypothetical example A = 10¹²², wi roondin, wis independently re-audited an confirmed:

| Quantity | v4 value | Recomputed in the re-audit |
|---|---|---|
| Relative deficit o n₀ | ~0.363243362% | 0.3632433621770637% |
| n₁ | 3.64562810885 × 10¹¹⁹ | 3.6456281088451679 × 10¹¹⁹ |
| Residual ln Γ(n₁+1) − A | 138.569515902 | 138.56951590199336 |
| n* − n₁ | ≈ −0.50334 | n₁ − n* = 0.5033379392617536 |

The residual o n₁, 138.57 in A = 10¹²², is 1.39 × 10⁻¹²⁰ in relative terms. The relative difference atween n* an n₁ is aboot 1.38 × 10⁻¹²⁰. The numerical precision o the parametrisation, houiver, disna provide an independent derivation o n, o Ω or o the microstates. The n₁ branch gies a logarithmic coefficient +½ ln A; the n* branch gies zero bi construction. While the model moves atween branches, it disna commit tae ony coefficient — an it naither gains nor loses pynts in the test agin the predictions o quantum gravity, mony o whilk gie −3/2.

It is also important no tae turn a calibration fit intae a derivation. Bekenstein–Hawking entropy is the input tae the calculation, no its output: n is chosen sae that ln Γ(n + 1) equals A. Whit the calculations demonstrate is that the inversion is weel behaved an that the Stirling approximations hae controlled residuals; whit thay dinna demonstrate is that nature coonts states in this wey.

## 2. The dynamical law: postulated, no derived

The coonts postulated in the base documents are N_surface = 4πR_H²/ℓ_P² = 4πx² an N_volume = 3V_H/(ℓ_P³ ln n) = 4πx³/ln n, wi x = R_H/ℓ_P. Naither o thae coonts is derived frae physical degrees o freedom, an N_volume maunna be replaced bi n₁. The dynamical law is postulated as dV/dt = cℓ_P²(N_surface − N_volume), whence dx/dτ = F(x) = 1 − x/ln n, wi τ = t/t_P.

The integration o this law wis verified. For contraction frae x₀ = √(10¹²²/π) = 5.64189583548 × 10⁶⁰ tae x_f, in the n₁ branch:

| x_f | Δτ (v4) | Recomputed |
|---|---|---|
| 10 | 19085.4496 t_P | 19085.449649272169 t_P |
| 10³ | 19041.7050 t_P | 19041.704965706278 t_P |
| 10¹⁰ | atween 18592.6055238035 an 18592.6056045850 t_P | 18592.605524010089 t_P |

The leadin term is (ln x₀)², no (ln x₀)²/2 — the /2 wis an earlier error, already corrected. The arrival time at the stable equilibrium diverges logarithmically; thae are times for explicitly chosen intervals, no the total time tae equilibrium. The initial instantaneous scale, τ_inst ≈ 275.3011547376 t_P, is naither the total contraction time nor the equilibrium time.

The merit o the wark is mathematical: the quadrature is exact whaur it applies, the asymptotic decomposition at big radii is controlled, an the boundary x → 0 is treatit wi explicit expansions. Its limit is equally concrete: a postulated law disna reproduce a cosmological dynamics. The law wisna derived frae a theory o gravity, frae a thermodynamics o horizons or frae a model o microstates; it wis imposed on the coonts. Nor dis it test whether real horizons obey it. Comparison wi cosmological times depends on hypotheses external tae the calculation.

## 3. Equilibria: twa branches, twa sets o equilibria

In the approximate n₁ branch there is a single positive equilibrium, stable. In the exact n* branch, there are twa positive equilibria in the oreeginal case λ = 1: ane unstable an ane stable. Values independently verified:

| Branch | x_eq | A = πx_eq² | n | F′(x_eq) | Classification |
|---|---|---|---|---|---|
| n₁ | 2.583362879643837 | 20.9662472251 | 13.2415932536 | −0.2034155869 | stable |
| n* | 0.165787751073324 | 0.0863484912 | 1.1803225529 | +3.9563847270 | unstable |
| n* | 2.442757744697504 | 18.7460888219 | 11.5047241273 | −0.1896509809 | stable |

In the approximate field, ilka positive initial condition tends tae the single equilibrium. In the exact branch, ablow the smawer equilibrium the field is negative an the boundary is reached in finite time; atween thaim, the field is positive; abuin the bigger, negative, an the solution tends tae the bigger equilibrium, reached juist in the limit o infinite time. The boundary x = 0 is a singular boundary, no an equilibrium: the reduced equation isna defined there, even gin the volume rate is extended continuously.

A pynt verified bi the re-audit an bi Catalina's independent verification deserves emphasis: at the n₁ equilibrium, ln Γ(n₁+1) − A ≈ 2.21691208, aboot 10.57% o A. This isna experimental error: it is evidence that the truncated approximation disna coincide wi the exact equality at this scale. The n₁ equilibrium is an equilibrium o the approximate law, no o the exact equality. The twa sets o equilibria belang tae different laws an maunna be merged intae a single physical picture.

The global proof o uniqueness, audited wi nae flaw fund — formula for G‴, term-bi-term differentiation on compacts, positivity an Rolle's argument an convexity — sustains exactly twa distinct positive roots in the exact branch, for λ = 1. It is a conditional mathematical result, on the chosen family o equations, no physical evidence. The numerical search bi intervals shaws roots in thae intervals; it disna prove that thay are the anely anes — uniqueness comes frae the global proof, no frae the scan. The interval certification done in the re-audit is bi high-precision evaluation wi bounds on the variation o the derivative, no a formal proof bi interval arithmetic.

## 4. The λ test: mathematical robustness, no physical uncertainty

The test modifies juist the wecht o the volume coontin in the postulated law: dx/dτ = F_λ(x) = 1 − λx/ln n*, wi λ > 0. λ = 1 recovers the oreeginal law. λ is a mathematical parameter introduced tae test robustness, no a measured physical quantity, an experimental error bar or an estimated physical uncertainty. The results demonstrate juist properties o the chosen family o equations.

Threshold values, independently verified:

| Quantity | Value |
|---|---|
| u_c | 0.825717110820802 |
| x_c | 0.555688203734805 |
| λ_c | 1.485936007406890 |
| H′(u_c) | 1.1213802316 |
| Λ_uu(u_c) | −1.0401105336 |
| F_{λc,xx}(x_c) | −1.5455376936 |

For 0 < λ < λ_c there are twa equilibria, ane unstable an ane stable; at λ = λ_c there is ane, semi-stable, wi saddle-node coalescence; for λ > λ_c there is nane, an aw positive trajectories reach the boundary in finite time. Bi varyin the volume wecht, the test shaws that the coontin an type o equilibria chynge in the chosen family. It disna, houiver, measure sensitivity tae kent physical errors; nor dis it derive the law, validate the coonts, establish a cosmological transition or prove collapse, remnant, formation or evolution o a real horizon. Extrapolation tae radii o the order o ℓ_P is particularly uncertain.

## 5. The discretisation o n: the pynt that maist weakens the equilibria

Ω = Γ(n + 1) is a coontin o microstates juist whan n is an integer. The gamma function is a mathematical continuation; non-integer n* an n₁ arena nummers o states. The examination done in the re-audit is direct: at A ≈ 20, nae integer satisfies ln Γ(n + 1) = A.

| Equilibrium | A | Continuous n | Neighbourin integers |
|---|---|---|---|
| x_eq (n₁) | 20.9662472251 | 13.2415932536 | n = 12: 19.987; n = 13: 22.552 |
| x* stable | 18.7460888219 | 11.5047241273 | n = 11: 17.502; n = 12: 19.987 |
| x* unstable | 0.0863484912 | 1.1803225529 | n = 0: 0; n = 1: 0; n = 2: 0.693 |

Consequence: the exact equilibria hae nae integer counterpart. Thay are artefacts o the gamma continuation, no fixed pynts o a discrete coontin. A dynamics wi integer n would be discontinuous, wi jumps at ilka integer; the continuous law is a smoothin that needs tae be declared as sic.

At A = 10¹²² the picture reverses: a single integer step chynges ln Γ bi ~ln n₁ ≈ 275.3, that is, 2.75 × 10⁻¹²⁰ in relative terms — negligible. Discretisation is irrelevant in the cosmological calibration an decisive at the sma-scale equilibria. It is exactly there that v4 maks its strangest claims — twa equilibria, λ threshold — an it is there that the continuous-n hypothesis least sustains itsel as a coontin. Either continuous n is declared bi convention, acceptin that the equilibria are thae o the continuation, or an integer-jump dynamics is constructed an whit survives o it is verified.

## 6. Thermodynamics: whilk horizon?

The same formal expressions in the base files are E_H = c⁴R_H/(2G_N), S_BH = k_BπR_H²c³/(ℏG_N), V_H = 4πR_H³/3. For a Schwarzschild black hole, R_H = R_S an T_H = ℏc/(4πk_BR_H); the standard first law closes in thae variables wi nae pressure term, an w = 1/3 isna deduced frae this. For the pure de Sitter cosmological horizon, wi T_GH = ℏc/(2πk_BR_H), formally imposin dE_H = T_GHdS_BH − P_path dV_H gies P_path/ρ_H = 1/3. This pressure is formal an depends on the energy, temperature, volume an convention adopted; it isna an established local physical pressure, nor dis it demonstrate radiation or an equation o state. For the de Sitter vacuum content, p_dS = −ρ_H an w = −1. Dinna mix the twa horizon identifications.

The horizon/thermodynamics coherence — Schwarzschild versus de Sitter, the Gibbons–Hawking factor o 2, the wark term — wis recorded in the memorandum, no re-examined in the re-audit. Afore ony new calculation, it is necessary tae fix whilk horizon is in uise in ilka equation an whilk definition o energy, temperature an volume accompanies it. Athoot this, the dynamical law an the thermodynamics may be speakin o different objects unner the same symbol R_H.

## 7. Whit is excluded

The interpretation o the stable equilibria as Planck-mass dark-matter remnants, wi an induced gravitational-wave peak at ~56 Hz, wis rejected on 2026-12-04 an isna pairt o this project. It isna revived here, no even as a secondary hypothesis: in the verified calculations there is nae basis for associatin the equilibria wi remnants, wi dark matter or wi a gravitational signal.

## 8. A chain o results disna bi itsel produce a cosmological theory

It is uisefu tae decompose the question intae conditional levels: (i) there bein a microstate coontin that the gamma function represents; (ii) that coontin bein Bekenstein–Hawking entropy; (iii) the postulated dynamical law describin a real horizon; (iv) the equilibria o the law correspondin tae states or epochs o the Universe; (v) there bein observations that distinguish this proposal frae ither calibrations. Evidence for ane level disna substitute for evidence for anither. The product o thae steps would juist be a quantitative theory gin ilka term were estimated for representative definitions an conditions, wi dependencies an uncertainties treatit. The material examined here provides nae basis for assertin a cosmological dynamics, a microstate coontin or a horizon transition.

A parameter cried λ in this model requires particular caution: it represents the wecht o the volume coontin in the postulated law, accordin tae the operational definition o the test. It isna, bi itsel, a physical uncertainty, an error bar, a constant o nature or a probability. Tae convert ony threshold o this type intae a physical statement, additional factors, empirically or theoretically justified, an a clear definition o whit λ measures in the warld would be needed.

## Conclusion

The evidential picture is asymmetric. **Factorial calibration o area entropy: demonstrated as a mathematical construction, wi controlled residuals.** **Inversions, dynamical integral, equilibria an λ threshold: numerically verified an, in the case o the global proof, audited wi nae flaw fund — as conditional mathematics.** **Physical coontin o microstates, dynamical law o a real horizon, cosmological equilibria an horizon transitions: no demonstrated.**

This conclusion isna a proof o impossibility. It is a delimitation o whit the calculations allou tae be asserted. The hypothesis deserves investigation acause the correspondence is mathematically sharp an the calculations are verifiable; but "mathematically coherent" disna mean "physically true", an "close fit" disna mean "demonstrated mechanism". Decisive progress depends on an operational definition o n, treatment o integrality, an independent origin for N_volume, a derived law an confrontation wi observations.

---

## Primary sources examined

The interpretations abuin were checked agin the sources ablow. Whaur access tae the full text wis limited, the analysis restricts its statements tae the material actually examined, athoot fillin gaps bi inference.

1. **Combinatorial Horizon-Entropy Correspondence, revision v4.** "Three-pairt analysis, revision 4" an "Calculation in equations, revision 4", docs/current/analysis-v4.md an calculations-v4.md in the project repository, wi the correspondin PDFs. Sources for the special identities: NIST DLMF, Stirling (https://dlmf.nist.gov/5.11), Euler product (https://dlmf.nist.gov/5.8.E2) an digamma (https://dlmf.nist.gov/5.4.E14).
2. **Independent re-audit v4, 5 December 2026.** Verification wi mpmath at 50 an 80 digits o the inversions, the dynamical integral, the equilibria, the λ threshold, the global proof o Q‴ > 0, interval certification an the discretisation o n. Local warkin report; the values cited here were recomputed in that audit.
3. **Jacobson, T.** "Introductory Lectures on Black Hole Thermodynamics." (https://www.physics.umd.edu/grt/taj/776b/lectures.pdf). Conventions o black-hole thermodynamics; grounds identities an conventions, disna validate the postulated dynamical model.
4. **Myung, Y. S. (2007).** "Thermodynamics of Schwarzschild-de Sitter black hole." arXiv:0712.3315 (https://arxiv.org/abs/0712.3315). Discussion o normalisation an energy in cosmological horizons.
5. **Bekenstein, J. D. (1973).** "Black holes and entropy." *Physical Review D* 7, 2333–2346. DOI: [10.1103/PhysRevD.7.2333](https://doi.org/10.1103/PhysRevD.7.2333). Origin o area entropy; cited as the source o the calibrated formula, no as validation o the factorial correspondence.
6. **Hawking, S. W. (1975).** "Particle creation by black holes." *Communications in Mathematical Physics* 43, 199–220. DOI: [10.1007/BF02345020](https://doi.org/10.1007/BF02345020). Hawking temperature; cited as the source o horizon thermodynamics.

## Limits o this analysis

This is an independent an delimited synthesis, no a systematic review nor a complete reanalysis o the project's historical documents. The v4 texts an the re-audit o 5 December 2026 were examined direct, within the limits stated for ilka pynt. The historical v2–v5 PDFs in the archive, the script src/equilibrium_checks.py, the arrival time at the boundary T − τ₀ ≈ 0.07237702458, an the example roots for λ = 0.5 an λ = 1.4 werena re-audited. Horizon/thermodynamics coherence wisna re-examined here. Aw conclusions maun bide conditional on the mathematical an modellin limits described. The informal name "Factorial Universe" designates the same project in warkin notes; the project name is Combinatorial Horizon-Entropy Correspondence.
