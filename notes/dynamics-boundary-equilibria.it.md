> Traduzione italiana dell'originale portoghese: [dynamics-boundary-equilibria.md](dynamics-boundary-equilibria.md). Il testo portoghese è quello autorevole.

# Corrispondenza combinatoria tra orizzonte ed entropia: dinamica, frontiera ed equilibri

L'inversione esatta produce, rispetto all'approssimazione di Stirling, una differenza strutturale: per la legge esaminata e raggi positivi, vi sono **due equilibri esatti**, uno instabile e l'altro stabile; la legge approssimata, invece, con $n_1$, ha **un unico equilibrio, stabile**. Il conteggio globale, dimostrato qui sotto, non si appoggia soltanto su scansioni numeriche. Tutti questi risultati sono condizionali alle espressioni scelte; non costituiscono, però, una previsione sull'Universo reale.

## Campi e risultati

Le definizioni sono quelle dei PDF di base, *Analisi in tre parti*, v3, p. 5, e *Calcolo in equazioni*, v3, p. 2. Con $x=R_H/\ell_P$, $\tau=t/t_P$, $t_P=\ell_P/c$, $A=\pi x^2$, $V=4\pi R_H^3/3$, e i conteggi in essi stampati, per **$x>0$**:

$$
\frac{dR_H}{dt}=c\left(1-\frac{x}{\ln n}\right),\qquad
\frac{dx}{d\tau}=F(x)=1-\frac{x}{\ln n}.
$$

La derivazione divide la legge di volume per $4\pi R_H^2$; pertanto, non è valida direttamente in $x=0$. La formula per $n_1$ è intesa nel ramo principale, anche per limite in $A=0$. Per l'inversione esatta, si usa il ramo fisico $n_*(A)>1$, unico per ogni $A>0$, nel quale $\ln\Gamma(n_*+1)=A$. Questo ramo è unico perché $\ln\Gamma(n+1)<0$ per $0<n<1$, mentre, in $n\geq1$, la funzione è strettamente crescente. L'estensione del fattoriale a valori non interi è matematica; essa non dimostra un conteggio fisico di stati.

I calcoli qui sotto usano 70 cifre interne e sono arrotondati. $F'$ è la derivata **del campo di velocità** rispetto a $x$, nella scala $\tau$, non la derivata dell'equazione ausiliaria usata per trovare la radice.

| Legge | Equilibrio $x$ | $A=\pi x^2$ | $n$ | $F'(x)$ | Stabilità |
|---|---:|---:|---:|---:|---|
| Approssimata $n_1$ | 2,583362879643837 | 20,9662472251 | 13,2415932536 | -0,2034155869 | Stabile |
| Esatta $n_*$ | 0,165787751073324 | 0,0863484912 | 1,1803225529 | +3,9563847270 | Instabile |
| Esatta $n_*$ | 2,442757744697504 | 18,7460888219 | 11,5047241273 | -0,1896509809 | Stabile |

Nel ramo esatto, il campo è negativo per $0<x<0,1657877511$, positivo tra i due punti e negativo sopra il maggiore. Separatrice è, dunque, il punto minore: le condizioni iniziali strettamente al di sotto di esso raggiungono la frontiera $x=0$ in tempo finito; quelle strettamente al di sopra tendono all'equilibrio stabile. Nel modello deterministico, la condizione iniziale che comincia esattamente nel punto instabile vi rimane. Per $n_1$, ogni condizione iniziale positiva tende, nell'evoluzione in avanti, all'unico equilibrio, e non a zero.

## Che cosa accade quando $x\to0^+$

