> Traducció al català de [l'original en portuguès](https://github.com/aetheria-by/aetheria-combinatorial-horizon-entropy-correspondence/blob/main/docs/current/analysis-v4.md), que és l'autoritzat.

# Correspondència combinatòria entre horitzó i entropia: anàlisi en tres parts, revisió 4

**Revisió matemàtica completa:** inversions de l'entropia, termodinàmica condicional, dinàmica integrada i sensibilitat del paràmetre $\lambda$.

La llei postulada produeix resultats diferents segons la inversió adoptada. En l'aproximació $n_1$ existeix un equilibri positiu estable; en canvi, en la inversió exacta $n_*$, n'existeixen dos en el cas original: un d'inestable i un altre d'estable. Certes trajectòries tendeixen a l'equilibri estable, però només l'assoleixen en temps infinit; en part de la conca exacta, s'arriba a la vora en temps finit, presa com a límit matemàtic. La integració explícita i la prova global es presenten íntegrament a continuació.

En variar només el pes del recompte de volum, la prova troba un llindar $\lambda_c\simeq1,485936$ i coalescència en $x_c\simeq0,555688$. El paràmetre és un instrument de prova, no una incertesa física mesurada. Per si sols, aquests càlculs no demostren una dinàmica cosmològica real. Aquesta versió conserva les reserves i les convencions dels textos v3 i hi afegeix, això sí, els passos necessaris per a la verificació de les noves conclusions.

## Part 1. Àrea, entropia i inversions

### Definicions i hipòtesis

Siguin $c$ la velocitat de la llum, $G_N$ la constant gravitacional, $\hbar$ la constant de Planck reduïda i $k_B$ la constant de Boltzmann. La lletra $G_N$ distingeix la constant gravitacional de la funció auxiliar $G(u)$ introduïda més endavant. Amb $R_H>0$:

$$
\ell_P^2=\frac{\hbar G_N}{c^3},\quad t_P=\frac{\ell_P}{c},\quad A_H=4\pi R_H^2,\quad A\equiv\frac{A_H}{4\ell_P^2}=\pi\frac{R_H^2}{\ell_P^2}=\frac{S_{BH}}{k_B}.
$$

La hipòtesi estadística és $\Omega=\Gamma(n+1)$ i $S_{fat}/k_B=\ln\Omega=\ln\Gamma(n+1)$; la regla de recompte derivada, però, no ho és: es tracta d'una hipòtesi. Per a $n$ no enter, la funció gamma és la continuació matemàtica del factorial; d'això no resulta automàticament un nombre enter d'estats. A continuació, $n_0$, $n_1$ i $n_*$ resolen problemes diferents. La funció $W_0$ és la branca real principal de Lambert, $W_0(z)e^{W_0(z)}=z$.

Per a $n\to\infty$, l'[expansió de Stirling](https://dlmf.nist.gov/5.11.E1) dóna

$$
\ln\Gamma(n+1)=n\ln n-n+\tfrac12\ln(2\pi n)+\frac1{12n}-\frac1{360n^3}+\cdots.
$$

### Tres inversions, tres significats

**Primera aproximació, omissió de $-n$.** Resoldre $n\ln n=A$ amb $y=\ln n$ dóna $ye^y=A$, per tant

$$
n_0=\frac{A}{W_0(A)},\qquad \ln n_0=W_0(A),\qquad
\ln\Gamma(n_0+1)\simeq A-n_0+\tfrac12\ln(2\pi n_0).
$$

El dèficit relatiu dominant és $[A-\ln\Gamma(n_0+1)]/A\simeq1/W_0(A)$. A més, $dn_0/dA=1/(1+\ln n_0)$ i $d(S_{fat}/k_B)/dA=\psi(n_0+1)/(1+\ln n_0)\sim W_0(A)/(1+W_0(A))$.

**Segona aproximació, retenció de $-n$.** Resoldre $n(\ln n-1)=A$, posant $y=\ln n-1$, dóna $ye^y=A/e$. Així,

$$
n_1=\frac{A}{W_0(A/e)},\qquad \ln n_1=1+W_0(A/e),\qquad \frac{dn_1}{dA}=\frac{1}{\ln n_1}.
$$

El límit $n_1(0)=e$ es defineix per continuïtat; la fórmula amb $A/W_0(A/e)$ és $0/0$ en la substitució directa. Com que $\psi=d\ln\Gamma/dn$,

$$
\frac{d(S_{fat}/k_B)}{dA}=\frac{\psi(n_1+1)}{\ln n_1}
=1+\frac{1}{2n_1\ln n_1}-\frac{1}{12n_1^2\ln n_1}+\cdots.
$$

En la mateixa branca, $\ln\Gamma(n_1+1)-A=\tfrac12\ln(2\pi n_1)+1/(12n_1)+\cdots$, no zero. L'antic valor $0,99636761$ mesclava el coeficient $W/(1+W)$ de la branca $n_0$ amb $W_0(A/e)$ de la branca $n_1$ i no és el coeficient derivat de $n_1$.

**Igualtat exacta.** Escollim $n_*(A)>1$ com l'única solució de

$$
\ln\Gamma(n_*+1)=A,\qquad A>0.
$$

La solució és única, perquè $\ln\Gamma(n+1)$ creix estrictament per a $n\geq1$, ja que $\psi(n+1)\geq\psi(2)=1-\gamma>0$. Per a $0<n<1$, el seu logaritme és negatiu, per l'estricta convexitat de $\ln\Gamma$ entre $\Gamma(1)=\Gamma(2)=1$. Quan $A\downarrow0$, la branca exacta satisfà $n_*\to1$. La seva derivada satisfà $dn_*/dA=1/\psi(n_*+1)$ i, per construcció, $d(S_{fat}/k_B)/dA=1$.

En $A$ enorme, una correcció de primer ordre al voltant de $n_1$ és

$$
n_*\simeq n_1-\frac{\tfrac12\ln(2\pi n_1)}{\ln n_1}.
$$

La fórmula corregida és una estimació; només la definició per la gamma anul·la exactament el residu.
### Verificació numèrica de la calibració

Per a l'exemple hipotètic $A=10^{122}$, amb arrodoniment:

| Quantitat | Valor | Interpretació |
|---|---:|---|
| $W_0(A)$ | $275,297528909158$ | branca $n_0$ |
| $n_0$ | $3,63243362177\times10^{119}$ | omet $-n$ |
| $\ln\Gamma(n_0+1)$ | $9,96367566\times10^{121}$ | dèficit relatiu $\simeq0,363243362\%$ |
| $W_0(A/e)$ | $274,301154737577$ | branca $n_1$ |
| $n_1$ | $3,64562810885\times10^{119}$ | reté $-n$ |
| $\ln\Gamma(n_1+1)-A$ | $138,569515902$ | residu relatiu $1,385695159\times10^{-120}$ |
| $n_*-n_1$ | $\simeq-0,50333794$ | correcció de primer ordre |
| primer correctiu de $d(S_{fat}/k_B)/dA$ | $4,981838\times10^{-123}$ | en la branca $n_1$ |

La diferència relativa entre $n_*$ i $n_1$ és d'uns $1,38\times10^{-120}$. La precisió numèrica de la parametrització, tanmateix, no proporciona una derivació independent de $n$, d'$\Omega$ ni dels microestats.

## Part 2. Termodinàmica, quin horitzó?

Les mateixes expressions formals dels arxius base són

$$
E_H=\frac{c^4R_H}{2G_N},\quad S_{BH}=\frac{k_B\pi R_H^2c^3}{\hbar G_N},\quad V_H=\frac{4\pi R_H^3}{3},\quad dE_H=\frac{c^4}{2G_N}dR_H.
$$

**Schwarzschild.** Per a un forat negre neutre i no rotatiu, $R_H=R_S$ i $T_H=\hbar c/(4\pi k_B R_H)$. Per tant, $T_HdS_{BH}=c^4dR_H/(2G_N)=dE_H$ i $E_H-T_HS_{BH}=E_H/2$, no zero. La primera llei estàndard es tanca en aquestes variables sense el terme de pressió usat en la versió antiga. No se'n dedueix $w=1/3$. Vegeu [notes de Jacobson sobre termodinàmica de forats negres](https://www.physics.umd.edu/grt/taj/776b/lectures.pdf).

**de Sitter.** Per a l'horitzó cosmològic de de Sitter pur, s'adopta $T_{GH}=\hbar c/(2\pi k_B R_H)$, amb la normalització corresponent. Llavors $T_{GH}dS_{BH}=2dE_H$. Si, a més, s'imposa la convenció formal $dE_H=T_{GH}dS_{BH}-P_{caminho}dV_H$ al llarg de la família parametritzada per $R_H$,

$$
P_{caminho}=\frac{c^4}{8\pi G_NR_H^2},\qquad
\rho_H=\frac{E_H}{V_H}=\frac{3c^4}{8\pi G_NR_H^2},\qquad
\frac{P_{caminho}}{\rho_H}=\frac13.
$$

Aquesta pressió és formal i depèn de l'energia, la temperatura, el volum i la convenció adoptats; no és una pressió local física establerta, ni demostra radiació ni una equació d'estat. Per al contingut de buit de de Sitter, $p_{dS}=-\rho_H$ i $w=-1$, amb $\rho_H$ entesa com a densitat d'energia. Hi ha subtileses de normalització i energia en horitzons cosmològics; vegeu la discussió de [Myung](https://arxiv.org/abs/0712.3315). No es barregin les dues identificacions d'horitzó.

## Part 3. Recomptes i evolució temporal

### Dels recomptes a l'equació reduïda

Les expressions postulades en els documents base són

$$
N_{surface}=\frac{4\pi R_H^2}{\ell_P^2}=4\pi x^2,\qquad
N_{volume}=\frac{3V_H}{\ell_P^3\ln n}=\frac{4\pi x^3}{\ln n},\qquad x=\frac{R_H}{\ell_P}.
$$

En conseqüència, $N_{volume}/N_{surface}=x/\ln n$. Per a $n=n_1$ i $A=10^{122}$,

$$
\frac{N_{volume}}{N_{surface}}=\frac{\sqrt{A/\pi}}{1+W_0(A/e)}\simeq2,0493542\times10^{58}.
$$

En radis grans, $N_{volume}\sim R_H^3/\ln R_H$, mentre que $N_{surface}\sim R_H^2$. Cap d'aquests recomptes no es deriva de graus de llibertat físics, i $N_{volume}$ no s'ha de substituir per $n_1$.
Ara, **només com a hipòtesi dinàmica**, sigui $V=V_H$ i

$$
\frac{dV}{dt}=c\ell_P^2(N_{surface}-N_{volume}),\qquad \tau=\frac{t}{t_P}.
$$

Com que $dV_H/dt=4\pi R_H^2dR_H/dt$, per a $x>0$ obtenim

$$
\frac{dR_H}{dt}=c\left(1-\frac{x}{\ln n}\right),\qquad
\frac{dx}{d\tau}=F(x)=1-\frac{x}{\ln n}.
$$

La cancel·lació de $R_H^2$ no és vàlida a la vora $R_H=0$. El signe negatiu es produeix en l'exemple de radi gran, no en tots els radis positius. La derivada d'entropia satisfà, per a cada branca,

$$
\frac{dS_{fat}}{dt}=k_B\frac{d(S_{fat}/k_B)}{dA}\frac{2\pi R_H}{\ell_P^2}\frac{dR_H}{dt}.
$$

En la branca $n_1$, el coeficient és $\psi(n_1+1)/\ln n_1>0$; en la branca exacta, és 1. Així, el signe acompanya el de $dR_H/dt$, però això no demostra una llei universal per a l'entropia total ni per a l'Univers.

### Equilibris de $n_1$ i $n_*$ en la llei original

Definim $L_1(x)=1+W_0(\pi x^2/e)$ i $L_*(x)=\ln n_*(\pi x^2)$. Els camps són $F_1=1-x/L_1$ i $F_*=1-x/L_*$. Valors obtinguts numèricament, amb $F'$ derivada del camp respecte a $x$ en l'escala $\tau$:

| Branca | $x_{eq}$ | $A=\pi x_{eq}^2$ | $n$ | $F'(x_{eq})$ | Classificació |
|---|---:|---:|---:|---:|---|
| $n_1$ | 2,583362879643837 | 20,9662472251 | 13,2415932536 | -0,2034155869 | estable |
| $n_*$ | 0,165787751073324 | 0,0863484912 | 1,1803225529 | +3,9563847270 | inestable |
| $n_*$ | 2,442757744697504 | 18,7460888219 | 11,5047241273 | -0,1896509809 | estable |

En el camp aproximat, tota condició inicial positiva tendeix a l'únic equilibri. En l'exacte, per sota de l'equilibri menor val $F_*<0$; entre ells, $F_*>0$; per sobre del major, $F_*<0$. Exactament en el menor, la condició hi roman en l'equació determinista; per sota d'ell, en temps finit s'arriba a la vora; per sobre d'ell, la solució tendeix al major, assolit només en el límit de temps infinit. Més endavant ve la prova global, sense dependència d'escombratge.

### Temps integrat, no només una taxa local

En qualsevol interval que no travessi un zero del camp i en el qual $F$ no canviï de signe, la solució obeeix la quadratura exacta

$$
\tau-\tau_0=\int_{x_0}^{x}\frac{ds}{F(s)},\qquad t-t_0=t_P(\tau-\tau_0).
$$

Per a la contracció de $x_0$ fins a $x_f$, amb $x_0>x_f$ i $s>L(s)$ en tot l'interval, aquesta quadratura és

$$
\Delta\tau=\int_{x_f}^{x_0}\frac{L(s)}{s-L(s)}\,ds.
$$

Usar $L=L_1$ o $L=L_*$ dóna, respectivament, les integrals exactes de la dinàmica aproximada o de l'exacta. Per a la branca exacta, $L_*$ es defineix implícitament per la gamma; no se substitueix per $L_1$ sense marcar l'aproximació. La integral fins a qualsevol $x_f$ per sobre de l'equilibri estable és finita; quan $x_f\downarrow x_s$, $F(x)\sim F'(x_s)(x-x_s)$ i divergeix logarítmicament. Així, el temps d'arribada al mateix equilibri és infinit; la distància disminueix asimptòticament com $Ce^{F'(x_s)\tau}$.

