**Lingue:**

| 🇧🇷<br>**[Português](README.md)** | 🇮🇹<br>**[Italiano](README.it.md)** | 🇷🇺<br>**[Русский](README.ru.md)** | <a href="README.sco.md"><img alt="🏴󠁧󠁢󠁳󠁣󠁴󠁿 Scots" src="https://img.shields.io/badge/Scots-0065BF?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCA2MCAzNiI%2BPHJlY3Qgd2lkdGg9IjYwIiBoZWlnaHQ9IjM2IiBmaWxsPSIjMDA2NUJGIi8%2BPHBhdGggZD0iTTAgMCBMNjAgMzYgTTYwIDAgTDAgMzYiIHN0cm9rZT0iI2ZmZiIgc3Ryb2tlLXdpZHRoPSI3Ii8%2BPC9zdmc%2B"></a> | 🇬🇧<br>**[English](README.en.md)** | 🇪🇸<br>**[Català](README.ca.md)** |
|:---:|:---:|:---:|:---:|:---:|:---:|

> Traduzione italiana di [README.md](README.md). L'originale portoghese è quello autorevole.

# Corrispondenza combinatoria tra orizzonte ed entropia

**Aetheria · indagine matematica esplorativa**

Questo progetto esamina una corrispondenza matematica tra l'entropia di area di Bekenstein–Hawking e la funzione gamma; studia, inoltre, una legge ipotetica per l'evoluzione del raggio di un orizzonte. «Corrispondenza» designa qui una parametrizzazione matematica, non una teoria cosmologica confermata né una derivazione fisica dei microstati.

## Contenuto principale

Nei documenti si confrontano tre inversioni della relazione di area, tra cui la calibrazione approssimata mediante la $W$ di Lambert e la definizione esatta mediante $\ln\Gamma(n_*+1)=A$. In seguito si analizzano conteggi postulati di superficie e di volume, gli equilibri dell'equazione dinamica ridotta, l'integrazione temporale e una famiglia di prova parametrizzata da $\lambda$. Nelle fonti modificabili si trovano le dimostrazioni e i calcoli completi.

| Materiale | Fonte modificabile | PDF |
|---|---|---|
| Corrispondenza combinatoria, testo, 2026-12-14 | — | [PDF](docs/current/correspondencia-combinatoria-2026-12-14-texto.it.pdf) |
| Corrispondenza combinatoria, solo calcolo, 2026-12-14 | — | [PDF](docs/current/correspondencia-combinatoria-2026-12-14-calculo.it.pdf) |
| Calcoli in equazioni, revisione 4 | [Markdown](docs/current/calculations-v4.it.md) | [PDF](docs/current/calculations-v4.it.pdf) |
| Analisi in tre parti, revisione 4 | [Markdown](docs/current/analysis-v4.it.md) | [PDF](docs/current/analysis-v4.it.pdf) |
| Nota su dinamica, frontiera ed equilibri | [Markdown](notes/dynamics-boundary-equilibria.it.md) | — |
| Verifiche numeriche selezionate | [Script Python](src/equilibrium_checks.py) | — |

## Archivio storico

L'[indice dell'archivio storico](docs/history/README.md) riunisce le 22 versioni inviate e la [ricostruzione separata della prima formulazione](docs/history/primeira-formulacao-reconstrucao-historica.pdf), la cui data originale non è stata stabilita — 23 file in tutto: 1 ricostruzione + 11 senza numero di revisione dichiarato + 2 v2 + 1 v3 + 6 v4 + 2 v5. Questo è l'ordine: prima la ricostruzione; poi i documenti senza numero dichiarato, ordinati soltanto in base al timbro di generazione dei PDF di origine, come comodità di archiviazione, non come data confermata di revisione; infine le revisioni numerate v2, v3, v4 e v5. «PDF di origine n.» indica la posizione nell'elenco dei 22 file ricevuti, non un numero di versione. Le edizioni storiche conservano il contenuto matematico delle fonti, ma non sostituiscono i documenti attuali. La revisione 4, del 3 dicembre 2026, è storica; la versione attuale è quella del 14 dicembre 2026. Il testo tecnico è in portoghese. Alcuni valori numerici sono riprodotti dallo script; esso non sostituisce le dimostrazioni analitiche né convalida un'interpretazione fisica.

## Versione attuale

La versione attuale è quella del **14 dicembre 2026**, con testo e solo calcolo, nelle cinque lingue. È il riferimento principale. La revisione 4, del 3 dicembre 2026, e i PDF v5, del 25 novembre 2026, restano come storia; non usare nessuno dei due come riferimento principale.

