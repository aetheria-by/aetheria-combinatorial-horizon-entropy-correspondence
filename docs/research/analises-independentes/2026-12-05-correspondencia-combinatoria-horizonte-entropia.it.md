# Corrispondenza Combinatoria tra Orizzonte ed Entropia: ciò che la corrispondenza dimostra — e ciò che ancora non dimostra

**Nota:** il portoghese è l'originale autorevole.

**Lingue:**

| 🇧🇷<br>**[Português](2026-12-05-correspondencia-combinatoria-horizonte-entropia.md)** | 🇮🇹<br>**[Italiano](2026-12-05-correspondencia-combinatoria-horizonte-entropia.it.md)** | 🇷🇺<br>**[Русский](2026-12-05-correspondencia-combinatoria-horizonte-entropia.ru.md)** | <a href="2026-12-05-correspondencia-combinatoria-horizonte-entropia.sco.md"><img alt="🏴󠁧󠁢󠁳󠁣󠁴󠁿 Scots" src="https://img.shields.io/badge/Scots-0065BF?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCA2MCAzNiI%2BPHJlY3Qgd2lkdGg9IjYwIiBoZWlnaHQ9IjM2IiBmaWxsPSIjMDA2NUJGIi8%2BPHBhdGggZD0iTTAgMCBMNjAgMzYgTTYwIDAgTDAgMzYiIHN0cm9rZT0iI2ZmZiIgc3Ryb2tlLXdpZHRoPSI3Ii8%2BPC9zdmc%2B"></a> | 🇬🇧<br>**[English](2026-12-05-correspondencia-combinatoria-horizonte-entropia.en.md)** | 🇪🇸<br>**[Català](2026-12-05-correspondencia-combinatoria-horizonte-entropia.ca.md)** |
|:---:|:---:|:---:|:---:|:---:|:---:|
## Analisi scientifica indipendente

**Preparata il 5 dicembre 2026**
**Ambito:** la corrispondenza matematica tra l'entropia di area di Bekenstein–Hawking e il conteggio fattoriale Ω = Γ(n + 1), e la legge dinamica postulata che ne deriva. Questa analisi non valuta nessun'altra ipotesi cosmologica e non intende determinare l'origine dell'Universo, la natura della materia oscura o l'esistenza di orizzonti con questa dinamica.

---

## Sintesi

Vi è una differenza decisiva tra dire che **una funzione fattoriale può essere calibrata per riprodurre un'entropia di area** e dire che **l'orizzonte è contato da un fattoriale ed evolve secondo la legge postulata**. La prima proposizione è un risultato matematico verificabile: con l'inversione adeguata, ln Γ(n + 1) riproduce A = S_BH/k_B con estrema precisione. La seconda resta un'ipotesi. Non è stato dimostrato che n conti microstati fisici, che la legge dx/dτ = 1 − Q descriva un orizzonte reale, né che gli equilibri della legge corrispondano a oggetti o epoche dell'Universo.

I calcoli disponibili mostrano che le inversioni di Stirling, l'integrale dinamico e la prova di robustezza λ sono internamente coerenti e numericamente corretti nei valori verificati. La ri-audit indipendente del 5 dicembre 2026, con aritmetica da 50 a 80 cifre, ha confermato i numeri centrali della revisione v4. Questa coerenza interna, però, non si converte automaticamente in contenuto fisico: recuperare A con estrema precisione è conseguenza della costruzione, poiché n è definito dall'inversione di A. Qualsiasi funzione monotona di crescita comparabile, calibrata allo stesso modo, recupererebbe A con precisione simile.

Anche l'esistenza di equilibri stabili non equivarrebbe a una previsione cosmologica. Sarebbero necessarie una definizione operativa di n e dei gradi di libertà contati, il trattamento dell'interezza di n, l'identificazione corretta dell'orizzonte in ciascuna equazione, un'origine indipendente del conteggio di volume, una legge dinamica derivata e non soltanto postulata, e il confronto con le osservazioni. E, anche se un equilibrio matematico fosse esatto, ciò non stabilirebbe di per sé che l'Universo lo attraversi, lo raggiunga o lo eviti: gli equilibri di una famiglia di equazioni scelta e gli equilibri di un sistema fisico sono domande distinte.

## 1. La prima frontiera: calibrare un'entropia non è contare un orizzonte

L'ipotesi statistica è Ω = Γ(n + 1) e S_fat/k_B = ln Γ(n + 1). Con A ≡ A_H/(4ℓ_P²) = πR_H²/ℓ_P² = S_BH/k_B, tre inversioni risolvono problemi diversi e non si mescolano:

