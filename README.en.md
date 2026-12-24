**Languages:**

| 🇧🇷<br>**[Português](README.md)** | 🇮🇹<br>**[Italiano](README.it.md)** | 🇷🇺<br>**[Русский](README.ru.md)** | <a href="README.sco.md"><img alt="🏴󠁧󠁢󠁳󠁣󠁴󠁿 Scots" src="https://img.shields.io/badge/Scots-0065BF?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCA2MCAzNiI%2BPHJlY3Qgd2lkdGg9IjYwIiBoZWlnaHQ9IjM2IiBmaWxsPSIjMDA2NUJGIi8%2BPHBhdGggZD0iTTAgMCBMNjAgMzYgTTYwIDAgTDAgMzYiIHN0cm9rZT0iI2ZmZiIgc3Ryb2tlLXdpZHRoPSI3Ii8%2BPC9zdmc%2B"></a> | 🇬🇧<br>**[English](README.en.md)** | 🇪🇸<br>**[Català](README.ca.md)** |
|:---:|:---:|:---:|:---:|:---:|:---:|

> English translation of the Portuguese original: [README.md](README.md). The Portuguese text is authoritative.

# Combinatorial Correspondence between Horizon and Entropy

**Aetheria · exploratory mathematical investigation**

This project examines a mathematical correspondence between the Bekenstein–Hawking area entropy and the gamma function; it also studies a hypothetical law for the evolution of a horizon radius. "Correspondence" here denotes a mathematical parametrisation, not a confirmed cosmological theory nor a physical derivation of microstates.

## Main contents

The documents compare three inversions of the area relation, including the approximate calibration by Lambert $W$ and the exact definition by $\ln\Gamma(n_*+1)=A$. They then analyse postulated surface and volume counts, the equilibria of the reduced dynamical equation, the time integration, and a test family parametrised by $\lambda$. The editable sources contain the complete proofs and calculations.

| Material | Editable source | PDF |
|---|---|---|
| Combinatorial correspondence, text, 2026-12-14 | — | [PDF](docs/current/correspondencia-combinatoria-2026-12-14-texto.en.pdf) |
| Combinatorial correspondence, calculation only, 2026-12-14 | — | [PDF](docs/current/correspondencia-combinatoria-2026-12-14-calculo.en.pdf) |
| Calculations in equations, revision 4 | [Markdown](docs/current/calculations-v4.en.md) | [PDF](docs/current/calculations-v4.en.pdf) |
| Analysis in three parts, revision 4 | [Markdown](docs/current/analysis-v4.en.md) | [PDF](docs/current/analysis-v4.en.pdf) |
| Note on dynamics, boundary and equilibria | [Markdown](notes/dynamics-boundary-equilibria.en.md) | — |
| Selected numerical checks | [Python script](src/equilibrium_checks.py) | — |

## Historical archive

The [historical archive index](docs/history/README.md) brings together the 22 versions submitted and the [separate reconstruction of the first formulation](docs/history/primeira-formulacao-reconstrucao-historica.pdf), whose original date has not been established — 23 files in total: 1 reconstruction + 11 with no revision number stated + 2 v2 + 1 v3 + 6 v4 + 2 v5. The order is as follows: first, the reconstruction; then, the documents with no stated number, ordered only by the generation stamp of the source PDFs, as an archival convenience, not as a confirmed revision date; finally, the numbered revisions v2, v3, v4 and v5. "Source PDF #" points to the position in the list of 22 files received, not to a version number. The historical editions preserve the mathematical content of the sources, but they do not replace the current documents. Revision 4, of 3 December 2026, is historical; the current version is that of 14 December 2026. The technical text is in Portuguese. The script reproduces some numerical values; it does not replace the analytical proofs, nor does it validate a physical interpretation.

## Current version

The current version is that of **14 December 2026**, with text and calculation only, in the five languages. It is the main reference. Revision 4, of 3 December 2026, and the v5 PDFs, of 25 November 2026, remain as history; do not use either as the main reference.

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

- `docs/current/` — the current version, of 14 December 2026, in PDF with text and calculation only, in the five languages; also the historical revision 4 documents, in editable Markdown and in PDF. Start with the 2026-12-14 version.
- `docs/history/` — historical archive, 23 files in total. The index is in `docs/history/README.md`. This file does not replace the current series; for the current interpretation, see the limits of interpretation in this README.
- `notes/dynamics-boundary-equilibria.md` — note on dynamics, boundary and equilibria: there are two exact equilibria, against a single approximate equilibrium; the global count is proved.
- `src/equilibrium_checks.py` — selected numerical checks. The script reproduces roots, slopes and a boundary coefficient.
- `requirements.txt` — dependency of the script: `mpmath`.

## How to reproduce the numerical checks

```bash
pip install -r requirements.txt
python src/equilibrium_checks.py
```

The script works with 70 internal digits and reproduces selected numerical values. It is not a physical simulation; it does not replace the analytical proofs, nor does it validate a physical interpretation.

## Limits of interpretation

- **State counting:** To calibrate the entropy, the hypothesis $\Omega=\Gamma(n+1)$ was adopted. If $n$ is not an integer, $\Gamma$ is a mathematical continuation of the factorial, not a count automatically derived from microstates.
- **Horizon speed:** $|dR_H/dt|$ is the rate of change of a geometrical horizon radius. Even if it exceeds $c$, it should not automatically be interpreted as the local speed of matter or of an observer.
- **Time scales:** **Instantaneous** is the scale of approximately $275.3\,t_P$, calculated from the initial rate in the example $A_0=10^{122}$. Different from it is the estimated integration of approximately $1.86\times10^4\,t_P$ for the chosen interval between $x_0$ and $x_f=10$. This interval is not the total time to the stable equilibrium, which diverges in the model; if interpreted as physical cosmic history, the integrated scale remains incompatible with the observed cosmological evolution.
- **Horizon energy and thermodynamics:** In appropriate FRW contexts, for example on the apparent horizon sphere, $E_H=c^4R_H/(2G)$ may coincide with the Misner–Sharp energy; this, however, does not make the expression a universal energy for any horizon. The temperature and the first-law relation used for Schwarzschild and for de Sitter are different. Any pressure or work term should be treated as formal until horizon, energy, entropy, temperature, volume and work terms are defined in a mutually consistent way. See [Cai and Kim](https://arxiv.org/abs/hep-th/0501055) for the thermodynamic formulation on the FRW apparent horizon.
- **Generalised second law:** The fall of $S_{fat}$ along a trajectory of the postulated law is a tension in the model. It does not by itself demonstrate a violation of the generalised second law, since the total entropy balance, including matter and horizon, has not been established.
- **Parameter $\lambda$:** The threshold and the coalescence of equilibria are mathematical results of the assumed family of equations. $\lambda$ is not a measured physical uncertainty, and the test does not demonstrate a real cosmological transition.

The results are conditional on the definitions and laws postulated. It is not claimed that the hypothesis has been proved, that the equilibria are physical remnants, or that the model describes the evolution of the real Universe.

## Supporting references

The documents discuss the mathematical sources and horizon conventions, with references to the [NIST Digital Library of Mathematical Functions](https://dlmf.nist.gov/5.11), to [Jacobson's notes on black hole thermodynamics](https://www.physics.umd.edu/grt/taj/776b/lectures.pdf), to the study by [Myung on Schwarzschild–de Sitter thermodynamics](https://arxiv.org/abs/0712.3315) and to the article by [Cai and Kim on the FRW apparent horizon](https://arxiv.org/abs/hep-th/0501055). These sources support the identities and conventions; they do not, however, validate the dynamical law proposed in this project.
