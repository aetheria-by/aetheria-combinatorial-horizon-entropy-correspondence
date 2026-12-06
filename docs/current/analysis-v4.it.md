> Traduzione italiana dell'originale portoghese: [analysis-v4.md](analysis-v4.md). Il testo portoghese è quello autorevole.

# Corrispondenza combinatoria tra orizzonte ed entropia: analisi in tre parti, revisione 4

**Revisione matematica completa:** inversioni dell'entropia, termodinamica condizionale, dinamica integrata e sensibilità del parametro $\lambda$.

La legge postulata produce risultati distinti a seconda dell'inversione adottata. Nell'approssimazione $n_1$ esiste un equilibrio positivo stabile; nell'inversione esatta $n_*$, invece, ne esistono due nel caso originale: uno instabile, l'altro stabile. Alcune traiettorie tendono all'equilibrio stabile, ma lo raggiungono soltanto in tempo infinito; in parte del bacino esatto si giunge alla frontiera in tempo finito, presa come limite matematico. L'integrazione esplicita e la dimostrazione globale sono presentate integralmente qui sotto.

Variando soltanto il peso del conteggio di volume, la prova trova una soglia $\lambda_c\simeq1,485936$ e coalescenza in $x_c\simeq0,555688$. Il parametro è uno strumento di prova, non un'incertezza fisica misurata. Di per sé, questi calcoli non dimostrano una dinamica cosmologica reale. Questa versione conserva le riserve e le convenzioni dei testi v3 e aggiunge, invece, i passi necessari alla verifica delle nuove conclusioni.

## Parte 1. Area, entropia e inversioni

### Definizioni e ipotesi

Si chiamino $c$ la velocità della luce, $G_N$ la costante gravitazionale, $\hbar$ la costante di Planck ridotta e $k_B$ la costante di Boltzmann. La lettera $G_N$ distingue la costante gravitazionale dalla funzione ausiliaria $G(u)$ introdotta più avanti. Con $R_H>0$:

$$
\ell_P^2=\frac{\hbar G_N}{c^3},\quad t_P=\frac{\ell_P}{c},\quad A_H=4\pi R_H^2,\quad A\equiv\frac{A_H}{4\ell_P^2}=\pi\frac{R_H^2}{\ell_P^2}=\frac{S_{BH}}{k_B}.
$$

L'ipotesi statistica è $\Omega=\Gamma(n+1)$ e $S_{fat}/k_B=\ln\Omega=\ln\Gamma(n+1)$; una regola di conteggio derivata, però, non è: si tratta di un'ipotesi. Per $n$ non intero, la funzione gamma è la continuazione matematica del fattoriale; da ciò non risulta automaticamente un numero intero di stati. Qui sotto, $n_0$, $n_1$ e $n_*$ risolvono problemi diversi. La funzione $W_0$ è il ramo reale principale di Lambert, $W_0(z)e^{W_0(z)}=z$.