A la regió inferior de la branca exacta, per a $0<x_0<x_u$,

$$
T-\tau_0=\int_0^{x_0}\frac{L_*(s)}{s-L_*(s)}\,ds<\infty.
$$

Aquesta integral fins a zero és impròpia, però convergent per l'expansió de frontera de més avall. Per a la condició inicial d'aquest exemple, $x_{\rm inicial}=0,1$, el càlcul numèric independent dóna $T-\tau_0\simeq0,07237702457675$ en unitats de $t_P$. Aquest exemple és una extrapolació matemàtica del postulat, no un temps físic validat.

L'escala **instantània** inicial, diferent del temps integrat, és

$$
\tau_{inst}=\frac{x_0}{|F(x_0)|}=\frac{x_0L(x_0)}{x_0-L(x_0)}\simeq L(x_0),
$$

quan $x_0\gg L(x_0)$. Per a $A_0=10^{122}$ i $n_1$, $x_0=5,64189583548\times10^{60}$ i $\tau_{inst}\simeq275,3011547376$, és a dir, $t_{inst}\simeq275,3011547376\,t_P$. No és el temps de contracció total ni el d'equilibri.

### Integració asimptòtica controlada en radis grans

En la branca $n_1$, posem $u=W_0(\pi x^2/e)>0$, de manera que $L_1=1+u$ i

