**Idiomes:**

| 🇧🇷<br>**[Português](README.md)** | 🇮🇹<br>**[Italiano](README.it.md)** | 🇷🇺<br>**[Русский](README.ru.md)** | <a href="README.sco.md"><img alt="🏴󠁧󠁢󠁳󠁣󠁴󠁿 Scots" src="https://img.shields.io/badge/Scots-0065BF?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCA2MCAzNiI%2BPHJlY3Qgd2lkdGg9IjYwIiBoZWlnaHQ9IjM2IiBmaWxsPSIjMDA2NUJGIi8%2BPHBhdGggZD0iTTAgMCBMNjAgMzYgTTYwIDAgTDAgMzYiIHN0cm9rZT0iI2ZmZiIgc3Ryb2tlLXdpZHRoPSI3Ii8%2BPC9zdmc%2B"></a> | 🇬🇧<br>**[English](README.en.md)** | 🇪🇸<br>**[Català](README.ca.md)** |
|:---:|:---:|:---:|:---:|:---:|:---:|

> Traducció al català de [README.md](README.md). L'original en portuguès és l'autoritzat.

# Correspondència combinatòria entre horitzó i entropia

**Aetheria · investigació matemàtica exploratòria**

Aquest projecte examina una correspondència matemàtica entre l'entropia d'àrea de Bekenstein–Hawking i la funció gamma; estudia, a més, una llei hipotètica per a l'evolució del radi d'un horitzó. «Correspondència» designa aquí una parametrització matemàtica, no una teoria cosmològica confirmada ni una derivació física de microestats.

## Contingut principal

Tres inversions de la relació d'àrea es comparen als documents, entre elles la calibració aproximada per Lambert $W$ i la definició exacta per $\ln\Gamma(n_*+1)=A$. A continuació, s'analitzen recomptes postulats de superfície i volum, els equilibris de l'equació dinàmica reduïda, la integració temporal i una família de prova parametritzada per $\lambda$. A les fonts editables es troben les proves i els càlculs complets.

| Material | Font editable | PDF |
|---|---|---|
| Correspondència combinatòria, text, 2026-12-14 | — | [PDF](docs/current/correspondencia-combinatoria-2026-12-14-texto.ca.pdf) |
| Correspondència combinatòria, només càlcul, 2026-12-14 | — | [PDF](docs/current/correspondencia-combinatoria-2026-12-14-calculo.ca.pdf) |
| Càlculs en equacions, revisió 4 | [Markdown](docs/current/calculations-v4.ca.md) | [PDF](docs/current/calculations-v4.ca.pdf) |
| Anàlisi en tres parts, revisió 4 | [Markdown](docs/current/analysis-v4.ca.md) | [PDF](docs/current/analysis-v4.ca.pdf) |
| Nota sobre dinàmica, frontera i equilibris | [Markdown](notes/dynamics-boundary-equilibria.ca.md) | — |
| Comprovacions numèriques seleccionades | [Script Python](src/equilibrium_checks.py) | — |

## Arxiu històric

L'[índex de l'arxiu històric](docs/history/README.md) reuneix les 22 versions enviades i la [reconstrucció separada de la primera formulació](docs/history/primeira-formulacao-reconstrucao-historica.pdf), la data original de la qual no s'ha establert — 23 arxius en total: 1 reconstrucció + 11 sense número de revisió declarat + 2 v2 + 1 v3 + 6 v4 + 2 v5. Aquest és l'ordre: primer, la reconstrucció; després, els documents sense número declarat, ordenats només pel segell de generació dels PDF d'origen, com a conveniència d'arxiu, no com a data confirmada de revisió; finalment, les revisions numerades v2, v3, v4 i v5. «PDF d'origen #» assenyala la posició a la llista de 22 arxius rebuts, no un número de versió. Les edicions històriques preserven el contingut matemàtic de les fonts, però no substitueixen els documents actuals. La revisió 4, de 3 de desembre de 2026, és històrica; la versió actual és la del 14 de desembre de 2026. El text tècnic és en portuguès. Alguns valors numèrics els reprodueix l'script; no substitueix les demostracions analítiques, ni valida una interpretació física.

## Versió actual

La versió actual és la del **14 de desembre de 2026**, amb text i només càlcul, en els cinc idiomes. És la referència principal. La revisió 4, de 3 de desembre de 2026, i els PDF v5, de 25 de novembre de 2026, queden com a història; no feu servir cap dels dos com a referència principal.

## Estructura del repositori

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
│       └── [22 PDFs reformulats]
├── notes/
│   └── dynamics-boundary-equilibria.md
└── src/
    └── equilibrium_checks.py
