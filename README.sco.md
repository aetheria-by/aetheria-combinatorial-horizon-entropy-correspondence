**Leids:**

| 🇧🇷<br>**[Português](README.md)** | 🇮🇹<br>**[Italiano](README.it.md)** | 🇷🇺<br>**[Русский](README.ru.md)** | <a href="README.sco.md"><img alt="🏴󠁧󠁢󠁳󠁣󠁴󠁿 Scots" src="https://img.shields.io/badge/Scots-0065BF?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCA2MCAzNiI%2BPHJlY3Qgd2lkdGg9IjYwIiBoZWlnaHQ9IjM2IiBmaWxsPSIjMDA2NUJGIi8%2BPHBhdGggZD0iTTAgMCBMNjAgMzYgTTYwIDAgTDAgMzYiIHN0cm9rZT0iI2ZmZiIgc3Ryb2tlLXdpZHRoPSI3Ii8%2BPC9zdmc%2B"></a> | 🇬🇧<br>**[English](README.en.md)** | 🇪🇸<br>**[Català](README.ca.md)** |
|:---:|:---:|:---:|:---:|:---:|:---:|

> Scots owersettin o the Portuguese oreeginal: [README.md](README.md). The Portuguese text is the authoritative ane.

# Combinatorial Correspondence atween Horizon an Entropy

**Aetheria · exploratory mathematical investigation**

This project examines a mathematical correspondence atween the Bekenstein–Hawking area entropy an the gamma function; it also studies a hypothetical law for the evolution o a horizon radius. "Correspondence" here denotes a mathematical parametrisation, no a confirmed cosmological theory nor a physical derivation o microstates.

## Main contents

The documents compare three inversions o the area relation, includin the approximate calibration bi Lambert $W$ an the exact definition bi $\ln\Gamma(n_*+1)=A$. Thay syne analyse postulated surface an volume coonts, the equilibria o the reduced dynamical equation, the time integration, an a test family parametrised bi $\lambda$. The editable sources contain the complete proofs an calculations.

| Material | Editable source | PDF |
|---|---|---|
| Combinatorial correspondence, text, 2026-12-14 | — | [PDF](docs/current/correspondencia-combinatoria-2026-12-14-texto.pt.pdf) |
| Combinatorial correspondence, calculation alane, 2026-12-14 | — | [PDF](docs/current/correspondencia-combinatoria-2026-12-14-calculo.pt.pdf) |
| Calculations in equations, revision 4 | [Markdown](docs/current/calculations-v4.sco.md) | [PDF](docs/current/calculations-v4.pdf) |
| Analysis in three pairts, revision 4 | [Markdown](docs/current/analysis-v4.sco.md) | [PDF](docs/current/analysis-v4.pdf) |
| Note on dynamics, boundary an equilibria | [Markdown](notes/dynamics-boundary-equilibria.sco.md) | — |
| Selected numerical checks | [Python script](src/equilibrium_checks.py) | — |

## Historical archive

The [historical archive index](docs/history/README.sco.md) brings thegither the 22 versions submitted an the [separate reconstruction o the first formulation](docs/history/primeira-formulacao-reconstrucao-historica.pdf), whase oreeginal date hasna been established — 23 files in total: 1 reconstruction + 11 wi nae revision nummer stated + 2 v2 + 1 v3 + 6 v4 + 2 v5. The order is as follows: first, the reconstruction; syne, the documents wi nae stated nummer, ordered juist bi the generation stamp o the source PDFs, as an archival convenience, no as a confirmed revision date; finally, the nummered revisions v2, v3, v4 an v5. "Source PDF #" pynts tae the position in the list o 22 files received, no tae a version nummer. The historical editions preserve the mathematical content o the sources, but thay dinna replace the current documents. Revision 4, o 3 December 2026, is historical; the current version is that o 14 December 2026. The technical text is in Portuguese. The script reproduces some numerical values; it disna replace the analytical proofs, nor dis it validate a physical interpretation.

## Current version

The current version is that o **14 December 2026**, wi text an calculation alane, in the five leids. It is the main reference. Revision 4, o 3 December 2026, an the v5 PDFs, o 25 November 2026, bide as history; dinna uise either as the main reference.

## Repository structure