$$
d\ln x=\frac12\left(1+\frac1u\right)du,\qquad
J(u)=\frac{u^2}{4}+u+\frac12\ln u,\qquad dJ=\frac{L_1}{x}dx.
$$

La integral exacta es pot descompondre, sense bescanviar igualtat per aproximació, en

$$
\Delta\tau=J(u_0)-J(u_f)+\int_{x_f}^{x_0}\frac{L_1(s)^2}{s-L_1(s)}\,ds.
$$

Si $L_1(s)/s\le\varepsilon<1$ en tot l'interval, l'última part és positiva i està fitada superiorment per $\frac{\varepsilon}{1-\varepsilon}[J(u_0)-J(u_f)]$. Com que $d(L_1/x)/dx<0$ per a $x>0$, es pot prendre $\varepsilon=L_1(x_f)/x_f$.

Exemple concret: $A_0=10^{122}$, $x_f=10^{10}$. Llavors $u_0=274,301154737577$, $u_f=42,448148451095$, $J(u_0)=19087,3891406335$, $J(u_f)=494,7836168300$ i

$$
18592,6055238035\le\Delta\tau\le18592,6056045850.
$$

Aquí $\varepsilon\simeq4,344814845\times10^{-9}$ i la correcció és menor que $0,000080782$. És el temps d'un interval explícitament escollit, no el temps total fins a l'equilibri, que divergeix. L'aproximació en radis grans també descriu el terme dominant per a $n_*$, perquè $L_*-L_1\to0$ quan $A\to\infty$; per al càlcul exacte o radis petits s'ha d'usar la quadratura de $L_*$.