## Struttura del repository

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
│       └── [22 PDF riformulati]
├── notes/
│   └── dynamics-boundary-equilibria.md
└── src/
    └── equilibrium_checks.py
```

- `docs/current/` — la versione attuale, del 14 dicembre 2026, in PDF con testo e solo calcolo, nelle cinque lingue; anche i documenti storici della revisione 4, in Markdown modificabile e in PDF. Cominciare dalla versione 2026-12-14.
- `docs/history/` — archivio storico, 23 file in tutto. L'indice è in `docs/history/README.md`. Questo file non sostituisce la serie attuale; per l'interpretazione vigente, consultare i limiti di interpretazione in questo README.
- `notes/dynamics-boundary-equilibria.md` — nota su dinamica, frontiera ed equilibri: vi sono due equilibri esatti, contro un unico equilibrio approssimato; il conteggio globale è dimostrato.
- `src/equilibrium_checks.py` — verifiche numeriche selezionate. Lo script riproduce radici, pendenze e un coefficiente di frontiera.
- `requirements.txt` — dipendenza dello script: `mpmath`.

## Come riprodurre le verifiche numeriche

```bash
pip install -r requirements.txt
python src/equilibrium_checks.py
```

Lo script lavora con 70 cifre interne e riproduce valori numerici selezionati. Non è una simulazione fisica; non sostituisce le dimostrazioni analitiche né convalida un'interpretazione fisica.

## Limiti di interpretazione

- **Conteggio degli stati:** Per calibrare l'entropia si è adottata l'ipotesi $\Omega=\Gamma(n+1)$. Se $n$ non è intero, $\Gamma$ è una continuazione matematica del fattoriale, non un conteggio derivato automaticamente dai microstati.
- **Velocità dell'orizzonte:** $|dR_H/dt|$ è il tasso di variazione di un raggio geometrico di orizzonte. Anche se supera $c$, non deve essere interpretata automaticamente come velocità locale di materia o di un osservatore.
- **Scale temporali:** **Istantanea** è la scala di circa $275{,}3\,t_P$, calcolata a partire dal tasso iniziale nell'esempio $A_0=10^{122}$. Da essa differisce l'integrazione stimata in circa $1{,}86\times10^4\,t_P$ per l'intervallo scelto tra $x_0$ e $x_f=10$. Questo intervallo non è il tempo totale fino all'equilibrio stabile, che diverge nel modello; se interpretata come storia cosmica fisica, la scala integrata resta incompatibile con l'evoluzione cosmologica osservata.
- **Energia e termodinamica di orizzonte:** In contesti FRW appropriati, per esempio sulla sfera dell'orizzonte apparente, $E_H=c^4R_H/(2G)$ può coincidere con l'energia di Misner–Sharp; ciò, tuttavia, non rende l'espressione un'energia universale per qualsiasi orizzonte. Diverse sono la temperatura e la relazione di prima legge usate per Schwarzschild e per de Sitter. Qualsiasi pressione o termine di lavoro deve essere trattato come formale finché orizzonte, energia, entropia, temperatura, volume e termini di lavoro non siano definiti in modo mutuamente coerente. Vedere [Cai e Kim](https://arxiv.org/abs/hep-th/0501055) per la formulazione termodinamica sull'orizzonte apparente FRW.
- **Seconda legge generalizzata:** La caduta di $S_{fat}$ lungo una traiettoria della legge postulata è una tensione del modello. Non dimostra, di per sé, una violazione della seconda legge generalizzata, poiché non è stato stabilito il bilancio totale di entropia, compresa materia e orizzonte.
- **Parametro $\lambda$:** La soglia e la coalescenza degli equilibri sono risultati matematici della famiglia di equazioni assunta. $\lambda$ non è un'incertezza fisica misurata, e la prova non dimostra una transizione cosmologica reale.

I risultati sono condizionati alle definizioni e alle leggi postulate. Non si afferma che l'ipotesi sia stata dimostrata, che gli equilibri siano residui fisici o che il modello descriva l'evoluzione dell'Universo reale.

## Riferimenti di supporto

Nei documenti si discutono le fonti matematiche e le convenzioni di orizzonte, con riferimenti alla [NIST Digital Library of Mathematical Functions](https://dlmf.nist.gov/5.11), alle note di [Jacobson sulla termodinamica dei buchi neri](https://www.physics.umd.edu/grt/taj/776b/lectures.pdf), allo studio di [Myung sulla termodinamica di Schwarzschild–de Sitter](https://arxiv.org/abs/0712.3315) e all'articolo di [Cai e Kim sull'orizzonte apparente FRW](https://arxiv.org/abs/hep-th/0501055). Queste fonti sostengono le identità e le convenzioni; non convalidano, però, la legge dinamica proposta in questo progetto.