| Ramo | Definizione | Che cosa risolve |
|---|---|---|
| n₀ | n ln n = A | Prima approssimazione, omette −n nello sviluppo di Stirling |
| n₁ | n (ln n − 1) = A | Seconda approssimazione, conserva −n |
| n* | ln Γ(n* + 1) = A | Uguaglianza esatta, per costruzione |

Per n non intero, la funzione gamma è la continuazione matematica del fattoriale; da ciò non risulta automaticamente un numero intero di stati. Questa riserva è presente negli stessi testi v4 ed è decisiva per tutto ciò che segue: Ω = Γ(n + 1) è un conteggio di microstati soltanto quando n è intero.

La verifica numerica della calibrazione, per l'esempio ipotetico A = 10¹²², con arrotondamento, è stata ri-auditata indipendentemente e confermata:

| Quantità | Valore della v4 | Ricalcolato nella ri-audit |
|---|---|---|
| Deficit relativo di n₀ | ~0,363243362% | 0,3632433621770637% |
| n₁ | 3,64562810885 × 10¹¹⁹ | 3,6456281088451679 × 10¹¹⁹ |
| Residuo ln Γ(n₁+1) − A | 138,569515902 | 138,56951590199336 |
| n* − n₁ | ≈ −0,50334 | n₁ − n* = 0,5033379392617536 |

Il residuo di n₁, 138,57 in A = 10¹²², è un relativo di 1,39 × 10⁻¹²⁰. La differenza relativa tra n* e n₁ è circa 1,38 × 10⁻¹²⁰. La precisione numerica della parametrizzazione, tuttavia, non fornisce una derivazione indipendente di n, di Ω né dei microstati. Il ramo n₁ dà un coefficiente logaritmico +½ ln A; il ramo n* dà zero per costruzione. Finché il modello transita tra rami, non si impegna con nessun coefficiente — e non guadagna né perde punti nella prova contro le previsioni della gravità quantistica, molte delle quali danno −3/2.

È importante anche non convertire un adattamento di calibrazione in una derivazione. L'entropia di Bekenstein–Hawking è l'ingresso del calcolo, non la sua uscita: n è scelto affinché ln Γ(n + 1) sia uguale ad A. Ciò che i calcoli dimostrano è che l'inversione è ben comportata e che le approssimazioni di Stirling hanno residui controllati; ciò che non dimostrano è che la natura conti gli stati in questo modo.

## 2. La legge dinamica: postulata, non derivata

I conteggi postulati nei documenti di base sono N_surface = 4πR_H²/ℓ_P² = 4πx² e N_volume = 3V_H/(ℓ_P³ ln n) = 4πx³/ln n, con x = R_H/ℓ_P. Nessuno di questi conteggi è derivato da gradi di libertà fisici, e N_volume non deve essere sostituita da n₁. La legge dinamica è postulata come dV/dt = cℓ_P²(N_surface − N_volume), da cui dx/dτ = F(x) = 1 − x/ln n, con τ = t/t_P.

L'integrazione di questa legge è stata verificata. Per la contrazione da x₀ = √(10¹²²/π) = 5,64189583548 × 10⁶⁰ fino a x_f, nel ramo n₁:

| x_f | Δτ (v4) | Ricalcolato |
|---|---|---|
| 10 | 19085,4496 t_P | 19085,449649272169 t_P |
| 10³ | 19041,7050 t_P | 19041,704965706278 t_P |
| 10¹⁰ | tra 18592,6055238035 e 18592,6056045850 t_P | 18592,605524010089 t_P |

Il termine dominante è (ln x₀)², non (ln x₀)²/2 — il /2 è stato un errore precedente, già corretto. Il tempo di arrivo all'equilibrio stabile diverge logaritmicamente; questi sono tempi di intervalli esplicitamente scelti, non il tempo totale fino all'equilibrio. La scala istantanea iniziale, τ_inst ≈ 275,3011547376 t_P, non è il tempo di contrazione totale né quello di equilibrio.

Il merito del lavoro è matematico: la quadratura è esatta dove si applica, la scomposizione asintotica a grandi raggi è controllata, e la frontiera x → 0 è trattata con sviluppi espliciti. Il suo limite è ugualmente concreto: una legge postulata non riproduce una dinamica cosmologica. La legge non è stata derivata da una teoria della gravità, da una termodinamica di orizzonti o da un modello di microstati; è stata imposta sui conteggi. Né prova se gli orizzonti reali le obbediscano. Il confronto con i tempi cosmologici dipende da ipotesi esterne al calcolo.