```
.
├── README.md
├── requirements.txt
├── docs/
│   ├── current/
│   │   ├── calculations-v4.md
│   │   ├── calculations-v4.pdf
│   │   ├── analysis-v4.md
│   │   └── analysis-v4.pdf
│   └── history/
│       ├── README.md
│       ├── primeira-formulacao-reconstrucao-historica.pdf
│       └── [22 reformulated PDFs]
├── notes/
│   └── dynamics-boundary-equilibria.md
└── src/
    └── equilibrium_checks.py
```

- `docs/current/` — the current version, o 14 December 2026, in PDF wi text an calculation alane, in the five leids; also the historical revision 4 documents, in editable Markdown an in PDF. Stairt wi the 2026-12-14 version.
- `docs/history/` — historical archive, 23 files in total. The index is in `docs/history/README.md`. This file disna replace the current series; for the current interpretation, see the limits o interpretation in this README.
- `notes/dynamics-boundary-equilibria.md` — note on dynamics, boundary an equilibria: there are twa exact equilibria, agin a single approximate equilibrium; the global coont is proved.
- `src/equilibrium_checks.py` — selected numerical checks. The script reproduces roots, slopes an a boundary coefficient.
- `requirements.txt` — dependency o the script: `mpmath`.

## Hou tae reproduce the numerical checks

```bash
pip install -r requirements.txt
python src/equilibrium_checks.py
```

The script warks wi 70 internal digits an reproduces selected numerical values. It isna a physical simulation; it disna replace the analytical proofs, nor dis it validate a physical interpretation.

## Limits o interpretation

- **State coontin:** Tae calibrate the entropy, the hypothesis $\Omega=\Gamma(n+1)$ wis adopted. Gin $n$ isna an integer, $\Gamma$ is a mathematical continuation o the factorial, no a coont automatically derived frae microstates.
- **Horizon speed:** $|dR_H/dt|$ is the rate o chynge o a geometrical horizon radius. Even gin it exceeds $c$, it shouldna automatically be interpretit as the local speed o matter or o an observer.
- **Time scales:** **Instantaneous** is the scale o approximately $275.3\,t_P$, calculatit frae the initial rate in the example $A_0=10^{122}$. Different frae it is the estimated integration o approximately $1.86\times10^4\,t_P$ for the chosen interval atween $x_0$ an $x_f=10$. This interval isna the total time tae the stable equilibrium, whilk diverges in the model; gin interpretit as physical cosmic history, the integrated scale bides incompatible wi the observed cosmological evolution.
- **Horizon energy an thermodynamics:** In appropriate FRW contexts, for example on the apparent horizon sphere, $E_H=c^4R_H/(2G)$ may coincide wi the Misner–Sharp energy; this, houiver, disna mak the expression a universal energy for ony horizon. The temperature an the first-law relation uised for Schwarzschild an for de Sitter are different. Ony pressure or wark term should be treatit as formal till horizon, energy, entropy, temperature, volume an wark terms are defined in a mutually consistent wey. See [Cai an Kim](https://arxiv.org/abs/hep-th/0501055) for the thermodynamic formulation on the FRW apparent horizon.
- **Generalised second law:** The faa o $S_{fat}$ alang a trajectory o the postulated law is a tension in the model. It disna bi itsel demonstrate a violation o the generalised second law, seein the total entropy balance, includin matter an horizon, hasna been established.
- **Parameter $\lambda$:** The threshold an the coalescence o equilibria are mathematical results o the assumed family o equations. $\lambda$ isna a measured physical uncertainty, an the test disna demonstrate a real cosmological transition.

The results are conditional on the definitions an laws postulated. It isna claimt that the hypothesis has been proved, that the equilibria are physical remnants, or that the model describes the evolution o the real Universe.

## Supportin references

The documents discuss the mathematical sources an horizon conventions, wi references tae the [NIST Digital Library of Mathematical Functions](https://dlmf.nist.gov/5.11), tae [Jacobson's notes on black hole thermodynamics](https://www.physics.umd.edu/grt/taj/776b/lectures.pdf), tae the study bi [Myung on Schwarzschild–de Sitter thermodynamics](https://arxiv.org/abs/0712.3315) an tae the article bi [Cai an Kim on the FRW apparent horizon](https://arxiv.org/abs/hep-th/0501055). Thae sources support the identities an conventions; thay dinna, houiver, validate the dynamical law proposed in this project.