## Frontera $x\to0^+$

Siguin $b=1-\gamma=0,422784335098467\ldots$ i $a=\zeta(2)-1$. Usant $\psi(2)=b$ i $\psi'(2)=a$, a partir dels [valors de la digamma](https://dlmf.nist.gov/5.4.E14) i les seves relacions de recurrència, $\ln\Gamma(2+\delta)=b\delta+\frac a2\delta^2+O(\delta^3)$. Invertint,

$$
n_*=1+\frac{A}{b}-\frac{a}{2b^3}A^2+O(A^3),\qquad
\ln n_*=\frac{A}{b}-\frac{\zeta(2)-\gamma}{2b^3}A^2+O(A^3).
$$

Amb $A=\pi x^2$, per a la llei original $\lambda=1$,

$$
F_*(x)=1-\frac{b}{\pi x}-\frac{\zeta(2)-\gamma}{2b}x+O(x^3)\longrightarrow-\infty.
$$

Per a una solució a la conca inferior que arriba a la vora en l'instant $T$,

$$
T-\tau\sim\frac{\pi x^2}{2b},\qquad x(\tau)\sim\sqrt{\frac{2b}{\pi}(T-\tau)}.
$$

Aquesta arribada en temps finit es produeix només com a límit de solucions amb $x>0$. En l'expressió original de $N_{volume}$ es produeix $0/0$ en $x=0$, però en el límit $N_{volume}\sim4bx\to0$ i $N_{surface}=4\pi x^2\to0$. Es pot **escollir** estendre contínuament la taxa de volum amb valor zero en $V=0$ i mantenir $V=0$ després de l'arribada. Això és una regla addicional per a la variable $V$, no una substitució vàlida en la fórmula original, no elimina la singularitat de $F_*$ i no fa de $x=0$ un equilibri del camp reduït, que allà no està definit. Tampoc no estableix cap continuació física.