## 3. Equilibri: due rami, due insiemi di equilibri

Nel ramo approssimato n₁ esiste un unico equilibrio positivo, stabile. Nel ramo esatto n* esistono due equilibri positivi nel caso originale λ = 1: uno instabile e uno stabile. Valori verificati indipendentemente:

| Ramo | x_eq | A = πx_eq² | n | F′(x_eq) | Classificazione |
|---|---|---|---|---|---|
| n₁ | 2,583362879643837 | 20,9662472251 | 13,2415932536 | −0,2034155869 | stabile |
| n* | 0,165787751073324 | 0,0863484912 | 1,1803225529 | +3,9563847270 | instabile |
| n* | 2,442757744697504 | 18,7460888219 | 11,5047241273 | −0,1896509809 | stabile |

Nel campo approssimato, ogni condizione iniziale positiva tende all'unico equilibrio. In quello esatto, al di sotto dell'equilibrio minore il campo è negativo e si giunge alla frontiera in tempo finito; tra essi, il campo è positivo; al di sopra del maggiore, negativo, e la soluzione tende all'equilibrio maggiore, raggiunto soltanto nel limite di tempo infinito. La frontiera x = 0 è una frontiera singolare, non un equilibrio: l'equazione ridotta lì non è definita, anche se si estende con continuità il tasso di volume.

Un punto verificato dalla ri-audit e dalla verifica indipendente di Catalina merita rilievo: nell'equilibrio n₁, ln Γ(n₁+1) − A ≈ 2,21691208, circa il 10,57% di A. Questo non è un errore sperimentale: è evidenza che l'approssimazione troncata non coincide con l'uguaglianza esatta a questa scala. L'equilibrio n₁ è un equilibrio della legge approssimata, non dell'uguaglianza esatta. I due insiemi di equilibri appartengono a leggi diverse e non devono essere fusi in un unico quadro fisico.

La dimostrazione globale di unicità, auditata senza che si trovasse alcun difetto — formula di G‴, differenziazione termine a termine su compatti, positività e argomento di Rolle e convessità — sostiene esattamente due radici positive distinte nel ramo esatto, per λ = 1. È un risultato matematico condizionale, sulla famiglia di equazioni scelta, non evidenza fisica. La ricerca numerica per intervalli mostra radici in quegli intervalli; non dimostra che siano le uniche — l'unicità viene dalla dimostrazione globale, non dalla scansione. La certificazione di intervalli fatta nella ri-audit è mediante valutazione ad alta precisione con maggiorazioni della variazione della derivata, non una dimostrazione formale di aritmetica di intervalli.

## 4. La prova λ: robustezza matematica, non incertezza fisica

La prova modifica soltanto il peso del conteggio di volume nella legge postulata: dx/dτ = F_λ(x) = 1 − λx/ln n*, con λ > 0. λ = 1 recupera la legge originale. λ è un parametro matematico introdotto per provare la robustezza, non una grandezza fisica misurata, una barra di errore sperimentale o un'incertezza fisica stimata. I risultati dimostrano soltanto proprietà della famiglia di equazioni scelta.

Valori della soglia, verificati indipendentemente:

| Quantità | Valore |
|---|---|
| u_c | 0,825717110820802 |
| x_c | 0,555688203734805 |
| λ_c | 1,485936007406890 |
| H′(u_c) | 1,1213802316 |
| Λ_uu(u_c) | −1,0401105336 |
| F_{λc,xx}(x_c) | −1,5455376936 |

Per 0 < λ < λ_c vi sono due equilibri, uno instabile e uno stabile; in λ = λ_c ve n'è uno, semistabile, con coalescenza del tipo sella-nodo; per λ > λ_c non ve n'è nessuno, e tutte le traiettorie positive giungono alla frontiera in tempo finito. Variando il peso di volume, la prova mostra che il conteggio e il tipo di equilibri cambiano nella famiglia scelta. Non misura, però, la sensibilità a errori fisici noti; né deriva la legge, convalida i conteggi, stabilisce una transizione cosmologica o dimostra collasso, residuo, formazione o evoluzione di un orizzonte reale. Particolarmente incerta è l'estrapolazione a raggi dell'ordine di ℓ_P.

## 5. La discretizzazione di n: il punto che più indebolisce gli equilibri

Ω = Γ(n + 1) è un conteggio di microstati soltanto quando n è intero. La funzione gamma è una continuazione matematica; n* e n₁ non interi non sono numeri di stati. L'esame fatto nella ri-audit è diretto: a A ≈ 20, nessun intero soddisfa ln Γ(n + 1) = A.