```

- `docs/current/` — la versió actual, del 14 de desembre de 2026, en PDF amb text i només càlcul, en els cinc idiomes; també els documents històrics de la revisió 4, en Markdown editable i en PDF. Comenceu per la versió 2026-12-14.
- `docs/history/` — arxiu històric, 23 arxius en total. L'índex és a `docs/history/README.md`. Aquest arxiu no substitueix la sèrie actual; per a la interpretació vigent, consulteu els límits d'interpretació en aquest README.
- `notes/dynamics-boundary-equilibria.md` — nota sobre dinàmica, frontera i equilibris: hi ha dos equilibris exactes, contra un únic equilibri aproximat; el recompte global està demostrat.
- `src/equilibrium_checks.py` — comprovacions numèriques seleccionades. L'script reprodueix arrels, inclinacions i un coeficient de frontera.
- `requirements.txt` — dependència de l'script: `mpmath`.

## Com reproduir les comprovacions numèriques

```bash
pip install -r requirements.txt
python src/equilibrium_checks.py
```

L'script treballa amb 70 dígits interns i reprodueix valors numèrics seleccionats. No és una simulació física; no substitueix les demostracions analítiques, ni valida una interpretació física.

## Límits d'interpretació

- **Recompte d'estats:** Per calibrar l'entropia, es va adoptar la hipòtesi $\Omega=\Gamma(n+1)$. Si $n$ no és enter, $\Gamma$ és una continuació matemàtica del factorial, no un recompte automàticament derivat de microestats.
- **Velocitat de l'horitzó:** $|dR_H/dt|$ és la taxa de canvi d'un radi geomètric d'horitzó. Encara que superi $c$, no s'ha d'interpretar automàticament com a velocitat local de matèria o d'un observador.
- **Escales de temps:** **Instantània** és l'escala d'aproximadament $275{,}3\,t_P$, calculada a partir de la taxa inicial en l'exemple $A_0=10^{122}$. D'ella difereix la integració estimada en aproximadament $1{,}86\times10^4\,t_P$ per a l'interval escollit entre $x_0$ i $x_f=10$. Aquest interval no és el temps total fins a l'equilibri estable, que divergeix en el model; si s'interpreta com a història còsmica física, l'escala integrada continua essent incompatible amb l'evolució cosmològica observada.
- **Energia i termodinàmica d'horitzó:** En contextos FRW apropiats, per exemple a l'esfera de l'horitzó aparent, $E_H=c^4R_H/(2G)$ pot coincidir amb l'energia de Misner–Sharp; això, però, no converteix l'expressió en una energia universal per a qualsevol horitzó. Diferents són la temperatura i la relació de primera llei usades per a Schwarzschild i per a de Sitter. Qualsevol pressió o terme de treball s'ha de tractar com a formal fins que horitzó, energia, entropia, temperatura, volum i termes de treball es defineixin de manera mútuament consistent. Vegeu [Cai i Kim](https://arxiv.org/abs/hep-th/0501055) per a la formulació termodinàmica a l'horitzó aparent FRW.
- **Segona llei generalitzada:** La caiguda de $S_{fat}$ en una trajectòria de la llei postulada és una tensió del model. No demostra, per si sola, violació de la segona llei generalitzada, ja que no s'ha establert el balanç total d'entropia, incloent-hi matèria i horitzó.
- **Paràmetre $\lambda$:** El llindar i la coalescència d'equilibris són resultats matemàtics de la família d'equacions assumida. $\lambda$ no és una incertesa física mesurada, i la prova no demostra una transició cosmològica real.

Els resultats estan condicionats a les definicions i lleis postulades. No s'afirma que la hipòtesi hagi estat comprovada, que els equilibris siguin romanents físics o que el model descrigui l'evolució de l'Univers real.

## Referències de suport

Als documents es discuteixen les fonts matemàtiques i les convencions d'horitzó, amb referències a la [NIST Digital Library of Mathematical Functions](https://dlmf.nist.gov/5.11), a les notes de [Jacobson sobre termodinàmica de forats negres](https://www.physics.umd.edu/grt/taj/776b/lectures.pdf), a l'estudi de [Myung sobre termodinàmica de Schwarzschild–de Sitter](https://arxiv.org/abs/0712.3315) i a l'article de [Cai i Kim sobre l'horitzó aparent FRW](https://arxiv.org/abs/hep-th/0501055). Aquestes fonts donen suport a les identitats i convencions; no validen, però, la llei dinàmica proposada en aquest projecte.