En contrast, $n_1=e+A+O(A^2)$, $\ln n_1=1+A/e+O(A^2)$ i

$$
F_1(x)=1-x+\frac{\pi}{e}x^3+O(x^5)\longrightarrow1.
$$

L'extensió escollida $F_1(0)=1$ apunta cap enfora; tampoc no se segueix directament de la cancel·lació del factor $x^2$ en la llei de volum. La diferència sorgeix perquè $n_1$ resol $n\ln n-n=A$ fora de la seva regió asimptòtica, donant $n_1\to e$ en lloc de $n_*\to1$. En el mateix equilibri aproximat, $\ln\Gamma(n_1+1)-A\simeq2,21691208$, aproximadament el $10,57\%$ de $A$.

## Proves globals d'equilibri i prova de robustesa matemàtica $\lambda$

### Unicitat en la branca aproximada
Per a $F_1=0$, $x=\ln n_1$ i $n_1=e^x$. L'equació $n_1(\ln n_1-1)=\pi x^2$ esdevé

$$
(x-1)e^x=\pi x^2,\qquad x>1,\qquad h(x)=\frac{(x-1)e^x}{\pi x^2}.
$$

Per a $x>1$,

$$
\frac{d}{dx}\ln h(x)=\frac{x^2-2x+2}{x(x-1)}>0.
$$

Com que $h(1^+)=0$ i $h(\infty)=\infty$, hi ha exactament una arrel. El camp té signes $+$ abans i $-$ després d'ella, establint l'estabilitat i la convergència de totes les condicions inicials positives.

### Introducció controlada de $\lambda$