| Equilibrio | A | n continuo | Interi vicini |
|---|---|---|---|
| x_eq (n₁) | 20,9662472251 | 13,2415932536 | n = 12: 19,987; n = 13: 22,552 |
| x* stabile | 18,7460888219 | 11,5047241273 | n = 11: 17,502; n = 12: 19,987 |
| x* instabile | 0,0863484912 | 1,1803225529 | n = 0: 0; n = 1: 0; n = 2: 0,693 |

Conseguenza: gli equilibri esatti non hanno controparte intera. Sono artefatti della continuazione gamma, non punti fissi di un conteggio discreto. Una dinamica con n intero sarebbe discontinua, con salti a ogni intero; la legge continua è una lisciatura che deve essere dichiarata come tale.

In A = 10¹²² il quadro si inverte: un passo intero cambia ln Γ di ~ln n₁ ≈ 275,3, ossia un relativo di 2,75 × 10⁻¹²⁰ — trascurabile. La discretizzazione è irrilevante nella calibrazione cosmologica e decisiva negli equilibri di piccola scala. È esattamente lì che la v4 fa le sue affermazioni più forti — due equilibri, soglia λ — ed è lì che l'ipotesi di n continuo meno si sostiene come conteggio. O si dichiara n continuo per convenzione, accettando che gli equilibri sono quelli della continuazione, o si costruisce una dinamica di salti interi e si verifica che cosa ne sopravvive.

## 6. Termodinamica: quale orizzonte?

Le stesse espressioni formali dei file di base sono E_H = c⁴R_H/(2G_N), S_BH = k_BπR_H²c³/(ℏG_N), V_H = 4πR_H³/3. Per un buco nero di Schwarzschild, R_H = R_S e T_H = ℏc/(4πk_BR_H); la prima legge standard si chiude in queste variabili senza termine di pressione, e da ciò non si deduce w = 1/3. Per l'orizzonte cosmologico di de Sitter puro, con T_GH = ℏc/(2πk_BR_H), imporre formalmente dE_H = T_GHdS_BH − P_caminho dV_H dà P_caminho/ρ_H = 1/3. Questa pressione è formale e dipende dall'energia, dalla temperatura, dal volume e dalla convenzione adottati; non è una pressione locale fisica stabilita, né dimostra radiazione o un'equazione di stato. Per il contenuto di vuoto di de Sitter, p_dS = −ρ_H e w = −1. Non si mescolino le due identificazioni di orizzonte.

La coerenza orizzonte/termodinamica — Schwarzschild contro de Sitter, fattore 2 di Gibbons–Hawking, termine di lavoro — è stata registrata nel memorandum, non riesaminata nella ri-audit. Prima di qualsiasi nuovo conto, è necessario fissare quale orizzonte è in uso in ciascuna equazione e quale definizione di energia, temperatura e volume lo accompagna. Senza ciò, la legge dinamica e la termodinamica potrebbero parlare di oggetti diversi sotto lo stesso simbolo R_H.

## 7. Ciò che è escluso

L'interpretazione degli equilibri stabili come residui di massa di Planck di materia oscura, con picco di onde gravitazionali indotte a ~56 Hz, è stata respinta il 2026-12-04 e non fa parte di questo progetto. Non è rianimata qui, neppure come ipotesi secondaria: nei calcoli verificati non vi è nessuna base per associare gli equilibri a residui, a materia oscura o a un segnale gravitazionale.

## 8. Una catena di risultati non produce, di per sé, una teoria cosmologica

Conviene scomporre la domanda in piani condizionali: (i) esistere un conteggio di microstati che la funzione gamma rappresenti; (ii) questo conteggio essere l'entropia di Bekenstein–Hawking; (iii) la legge dinamica postulata descrivere un orizzonte reale; (iv) gli equilibri della legge corrispondere a stati o epoche dell'Universo; (v) esservi osservazioni che distinguano questa proposta da altre calibrazioni. L'evidenza per un piano non sostituisce l'evidenza per un altro. Il prodotto di questi passi sarebbe una teoria quantitativa soltanto se ciascun termine fosse stimato per definizioni e condizioni rappresentative, con dipendenze e incertezze trattate. Il materiale qui esaminato non fornisce base per affermare una dinamica cosmologica, un conteggio di microstati o una transizione di orizzonti.

Un parametro chiamato λ in questo modello esige cautela particolare: esso rappresenta il peso del conteggio di volume nella legge postulata, secondo la definizione operativa della prova. Non è, di per sé, un'incertezza fisica, una barra di errore, una costante della natura o una probabilità. Per convertire qualsiasi soglia di questo tipo in un'affermazione fisica sarebbero necessari fattori aggiuntivi, empiricamente o teoricamente giustificati, e una definizione chiara di ciò che λ misura nel mondo.