Per $n\to\infty$, lo [sviluppo di Stirling](https://dlmf.nist.gov/5.11.E1) dà

$$
\ln\Gamma(n+1)=n\ln n-n+\tfrac12\ln(2\pi n)+\frac1{12n}-\frac1{360n^3}+\cdots.
$$

### Tre inversioni, tre significati

**Prima approssimazione, omissione di $-n$.** Risolvere $n\ln n=A$ mediante $y=\ln n$ dà $ye^y=A$, dunque

$$
n_0=\frac{A}{W_0(A)},\qquad \ln n_0=W_0(A),\qquad
\ln\Gamma(n_0+1)\simeq A-n_0+\tfrac12\ln(2\pi n_0).
$$

Il deficit relativo dominante è $[A-\ln\Gamma(n_0+1)]/A\simeq1/W_0(A)$. Inoltre, $dn_0/dA=1/(1+\ln n_0)$ e $d(S_{fat}/k_B)/dA=\psi(n_0+1)/(1+\ln n_0)\sim W_0(A)/(1+W_0(A))$.

**Seconda approssimazione, conservazione di $-n$.** Risolvere $n(\ln n-1)=A$, ponendo $y=\ln n-1$, dà $ye^y=A/e$. Così,

$$
n_1=\frac{A}{W_0(A/e)},\qquad \ln n_1=1+W_0(A/e),\qquad \frac{dn_1}{dA}=\frac{1}{\ln n_1}.
$$

Il limite $n_1(0)=e$ è definito per continuità; la formula con $A/W_0(A/e)$ è $0/0$ nella sostituzione diretta. Poiché $\psi=d\ln\Gamma/dn$,

$$
\frac{d(S_{fat}/k_B)}{dA}=\frac{\psi(n_1+1)}{\ln n_1}
=1+\frac{1}{2n_1\ln n_1}-\frac{1}{12n_1^2\ln n_1}+\cdots.
$$

Nello stesso ramo, $\ln\Gamma(n_1+1)-A=\tfrac12\ln(2\pi n_1)+1/(12n_1)+\cdots$, non zero. Il vecchio valore $0,99636761$ mescolava il coefficiente $W/(1+W)$ del ramo $n_0$ con $W_0(A/e)$ del ramo $n_1$ e non è il coefficiente derivato da $n_1$.

**Uguaglianza esatta.** Scegliamo $n_*(A)>1$ come l'unica soluzione di

$$
\ln\Gamma(n_*+1)=A,\qquad A>0.
$$

La soluzione è unica, poiché $\ln\Gamma(n+1)$ cresce strettamente per $n\geq1$, dato che $\psi(n+1)\geq\psi(2)=1-\gamma>0$. Per $0<n<1$, il suo logaritmo è negativo, per la stretta convessità di $\ln\Gamma$ tra $\Gamma(1)=\Gamma(2)=1$. Quando $A\downarrow0$, il ramo esatto soddisfa $n_*\to1$. La sua derivata soddisfa $dn_*/dA=1/\psi(n_*+1)$ e, per costruzione, $d(S_{fat}/k_B)/dA=1$.

In $A$ enorme, una correzione di primo ordine intorno a $n_1$ è

$$
n_*\simeq n_1-\frac{\tfrac12\ln(2\pi n_1)}{\ln n_1}.
$$

La formula corretta è una stima; soltanto la definizione mediante la gamma annulla esattamente il residuo.

### Verifica numerica della calibrazione

Per l'esempio ipotetico $A=10^{122}$, con arrotondamento:

| Quantità | Valore | Interpretazione |
|---|---:|---|
| $W_0(A)$ | $275,297528909158$ | ramo $n_0$ |
| $n_0$ | $3,63243362177\times10^{119}$ | omette $-n$ |
| $\ln\Gamma(n_0+1)$ | $9,96367566\times10^{121}$ | deficit relativo $\simeq0,363243362\%$ |
| $W_0(A/e)$ | $274,301154737577$ | ramo $n_1$ |
| $n_1$ | $3,64562810885\times10^{119}$ | conserva $-n$ |
| $\ln\Gamma(n_1+1)-A$ | $138,569515902$ | residuo relativo $1,385695159\times10^{-120}$ |
| $n_*-n_1$ | $\simeq-0,50333794$ | correzione di primo ordine |
| primo correttivo di $d(S_{fat}/k_B)/dA$ | $4,981838\times10^{-123}$ | nel ramo $n_1$ |

La differenza relativa tra $n_*$ e $n_1$ è circa $1,38\times10^{-120}$. La precisione numerica della parametrizzazione, tuttavia, non fornisce una derivazione indipendente di $n$, di $\Omega$ né dei microstati.

## Parte 2. Termodinamica, quale orizzonte?

Le stesse espressioni formali dei file di base sono

$$
E_H=\frac{c^4R_H}{2G_N},\quad S_{BH}=\frac{k_B\pi R_H^2c^3}{\hbar G_N},\quad V_H=\frac{4\pi R_H^3}{3},\quad dE_H=\frac{c^4}{2G_N}dR_H.
$$

**Schwarzschild.** Per un buco nero neutro e non rotante, $R_H=R_S$ e $T_H=\hbar c/(4\pi k_B R_H)$. Dunque $T_HdS_{BH}=c^4dR_H/(2G_N)=dE_H$ e $E_H-T_HS_{BH}=E_H/2$, non zero. La prima legge standard si chiude in queste variabili senza il termine di pressione usato nella vecchia versione. Da ciò non si deduce $w=1/3$. Vedere [le note di Jacobson sulla termodinamica dei buchi neri](https://www.physics.umd.edu/grt/taj/776b/lectures.pdf).

**de Sitter.** Per l'orizzonte cosmologico di de Sitter puro, si adotta $T_{GH}=\hbar c/(2\pi k_B R_H)$, con la normalizzazione corrispondente. Allora $T_{GH}dS_{BH}=2dE_H$. Se, in aggiunta, si impone la convenzione formale $dE_H=T_{GH}dS_{BH}-P_{caminho}dV_H$ lungo la famiglia parametrizzata da $R_H$,

$$
P_{caminho}=\frac{c^4}{8\pi G_NR_H^2},\qquad
\rho_H=\frac{E_H}{V_H}=\frac{3c^4}{8\pi G_NR_H^2},\qquad
\frac{P_{caminho}}{\rho_H}=\frac13.
$$

Questa pressione è formale e dipende dall'energia, dalla temperatura, dal volume e dalla convenzione adottati; non è una pressione locale fisica stabilita, né dimostra radiazione o un'equazione di stato. Per il contenuto di vuoto di de Sitter, $p_{dS}=-\rho_H$ e $w=-1$, con $\rho_H$ intesa come densità di energia. Vi sono sottigliezze di normalizzazione ed energia negli orizzonti cosmologici; si veda la discussione di [Myung](https://arxiv.org/abs/0712.3315). Non si mescolino le due identificazioni di orizzonte.

## Parte 3. Conteggi ed evoluzione temporale

### Dai conteggi all'equazione ridotta

Le espressioni postulate nei documenti di base sono

$$
N_{surface}=\frac{4\pi R_H^2}{\ell_P^2}=4\pi x^2,\qquad
N_{volume}=\frac{3V_H}{\ell_P^3\ln n}=\frac{4\pi x^3}{\ln n},\qquad x=\frac{R_H}{\ell_P}.
$$

Di conseguenza, $N_{volume}/N_{surface}=x/\ln n$. Per $n=n_1$ e $A=10^{122}$,

$$
\frac{N_{volume}}{N_{surface}}=\frac{\sqrt{A/\pi}}{1+W_0(A/e)}\simeq2,0493542\times10^{58}.
$$

A grandi raggi, $N_{volume}\sim R_H^3/\ln R_H$, mentre $N_{surface}\sim R_H^2$. Nessuno di questi conteggi è derivato da gradi di libertà fisici, e $N_{volume}$ non deve essere sostituita da $n_1$.

Ora, **soltanto come ipotesi dinamica**, sia $V=V_H$ e

$$
\frac{dV}{dt}=c\ell_P^2(N_{surface}-N_{volume}),\qquad \tau=\frac{t}{t_P}.
$$

Poiché $dV_H/dt=4\pi R_H^2dR_H/dt$, per $x>0$ otteniamo

$$
\frac{dR_H}{dt}=c\left(1-\frac{x}{\ln n}\right),\qquad
\frac{dx}{d\tau}=F(x)=1-\frac{x}{\ln n}.
$$

La cancellazione di $R_H^2$ non è valida sulla frontiera $R_H=0$. Il segno negativo si verifica nell'esempio di grande raggio, non a tutti i raggi positivi. La derivata di entropia soddisfa, per ciascun ramo,

$$
\frac{dS_{fat}}{dt}=k_B\frac{d(S_{fat}/k_B)}{dA}\frac{2\pi R_H}{\ell_P^2}\frac{dR_H}{dt}.
$$

Nel ramo $n_1$, il coefficiente è $\psi(n_1+1)/\ln n_1>0$; nel ramo esatto è 1. Così il segno accompagna quello di $dR_H/dt$, ma ciò non dimostra una legge universale per l'entropia totale o per l'Universo.

### Equilibri di $n_1$ e $n_*$ nella legge originale

Si definiscano $L_1(x)=1+W_0(\pi x^2/e)$ e $L_*(x)=\ln n_*(\pi x^2)$. I campi sono $F_1=1-x/L_1$ e $F_*=1-x/L_*$. Valori ottenuti numericamente, con $F'$ derivata del campo rispetto a $x$ nella scala $\tau$:

| Ramo | $x_{eq}$ | $A=\pi x_{eq}^2$ | $n$ | $F'(x_{eq})$ | Classificazione |
|---|---:|---:|---:|---:|---|
| $n_1$ | 2,583362879643837 | 20,9662472251 | 13,2415932536 | -0,2034155869 | stabile |
| $n_*$ | 0,165787751073324 | 0,0863484912 | 1,1803225529 | +3,9563847270 | instabile |
| $n_*$ | 2,442757744697504 | 18,7460888219 | 11,5047241273 | -0,1896509809 | stabile |

Nel campo approssimato, ogni condizione iniziale positiva tende all'unico equilibrio. In quello esatto, al di sotto dell'equilibrio minore vale $F_*<0$; tra essi, $F_*>0$; al di sopra del maggiore, $F_*<0$. Esattamente sul minore, la condizione rimane nell'equazione deterministica; al di sotto di esso, in tempo finito si giunge alla frontiera; al di sopra di esso, la soluzione tende al maggiore, raggiunto soltanto nel limite di tempo infinito. Segue la dimostrazione globale, senza dipendenza da scansione.

### Tempo integrato, non soltanto un tasso locale

In qualsiasi intervallo che non attraversi uno zero del campo e in cui $F$ non cambi segno, la soluzione obbedisce alla quadratura esatta

$$
\tau-\tau_0=\int_{x_0}^{x}\frac{ds}{F(s)},\qquad t-t_0=t_P(\tau-\tau_0).
$$

Per la contrazione da $x_0$ a $x_f$, con $x_0>x_f$ e $s>L(s)$ in tutto l'intervallo, questa quadratura è

$$
\Delta\tau=\int_{x_f}^{x_0}\frac{L(s)}{s-L(s)}\,ds.
$$

Usare $L=L_1$ o $L=L_*$ dà, rispettivamente, gli integrali esatti della dinamica approssimata o di quella esatta. Per il ramo esatto $L_*$ è definita implicitamente dalla gamma; non la si sostituisce con $L_1$ senza indicare l'approssimazione. L'integrale fino a qualsiasi $x_f$ al di sopra dell'equilibrio stabile è finito; quando $x_f\downarrow x_s$, $F(x)\sim F'(x_s)(x-x_s)$ ed esso diverge logaritmicamente. Così il tempo di arrivo all'equilibrio stesso è infinito; la distanza diminuisce asintoticamente come $Ce^{F'(x_s)\tau}$.

Nella regione inferiore del ramo esatto, per $0<x_0<x_u$,

$$
T-\tau_0=\int_0^{x_0}\frac{L_*(s)}{s-L_*(s)}\,ds<\infty.
$$

Questo integrale fino a zero è improprio, ma convergente in base allo sviluppo di frontiera qui sotto. Per la condizione iniziale di questo esempio, $x_{\rm inicial}=0,1$, il calcolo numerico indipendente dà $T-\tau_0\simeq0,07237702457675$ in unità di $t_P$. Questo esempio è un'estrapolazione matematica del postulato, non un tempo fisico convalidato.

La scala **istantanea** iniziale, diversa dal tempo integrato, è

$$
\tau_{inst}=\frac{x_0}{|F(x_0)|}=\frac{x_0L(x_0)}{x_0-L(x_0)}\simeq L(x_0),
$$

quando $x_0\gg L(x_0)$. Per $A_0=10^{122}$ e $n_1$, $x_0=5,64189583548\times10^{60}$ e $\tau_{inst}\simeq275,3011547376$, cioè $t_{inst}\simeq275,3011547376\,t_P$. Non è il tempo di contrazione totale né quello di equilibrio.

### Integrazione asintotica controllata a grandi raggi

Nel ramo $n_1$, si ponga $u=W_0(\pi x^2/e)>0$, di modo che $L_1=1+u$ e

$$
d\ln x=\frac12\left(1+\frac1u\right)du,\qquad
J(u)=\frac{u^2}{4}+u+\frac12\ln u,\qquad dJ=\frac{L_1}{x}dx.
$$

L'integrale esatto può essere scomposto, senza scambiare uguaglianza con approssimazione, in

$$
\Delta\tau=J(u_0)-J(u_f)+\int_{x_f}^{x_0}\frac{L_1(s)^2}{s-L_1(s)}\,ds.
$$

Se $L_1(s)/s\le\varepsilon<1$ in tutto l'intervallo, l'ultima parte è positiva e limitata superiormente da $\frac{\varepsilon}{1-\varepsilon}[J(u_0)-J(u_f)]$. Poiché $d(L_1/x)/dx<0$ per $x>0$, si può prendere $\varepsilon=L_1(x_f)/x_f$.

Esempio concreto: $A_0=10^{122}$, $x_f=10^{10}$. Allora $u_0=274,301154737577$, $u_f=42,448148451095$, $J(u_0)=19087,3891406335$, $J(u_f)=494,7836168300$ e

$$
18592,6055238035\le\Delta\tau\le18592,6056045850.
$$

Qui $\varepsilon\simeq4,344814845\times10^{-9}$ e la correzione è minore di $0,000080782$. È il tempo di un intervallo esplicitamente scelto, non il tempo totale fino all'equilibrio, che diverge. L'approssimazione a grandi raggi descrive anche il termine dominante per $n_*$, poiché $L_*-L_1\to0$ quando $A\to\infty$; per il calcolo esatto o per piccoli raggi si deve usare la quadratura di $L_*$.

## Frontiera $x\to0^+$

Si chiamino $b=1-\gamma=0,422784335098467\ldots$ e $a=\zeta(2)-1$. Usando $\psi(2)=b$ e $\psi'(2)=a$, a partire dai [valori della digamma](https://dlmf.nist.gov/5.4.E14) e dalle sue relazioni di ricorrenza, $\ln\Gamma(2+\delta)=b\delta+\frac a2\delta^2+O(\delta^3)$. Invertendo,

$$
n_*=1+\frac{A}{b}-\frac{a}{2b^3}A^2+O(A^3),\qquad
\ln n_*=\frac{A}{b}-\frac{\zeta(2)-\gamma}{2b^3}A^2+O(A^3).
$$

Con $A=\pi x^2$, per la legge originale $\lambda=1$,

$$
F_*(x)=1-\frac{b}{\pi x}-\frac{\zeta(2)-\gamma}{2b}x+O(x^3)\longrightarrow-\infty.
$$

Per una soluzione nel bacino inferiore che giunge alla frontiera all'istante $T$,

$$
T-\tau\sim\frac{\pi x^2}{2b},\qquad x(\tau)\sim\sqrt{\frac{2b}{\pi}(T-\tau)}.
$$

Questo arrivo in tempo finito si verifica soltanto come limite di soluzioni con $x>0$. Nell'espressione originale di $N_{volume}$ si verifica $0/0$ in $x=0$, ma nel limite $N_{volume}\sim4bx\to0$ e $N_{surface}=4\pi x^2\to0$. Si può **scegliere** di estendere con continuità il tasso di volume con valore zero in $V=0$ e mantenere $V=0$ dopo l'arrivo. Questa è una regola aggiuntiva per la variabile $V$, non una sostituzione valida nella formula originale, non rimuove la singolarità di $F_*$ e non fa di $x=0$ un equilibrio del campo ridotto, che lì non è definito. Né stabilisce alcuna continuazione fisica.

In contrasto, $n_1=e+A+O(A^2)$, $\ln n_1=1+A/e+O(A^2)$ e

$$
F_1(x)=1-x+\frac{\pi}{e}x^3+O(x^5)\longrightarrow1.
$$

L'estensione scelta $F_1(0)=1$ punta verso l'esterno; anch'essa non segue direttamente dalla cancellazione del fattore $x^2$ nella legge di volume. La differenza sorge perché $n_1$ risolve $n\ln n-n=A$ fuori dalla sua regione asintotica, dando $n_1\to e$ invece di $n_*\to1$. Nell'equilibrio approssimato stesso, $\ln\Gamma(n_1+1)-A\simeq2,21691208$, circa il $10,57\%$ di $A$.

## Dimostrazioni globali di equilibrio e prova di robustezza matematica $\lambda$

### Unicità nel ramo approssimato

Per $F_1=0$, $x=\ln n_1$ e $n_1=e^x$. L'equazione $n_1(\ln n_1-1)=\pi x^2$ diventa

$$
(x-1)e^x=\pi x^2,\qquad x>1,\qquad h(x)=\frac{(x-1)e^x}{\pi x^2}.
$$

Per $x>1$,

$$
\frac{d}{dx}\ln h(x)=\frac{x^2-2x+2}{x(x-1)}>0.
$$

Poiché $h(1^+)=0$ e $h(\infty)=\infty$, vi è esattamente una radice. Il campo ha segni $+$ prima e $-$ dopo di essa, stabilendo la stabilità e la convergenza di tutte le condizioni iniziali positive.

### Introduzione controllata di $\lambda$

La prova modifica soltanto il peso del conteggio di volume nella legge postulata:

$$
\frac{dV}{dt}=c\ell_P^2(N_{surface}-\lambda N_{volume}),\qquad
\frac{dx}{d\tau}=F_\lambda(x)=1-\lambda\frac{x}{\ln n_*},\qquad
\ln\Gamma(n_*+1)=\pi x^2,\quad\lambda>0,\;x>0.
$$

Qui $V=V_H=4\pi\ell_P^3x^3/3\propto x^3$. $\lambda=1$ recupera la legge originale. **$\lambda$ è un parametro matematico introdotto per provare la robustezza**, non una grandezza fisica misurata, una barra di errore sperimentale o un'incertezza fisica stimata. I risultati dimostrano soltanto proprietà della famiglia di equazioni scelta.

### Costruzione della funzione degli equilibri

Si chiamino

$$
u=\ln n_*>0,\qquad G(u)=\ln\Gamma(1+e^u),\qquad
x(u)=\sqrt{\frac{G(u)}{\pi}},\qquad
\Lambda(u)=\frac{u}{x(u)}=\frac{\sqrt\pi\,u}{\sqrt{G(u)}}.
$$

$G(0)=0$ e $G'(u)=e^u\psi(1+e^u)>0$ per $u\geq0$, dunque $G(u)>0$ per $u>0$ e $x(u)$ cresce strettamente da zero a infinito. L'equivalenza tra equilibrio positivo e $\lambda=\Lambda(u)$ è valida nel dominio positivo. Sebbene l'espressione originale di $\Lambda$ sia $0/0$ in $u=0$, il suo limite è $0$; definiamo $\Lambda(0)=0$ per continuità. Questa estensione della funzione ausiliaria non trasforma $x=0$ in un equilibrio della dinamica.

### Dimostrazione di $G'''(u)>0$ nel dominio necessario

Per $z=e^u\geq1$, il [prodotto di Eulero per la gamma](https://dlmf.nist.gov/5.8.E2), differenziato, fornisce

$$
G'''(u)=z\left[-\gamma+\sum_{k=1}^{\infty}\left(\frac1k-\frac{k(k-z)}{(k+z)^3}\right)\right].
$$

Le parti tra parentesi devono restare combinate: le due serie separate divergono. Su compatti di $u\geq0$, i termini combinati e le loro derivate necessarie sono uniformemente $O(k^{-2})$, giustificando la differenziazione termine a termine. Ciascuna parte combinata è positiva: se $k<z$, la seconda frazione è negativa; se $k\geq z$, $(k+z)^3>k^2(k-z)$. La parte $k=1$ è almeno 1 per $z\geq1$. Dunque

$$
G'''(u)\geq(1-\gamma)e^u=b e^u>0,\qquad u\geq0.
$$

La maggiorazione è dimostrata soltanto nel dominio necessario, non per ogni $u$ reale.

### Convessità stretta, limiti e massimo unico

Si definisca $H(u)=uG'(u)-2G(u)$. Per differenziazione,

$$
H(0)=0,\qquad H'(0)=-b<0,\qquad H''(u)=uG'''(u)>0\;(u>0),\qquad H''(0)=0,\qquad
\Lambda'(u)=-\frac{\sqrt\pi H(u)}{2G(u)^{3/2}}.
$$
Dunque $H$ è strettamente convessa in $u>0$ e inizialmente negativa, poiché $H'(0)=-b<0$. Una funzione strettamente convessa non può avere tre zeri distinti: nello zero intermedio, la disuguaglianza stretta rispetto alla corda tra gli zeri estremi sarebbe incompatibile con il valore zero. Poiché $H(0)=0$, vi è al massimo uno zero positivo. Per lo sviluppo di Stirling, $G(u)=e^u(u-1)+O(u)$, $G'(u)\sim ue^u$ e $H(u)\sim u^2e^u\to+\infty$. Così $H$ è negativa subito a destra dell'origine e positiva per $u$ sufficientemente grande; per continuità, vi è almeno uno zero positivo. Si conclude che ne esiste esattamente uno, $u_c$. Poiché $\Lambda'(u)=-\sqrt{\pi}H/(2G^{3/2})$, $\Lambda$ cresce strettamente fino a $u_c$ e decresce strettamente dopo.

Le due estremità non sono omesse:

$$
G(u)=bu+O(u^2),\quad \Lambda(u)\sim\sqrt{\frac{\pi}{b}}\sqrt u\to0\quad(u\downarrow0),
$$

$$
G(u)\sim e^u(u-1),\quad \Lambda(u)\sim\sqrt{\pi u}\,e^{-u/2}\to0\quad(u\to\infty).
$$

Il massimo è, dunque, globale e unico. La condizione critica $H(u_c)=0$ e le definizioni danno

$$
\begin{aligned}
u_c&=0,8257171108208020, & x_c&=0,5556882037348046,\\
n_c&=e^{u_c}=2,283517713584405, & \lambda_c&=1,4859360074068902.
\end{aligned}
$$

Per evitare ambiguità tra variabili, si definisca la composizione $\mathcal{L}(x)=\Lambda(u(x))$. Nel punto critico, $dx/du=x_c/u_c=1/\lambda_c$, e la regola della catena fornisce

$$
\Lambda_{uu}(u_c)\simeq-1,0401105336\ne0,\qquad
\mathcal{L}_{xx}(x_c)=\lambda_c^2\Lambda_{uu}(u_c)\simeq-2,2965701097,
$$

$$
F_{\lambda_c,xx}(x_c)=\frac{\mathcal{L}_{xx}(x_c)}{\lambda_c}=\lambda_c\Lambda_{uu}(u_c)\simeq-1,5455376936.
$$

Già la derivata di $F_{\lambda_c}(x(u))$ due volte in $u$ è $\Lambda_{uu}(u_c)/\lambda_c\simeq-0,6999699371$, un valore diverso. Anche $H'(u_c)\simeq1,1213802316>0$. Il massimo è quadratico e non degenere.

### Conteggio, stabilità e bacini

Poiché $F_\lambda=1-\lambda/\Lambda(u)$ e $x(u)$ cresce, otteniamo:

| Parametro | Equilibri positivi | Segno ed evoluzione |
|---|---:|---|
| $0<\lambda<\lambda_c$ | due, $x_-<x_+$ | $F<0$ al di sotto di $x_-$, $F>0$ tra essi, $F<0$ al di sopra di $x_+$; $x_-$ instabile, $x_+$ stabile |
| $\lambda=\lambda_c$ | uno, $x_c$ | $F<0$ da entrambi i lati; semistabile, attrae da destra e respinge da sinistra |
| $\lambda>\lambda_c$ | nessuno | $F<0$ in ogni $x>0$; tutte le traiettorie positive giungono alla frontiera in tempo finito |

Nei punti semplici, $F_\lambda'(x_i)=\mathcal{L}'(x_i)/\lambda$: positivo nella radice minore, negativo nella maggiore. Nella condizione esattamente uguale a una radice positiva, la soluzione vi rimane. L'arrivo alla frontiera in tempo finito si verifica: per $0<\lambda<\lambda_c$, se $0<x_{\rm inicial}<x_-$; per $\lambda=\lambda_c$, se $0<x_{\rm inicial}<x_c$; e per $\lambda>\lambda_c$, per qualsiasi $x_{\rm inicial}>0$ finito. Nei due casi al di sotto della soglia, tra la radice instabile e quella stabile la soluzione cresce fino a $x_+$, e al di sopra della radice stabile decresce verso $x_+$; alla soglia, la soluzione in $x_c$ resta ferma e quelle iniziate sopra tendono a $x_c$ in tempo infinito. Il caso di riferimento $\lambda=1<\lambda_c$ ha esattamente le due radici della tabella precedente.

Per verificare le pendenze, in un equilibrio con $u=\ln n_*$

$$
F_\lambda'(x)= -\frac1x+\frac{2}{\pi x}{u e^u\psi(1+e^u)}.
$$

In $\lambda=1$, $u=x$, e ciò si riduce a $2\pi/[e^x\psi(1+e^x)]-1/x$. Per $\lambda=0,5$, le radici sono $x_-\simeq0,0703415202$ e $x_+\simeq8,4584518276$; per $\lambda=1,4$, $x_-\simeq0,3434213206$ e $x_+\simeq0,9390632675$. Questi esempi confermano la classificazione, ma non sostituiscono la dimostrazione globale.

Vicino alla soglia inferiore in $\lambda$, $x_-\sim b\lambda/\pi$ quando $\lambda\to0^+$ e $x_+\to\infty$. Esattamente in $\lambda=0$, fuori dal dominio di questa prova, $F_0\equiv1$ per $x>0$ e non vi è equilibrio. Vicino alla soglia superiore da sinistra,

$$
x_\pm=x_c\pm\sqrt{\frac{2(\lambda_c-\lambda)}{|\mathcal{L}_{xx}(x_c)|}}+o\!\left(\sqrt{\lambda_c-\lambda}\right),
$$

con coefficiente $\sqrt{2/|\mathcal{L}_{xx}(x_c)|}\simeq0,9332008889$. La coalescenza è, dunque, del tipo sella-nodo nella famiglia matematica.

### Frontiera e tempo con $\lambda=0$

Poiché $V=V_H=4\pi\ell_P^3x^3/3$, la frontiera $V=0$ corrisponde a $x=0$. L'espansione corretta per la famiglia è

$$
F_\lambda(x)=1-\frac{\lambda b}{\pi x}-\lambda\frac{\zeta(2)-\gamma}{2b}x+O(x^3),\qquad x\downarrow0.
$$

In particolare,

$$
F_\lambda(x)=-\frac{\lambda(1-\gamma)}{\pi x}+1+o(1/x)\longrightarrow-\infty.
$$

Così, $x=0$ è una frontiera singolare, non un equilibrio: l'equazione ridotta $dx/d\tau=1-\lambda x/\ln n_*$ è indefinita lì, anche se si estende con continuità il tasso di volume.

Dunque, per le traiettorie che raggiungono la frontiera,

$$
T-\tau\sim\frac{\pi x^2}{2\lambda b},\qquad
x(\tau)\sim\sqrt{\frac{2\lambda b}{\pi}(T-\tau)}.
$$

La quadratura nel tratto di contrazione è $\Delta\tau=\int_{x_f}^{x_{\rm inicial}} L_*(s)/[\lambda s-L_*(s)]\,ds$, quando $\lambda s>L_*(s)$ nell'intervallo. La sua versione impropria in $x_f=0$ è finita nei casi indicati. Per $\lambda=1$ e $x_{\rm inicial}=0,1$, essa dà $T/t_P\simeq0,07237702458$.

<div style="break-before: page;"></div>

### Ciò che la prova non dimostra

Variando il peso di volume, la prova mostra che il conteggio e il tipo di equilibri **cambiano nella famiglia scelta**. Non misura, però, la sensibilità a errori fisici noti; né deriva la legge, convalida i conteggi, stabilisce una transizione cosmologica o dimostra collasso, residuo, formazione o evoluzione di un orizzonte reale. Particolarmente incerta è l'estrapolazione a raggi dell'ordine di $\ell_P$. Per una proposta fisica sono necessarie definizioni operative di $n$ e dei gradi di libertà, trattamento dell'interezza, identificazione corretta dell'orizzonte, origine indipendente di $N_{volume}$, legge dinamica e termine di lavoro, oltre al confronto con le osservazioni e alla definizione del dominio di validità.

## Verifiche e fonti

I documenti di base sono *Analisi in tre parti, riveduta v3* e *Calcolo in equazioni, riveduto v3*. La nota analitica di dinamica v4 è stata incorporata e ampliata con la prova $\lambda$ e l'integrazione temporale qui sopra. Muse ha verificato i valori critici e la quadratura numerica e ha criticato la redazione proposta: ha indicato la distinzione tra derivate in $u$ e in $x$, la convessità stretta, i limiti alle due estremità e la distinzione tra estensione ed equilibrio sulla frontiera. La presente versione incorpora queste correzioni e rende esplicita la regola della catena. I valori sono arrotondati; le uguaglianze esatte e le approssimazioni sono identificate.

Fonti delle identità speciali: [NIST DLMF, Stirling](https://dlmf.nist.gov/5.11), [prodotto di Eulero](https://dlmf.nist.gov/5.8.E2) e [digamma](https://dlmf.nist.gov/5.4.E14). Per le convenzioni di orizzonte, [Jacobson, Introductory Lectures on Black Hole Thermodynamics](https://www.physics.umd.edu/grt/taj/776b/lectures.pdf) e [Myung, Thermodynamics of Schwarzschild-de Sitter black hole](https://arxiv.org/abs/0712.3315). Queste fonti fondano identità e convenzioni, non convalidano il modello dinamico postulato.