La prova modifica només el pes del recompte de volum en la llei postulada:

$$
\frac{dV}{dt}=c\ell_P^2(N_{surface}-\lambda N_{volume}),\qquad
\frac{dx}{d\tau}=F_\lambda(x)=1-\lambda\frac{x}{\ln n_*},\qquad
\ln\Gamma(n_*+1)=\pi x^2,\quad\lambda>0,\;x>0.
$$

Aquí $V=V_H=4\pi\ell_P^3x^3/3\propto x^3$. $\lambda=1$ recupera la llei original. **$\lambda$ és un paràmetre matemàtic introduït per provar la robustesa**, no una magnitud física mesurada, una barra d'error experimental ni una incertesa física estimada. Els resultats només demostren propietats de la família d'equacions escollida.

### Construcció de la funció dels equilibris

Siguin

$$
u=\ln n_*>0,\qquad G(u)=\ln\Gamma(1+e^u),\qquad
x(u)=\sqrt{\frac{G(u)}{\pi}},\qquad
\Lambda(u)=\frac{u}{x(u)}=\frac{\sqrt\pi\,u}{\sqrt{G(u)}}.
$$

$G(0)=0$ i $G'(u)=e^u\psi(1+e^u)>0$ per a $u\geq0$, per tant $G(u)>0$ per a $u>0$ i $x(u)$ creix estrictament de zero a infinit. L'equivalència entre equilibri positiu i $\lambda=\Lambda(u)$ és vàlida en el domini positiu. Tot i que l'expressió original de $\Lambda$ és $0/0$ en $u=0$, el seu límit és $0$; definim $\Lambda(0)=0$ per continuïtat. Aquesta extensió de la funció auxiliar no transforma $x=0$ en equilibri de la dinàmica.

### Prova de $G'''(u)>0$ en el domini necessari