## Conclusione

Il quadro probatorio è asimmetrico. **Calibrazione fattoriale dell'entropia di area: dimostrata come costruzione matematica, con residui controllati.** **Inversioni, integrale dinamico, equilibri e soglia λ: verificati numericamente e, nel caso della dimostrazione globale, auditati senza che si trovasse alcun difetto — come matematica condizionale.** **Conteggio fisico di microstati, legge dinamica di un orizzonte reale, equilibri cosmologici e transizioni di orizzonti: non dimostrati.**

Questa conclusione non è una dimostrazione di impossibilità. È una delimitazione di ciò che i calcoli permettono di affermare. L'ipotesi merita indagine perché la corrispondenza è matematicamente nitida e i calcoli sono verificabili; ma «matematicamente coerente» non significa «fisicamente vero», e «adattamento prossimo» non significa «meccanismo dimostrato». Il progresso decisivo dipende da una definizione operativa di n, dal trattamento dell'interezza, da un'origine indipendente per N_volume, da una legge derivata e dal confronto con le osservazioni.

---

## Fonti primarie esaminate

Le interpretazioni qui sopra sono state verificate nelle fonti seguenti. Quando l'accesso al testo integrale era limitato, l'analisi restringe le affermazioni al materiale effettivamente esaminato, senza colmare lacune per inferenza.

1. **Corrispondenza Combinatoria tra Orizzonte ed Entropia, revisione v4.** «Analisi in tre parti, revisione 4» e «Calcolo in equazioni, revisione 4», docs/current/analysis-v4.md e calculations-v4.md nel repository del progetto, con i PDF corrispondenti. Fonti delle identità speciali: NIST DLMF, Stirling (https://dlmf.nist.gov/5.11), prodotto di Eulero (https://dlmf.nist.gov/5.8.E2) e digamma (https://dlmf.nist.gov/5.4.E14).
2. **Ri-audit indipendente v4, 5 dicembre 2026.** Verifica con mpmath a 50 e 80 cifre delle inversioni, dell'integrale dinamico, degli equilibri, della soglia λ, della dimostrazione globale di Q‴ > 0, della certificazione di intervalli e della discretizzazione di n. Rapporto locale di lavoro; i valori qui citati sono stati ricalcolati in tale audit.
3. **Jacobson, T.** «Introductory Lectures on Black Hole Thermodynamics.» (https://www.physics.umd.edu/grt/taj/776b/lectures.pdf). Convenzioni di termodinamica dei buchi neri; fonda identità e convenzioni, non convalida il modello dinamico postulato.
4. **Myung, Y. S. (2007).** «Thermodynamics of Schwarzschild-de Sitter black hole.» arXiv:0712.3315 (https://arxiv.org/abs/0712.3315). Discussione di normalizzazione ed energia negli orizzonti cosmologici.
5. **Bekenstein, J. D. (1973).** «Black holes and entropy.» *Physical Review D* 7, 2333–2346. DOI: [10.1103/PhysRevD.7.2333](https://doi.org/10.1103/PhysRevD.7.2333). Origine dell'entropia di area; citato come fonte della formula calibrata, non come convalida della corrispondenza fattoriale.
6. **Hawking, S. W. (1975).** «Particle creation by black holes.» *Communications in Mathematical Physics* 43, 199–220. DOI: [10.1007/BF02345020](https://doi.org/10.1007/BF02345020). Temperatura di Hawking; citato come fonte della termodinamica di orizzonti.

## Limiti di questa analisi

Questa è una sintesi indipendente e delimitata, non una revisione sistematica né una rianalisi completa dei documenti storici del progetto. Sono stati esaminati direttamente i testi v4 e la ri-audit del 5 dicembre 2026, nei limiti esplicitati per ciascun punto. Non sono stati ri-auditati i PDF storici v2–v5 dell'archivio, lo script src/equilibrium_checks.py, il tempo di arrivo alla frontiera T − τ₀ ≈ 0,07237702458, né le radici di esempio per λ = 0,5 e λ = 1,4. La coerenza orizzonte/termodinamica non è stata riesaminata qui. Tutte le conclusioni devono restare condizionali ai limiti matematici e modellistici descritti. Il nome informale «Universo Fattoriale» designa lo stesso progetto nelle note di lavoro; il nome del progetto è Corrispondenza Combinatoria tra Orizzonte ed Entropia.