Si scriva $b=1-\gamma=0,422784335098\ldots$, con $\gamma$ la costante di Eulero. L'espansione in $n_*=1+\delta$ usa $\psi(2)=b$ e $\psi'(2)=\zeta(2)-1$, ottenuti dai [valori speciali della funzione digamma](https://dlmf.nist.gov/5.4#E14). Per inversione della serie,

$$
n_*(A)=1+\frac{A}{b}-\frac{\zeta(2)-1}{2b^3}A^2+O(A^3),
$$

$$
\ln n_*(A)=\frac{A}{b}-\frac{\zeta(2)-\gamma}{2b^3}A^2+O(A^3).
$$

Pertanto, sostituendo $A=\pi x^2$,

$$
F_*(x)=1-\frac{b}{\pi x}-\frac{\zeta(2)-\gamma}{2b}x+O(x^3).
$$

Il campo tende a $-\infty$. Per una traiettoria del bacino inferiore, se $T$ denota l'istante adimensionale di arrivo alla frontiera,

$$
T-\tau\sim\frac{\pi}{2b}x^2,\qquad
x(\tau)\sim\sqrt{\frac{2b}{\pi}(T-\tau)}.
$$

Questa relazione dimostra l'arrivo in tempo finito **come limite della soluzione positiva**, non come continuazione fisica attraverso la frontiera. Nella formula originale, $n_*\to1$ e $N_{\rm volume}=4\pi x^3/\ln n_*$ è $0/0$ in $x=0$; indefinita, lì, è la legge stampata. Tuttavia, $N_{\rm volume}\sim4b\,x\to0$ e $N_{\rm surface}=4\pi x^2\to0$. Si può *definire in aggiunta* la legge per $V$ per estensione continua del suo tasso, attribuendole valore zero nell'origine; mantenere $V=0$ dopo l'arrivo è una continuazione matematica possibile. Questa estensione non deriva dalla formula originale per sostituzione diretta, né rimuove la singolarità del campo di $x$.

In contrasto, $n_1=e+A+O(A^2)$, $\ln n_1=1+A/e+O(A^2)$ e

$$
F_1(x)=1-x+\frac{\pi}{e}x^3+O(x^5)\longrightarrow1.
$$

Verso l'esterno della frontiera punta, dunque, il campo approssimato. Anche nella legge di volume, $x=0$ è punto degenere nel passaggio a $F_1$: in quel passaggio, un fattore $x^2$ è stato cancellato. Per estensione scelta, si attribuisce al campo ridotto il valore $F_1(0)=1$.

Dall'uso di Stirling fuori dal regime asintotico nasce la differenza. Soltanto $n\ln n-n=A$ risolve $n_1$: quando $A\to0^+$, questo ramo tende a $e$. L'inversione esatta della gamma tende invece a 1. Per questo, il denominatore $\ln n$ tende a 1 nel primo caso e, nel secondo, a zero proporzionalmente a $x^2$. Si prenda, per esempio, l'equilibrio approssimato: il residuo $\ln\Gamma(n_1+1)-A$ è approssimativamente 2,21691208, ossia il 10,57% di $A$; su questa scala, trascurabile non è. In aree molto grandi, l'approssimazione migliora relativamente, come già discusso nei PDF.

## Perché il conteggio globale è esatto

**Approssimazione.** L'equilibrio $F_1=0$ equivale all'equazione $(x-1)e^x=\pi x^2$, e necessariamente $x>1$. Per $h(x)=(x-1)e^x/(\pi x^2)$,

$$
\frac{d}{dx}\ln h(x)=\frac{x^2-2x+2}{x(x-1)}>0\quad(x>1).
$$

Da zero a infinito cresce $h$; esiste, pertanto, un'unica radice positiva.

**Inversione esatta.** Per $x>0$, $F_*=0$ equivale a

$$
Q(x)=\ln\Gamma(1+e^x)-\pi x^2=0.
$$

Inoltre, il segno di $F_*$ è opposto a quello di $Q$, poiché $\ln\Gamma(n+1)$ cresce per $n>1$. La radice ausiliaria $Q(0)=0$ **non** è equilibrio di $F_*$: su questa frontiera, il campo è indefinito.

A partire dal [prodotto di Eulero per la funzione gamma](https://dlmf.nist.gov/5.8#E2), per $z=e^x\geq1$,

$$
Q'''(x)=z\left[-\gamma+\sum_{k=1}^{\infty}\left(\frac1k-\frac{k(k-z)}{(k+z)^3}\right)\right].
$$

In compatti, la differenziazione termine a termine è permessa: i termini e le loro derivate fino al terzo ordine sono uniformemente $O(k^{-2})$. Ogni addendo della somma è positivo: per $k<z$ ciò è immediato; per $k\geq z$, $(k+z)^3>k^2(k-z)$. L'addendo $k=1$ è almeno 1. Così, $Q'''(x)\geq(1-\gamma)e^x>0$ in $x\geq0$.

Importa mantenere **combinati** i due addendi di ciascun termine: separatamente, entrambe le serie divergono. La stima usa $z\geq1$; per $x<0$, la stessa positività non si afferma.

Abbiamo $Q(0)=0$, $Q'(0)=1-\gamma>0$, $Q(1)<0$ e $Q(x)\to+\infty$. Per stabilire $Q(1)<0$, basta osservare che $3<1+e<4$, che $\ln\Gamma$ è convessa e che $\ln\Gamma(3)=\ln2<\ln6=\ln\Gamma(4)<\pi$. Vi è, pertanto, almeno una radice in $(0,1)$ e un'altra in $(1,\infty)$. Se vi fossero tre radici positive distinte, esse, insieme a $Q(0)=0$, darebbero quattro zeri; per il teorema di Rolle, applicato tre volte, $Q'''=0$ sarebbe richiesto in qualche punto — contraddizione. Esistono, dunque, **esattamente due radici positive**. La tabella dà la loro posizione e il segno di $F'$.

Per riprodurre le pendenze della legge esatta, si prenda una qualsiasi radice $x_i>0$:

$$
F_*'(x_i)=\frac{2}{\pi}{e^{x_i}\psi(1+e^{x_i})}-\frac1{x_i}.
$$

## Confronto con Muse

Indipendentemente, Muse ha confermato i valori delle due radici esatte, l'unicità per $n_1$, la singolarità alla frontiera e l'arrivo in tempo finito per il bacino inferiore. Nella critica alla prova che gli è stata inviata, non ha identificato errori di segno; ha indicato, invece, due condizioni essenziali: giustificare la differenziazione in compatti e non separare la serie in somme divergenti. Entrambe sono esplicitate sopra. Muse ha sottolineato inoltre che la stima per $Q'''$ vale nel dominio necessario, $x\geq0$, non per ogni $x$ reale. Prima di questa prova, il conteggio per $n_*$ era stato presentato soltanto come numerico nell'intervallo esaminato. Né l'analisi di Muse né la presente identificano i punti fissi come resti fisici.

## Testo suggerito per la revisione della sezione dinamica

> Mantenendo la legge di volume e i conteggi qui definiti, per raggi positivi l'evoluzione adimensionale è $dx/d\tau=1-x/\ln n$, con $x=R_H/\ell_P$ e $\tau=t/t_P$. Se $n=n_1=A/W_0(A/e)$, vi è un unico punto fisso positivo, stabile, in $x\simeq2,58336$. Se la stessa forma di legge è parametrizzata dall'inversione esatta $\ln\Gamma(n_*+1)=A$, nel ramo $n_*>1$, vi sono esattamente due punti fissi positivi: $x\simeq0,16579$, instabile, e $x\simeq2,44276$, stabile. Il primo separa le condizioni iniziali positive che, per estrapolazione matematica, arrivano a $x=0$ in tempo finito da quelle che tendono al punto stabile. L'espressione originale è indefinita alla frontiera e la sua continuazione richiede un'ipotesi aggiuntiva. L'approssimazione $n_1$ non è valida uniformemente vicino ad $A=0$ e, in quella regione, produce una dinamica diversa. Questi risultati dipendono dalla legge e dai conteggi postulati, la cui validità alla scala di Planck non è stata stabilita; non dimostrano collasso, resto o evoluzione di un orizzonte fisico reale.