Per a $z=e^u\geq1$, el [producte d'Euler per a la gamma](https://dlmf.nist.gov/5.8.E2), diferenciat, proporciona

$$
G'''(u)=z\left[-\gamma+\sum_{k=1}^{\infty}\left(\frac1k-\frac{k(k-z)}{(k+z)^3}\right)\right].
$$

Les parts entre parèntesis han de romandre combinades: les dues sèries separades divergeixen. En compactes de $u\geq0$, els termes combinats i les seves derivades necessàries són uniformement $O(k^{-2})$, justificant la diferenciació terme a terme. Cada part combinada és positiva: si $k<z$, la segona fracció és negativa; si $k\geq z$, $(k+z)^3>k^2(k-z)$. La part $k=1$ és almenys 1 per a $z\geq1$. Per tant

$$
G'''(u)\geq(1-\gamma)e^u=b e^u>0,\qquad u\geq0.
$$

La fita es demostra només en el domini necessari, no per a tot $u$ real.

### Convexitat estricta, límits i màxim únic

Definim $H(u)=uG'(u)-2G(u)$. Per diferenciació,

$$
H(0)=0,\qquad H'(0)=-b<0,\qquad H''(u)=uG'''(u)>0\;(u>0),\qquad H''(0)=0,\qquad
\Lambda'(u)=-\frac{\sqrt\pi H(u)}{2G(u)^{3/2}}.
$$
Per tant, $H$ és estrictament convexa en $u>0$ i inicialment negativa, perquè $H'(0)=-b<0$. Una funció estrictament convexa no pot tenir tres zeros diferents: en el zero intermedi, la desigualtat estricta respecte a la corda entre els zeros extrems seria incompatible amb el valor zero. Com que $H(0)=0$, hi ha com a molt un zero positiu. Per l'expansió de Stirling, $G(u)=e^u(u-1)+O(u)$, $G'(u)\sim ue^u$ i $H(u)\sim u^2e^u\to+\infty$. Així, $H$ és negativa just a la dreta de l'origen i positiva per a $u$ prou gran; per continuïtat, hi ha almenys un zero positiu. Es conclou que n'existeix exactament un, $u_c$. Com que $\Lambda'(u)=-\sqrt{\pi}H/(2G^{3/2})$, $\Lambda$ creix estrictament fins a $u_c$ i decreix estrictament després.

Els dos extrems no s'ometen:

$$
G(u)=bu+O(u^2),\quad \Lambda(u)\sim\sqrt{\frac{\pi}{b}}\sqrt u\to0\quad(u\downarrow0),
$$

$$
G(u)\sim e^u(u-1),\quad \Lambda(u)\sim\sqrt{\pi u}\,e^{-u/2}\to0\quad(u\to\infty).
$$

El màxim és, per tant, global i únic. La condició crítica $H(u_c)=0$ i les definicions donen

$$
\begin{aligned}
u_c&=0,8257171108208020, & x_c&=0,5556882037348046,\\
n_c&=e^{u_c}=2,283517713584405, & \lambda_c&=1,4859360074068902.
\end{aligned}
$$

Per evitar ambigüitat entre variables, definim la composició $\mathcal{L}(x)=\Lambda(u(x))$. En el punt crític, $dx/du=x_c/u_c=1/\lambda_c$, i la regla de la cadena proporciona

$$
\Lambda_{uu}(u_c)\simeq-1,0401105336\ne0,\qquad
\mathcal{L}_{xx}(x_c)=\lambda_c^2\Lambda_{uu}(u_c)\simeq-2,2965701097,
$$

$$
F_{\lambda_c,xx}(x_c)=\frac{\mathcal{L}_{xx}(x_c)}{\lambda_c}=\lambda_c\Lambda_{uu}(u_c)\simeq-1,5455376936.
$$

En canvi, la derivada de $F_{\lambda_c}(x(u))$ dues vegades en $u$ és $\Lambda_{uu}(u_c)/\lambda_c\simeq-0,6999699371$, un valor diferent. També $H'(u_c)\simeq1,1213802316>0$. El màxim és quadràtic i no degenerat.

### Recompte, estabilitat i conques

Com que $F_\lambda=1-\lambda/\Lambda(u)$ i $x(u)$ creix, obtenim:

| Paràmetre | Equilibris positius | Signe i evolució |
|---|---:|---|
| $0<\lambda<\lambda_c$ | dos, $x_-<x_+$ | $F<0$ per sota de $x_-$, $F>0$ entre ells, $F<0$ per sobre de $x_+$; $x_-$ inestable, $x_+$ estable |
| $\lambda=\lambda_c$ | un, $x_c$ | $F<0$ als dos costats; semiestable, atrau per la dreta i repel·leix per l'esquerra |
| $\lambda>\lambda_c$ | cap | $F<0$ en tot $x>0$; totes les trajectòries positives arriben a la vora en temps finit |

En els punts simples, $F_\lambda'(x_i)=\mathcal{L}'(x_i)/\lambda$: positiu en l'arrel menor, negatiu en la major. En la condició exactament igual a una arrel positiva, la solució hi roman. L'arribada a la vora en temps finit es produeix: per a $0<\lambda<\lambda_c$, si $0<x_{\rm inicial}<x_-$; per a $\lambda=\lambda_c$, si $0<x_{\rm inicial}<x_c$; i per a $\lambda>\lambda_c$, per a qualsevol $x_{\rm inicial}>0$ finit. En els dos casos per sota del llindar, entre l'arrel inestable i l'estable la solució creix fins a $x_+$, i per sobre de l'arrel estable decreix cap a $x_+$; en el llindar, la solució en $x_c$ roman aturada i les iniciades per sobre tendeixen a $x_c$ en temps infinit. El cas de referència $\lambda=1<\lambda_c$ té exactament les dues arrels de la taula anterior.

Per verificar les inclinacions, en un equilibri amb $u=\ln n_*$

$$
F_\lambda'(x)= -\frac1x+\frac{2}{\pi x}{u e^u\psi(1+e^u)}.
$$

En $\lambda=1$, $u=x$, i això es redueix a $2\pi/[e^x\psi(1+e^x)]-1/x$. Per a $\lambda=0,5$, les arrels són $x_-\simeq0,0703415202$ i $x_+\simeq8,4584518276$; per a $\lambda=1,4$, $x_-\simeq0,3434213206$ i $x_+\simeq0,9390632675$. Aquests exemples confirmen la classificació, però no substitueixen la prova global.

A prop del llindar inferior en $\lambda$, $x_-\sim b\lambda/\pi$ quan $\lambda\to0^+$ i $x_+\to\infty$. Exactament en $\lambda=0$, fora del domini d'aquesta prova, $F_0\equiv1$ per a $x>0$ i no hi ha equilibri. A prop del llindar superior per l'esquerra,

$$
x_\pm=x_c\pm\sqrt{\frac{2(\lambda_c-\lambda)}{|\mathcal{L}_{xx}(x_c)|}}+o\!\left(\sqrt{\lambda_c-\lambda}\right),
$$

amb coeficient $\sqrt{2/|\mathcal{L}_{xx}(x_c)|}\simeq0,9332008889$. La coalescència és, per tant, del tipus sella-node en la família matemàtica.

### Frontera i temps amb $\lambda=0$

Com que $V=V_H=4\pi\ell_P^3x^3/3$, la frontera $V=0$ correspon a $x=0$. L'expansió correcta per a la família és

$$
F_\lambda(x)=1-\frac{\lambda b}{\pi x}-\lambda\frac{\zeta(2)-\gamma}{2b}x+O(x^3),\qquad x\downarrow0.
$$

En particular,

$$
F_\lambda(x)=-\frac{\lambda(1-\gamma)}{\pi x}+1+o(1/x)\longrightarrow-\infty.
$$

Així, $x=0$ és una frontera singular, no un equilibri: l'equació reduïda $dx/d\tau=1-\lambda x/\ln n_*$ és indefinida allà, encara que s'estengui contínuament la taxa de volum.

Per tant, per a les trajectòries que assoleixen la vora,

$$
T-\tau\sim\frac{\pi x^2}{2\lambda b},\qquad
x(\tau)\sim\sqrt{\frac{2\lambda b}{\pi}(T-\tau)}.
$$

La quadratura en el tram de contracció és $\Delta\tau=\int_{x_f}^{x_{\rm inicial}} L_*(s)/[\lambda s-L_*(s)]\,ds$, quan $\lambda s>L_*(s)$ en l'interval. La seva versió impròpia en $x_f=0$ és finita en els casos indicats. Per a $\lambda=1$ i $x_{\rm inicial}=0,1$, dóna $T/t_P\simeq0,07237702458$.

<div style="break-before: page;"></div>

### El que la prova no demostra

En variar el pes de volum, la prova mostra que el recompte i el tipus d'equilibris **canvien en la família escollida**. No mesura, però, la sensibilitat a errors físics coneguts; tampoc no deriva la llei, valida els recomptes, estableix una transició cosmològica ni prova col·lapse, romanent, formació o evolució d'un horitzó real. Particularment incerta és l'extrapolació a radis de l'ordre de $\ell_P$. Per a una proposta física, calen definicions operacionals de $n$ i dels graus de llibertat, tractament de la integralitat, identificació correcta de l'horitzó, origen independent de $N_{volume}$, llei dinàmica i terme de treball, a més del contrast amb observacions i de la definició del domini de validesa.

## Conferències i fonts

Els documents base són *Análise em três partes, revisada v3* i *Cálculo em equações, revisado v3*. La nota analítica de dinàmica v4 es va incorporar i ampliar amb la prova $\lambda$ i la integració temporal de més amunt. Muse va conferir els valors crítics i la quadratura numèrica i va criticar la redacció proposada: va assenyalar la distinció entre derivades en $u$ i en $x$, la convexitat estricta, els límits als dos extrems i la distinció entre extensió i equilibri a la vora. La present versió incorpora aquestes correccions i deixa explícita la regla de la cadena. Els valors estan arrodonits; les igualtats exactes i les aproximacions estan identificades.

Fonts de les identitats especials: [NIST DLMF, Stirling](https://dlmf.nist.gov/5.11), [producte d'Euler](https://dlmf.nist.gov/5.8.E2) i [digamma](https://dlmf.nist.gov/5.4.E14). Per a les convencions d'horitzó, [Jacobson, Introductory Lectures on Black Hole Thermodynamics](https://www.physics.umd.edu/grt/taj/776b/lectures.pdf) i [Myung, Thermodynamics of Schwarzschild-de Sitter black hole](https://arxiv.org/abs/0712.3315). Aquestes fonts fonamenten identitats i convencions, no validen el model dinàmic postulat.
