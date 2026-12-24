> Scots owersettin o the Portuguese oreeginal: [calculations-v4.md](calculations-v4.md). The Portuguese text is the authoritative ane.

# Combinatorial correspondence atween horizon an entropy: calculation in equations, revision 4

**Complete mathematical derivation:** formulae, values, proofs o uniqueness an stability, time quadratures an the $\lambda$ test.

## Map o equations an results

For $x=R_H/\ell_P>0$, $\tau=t/t_P$ an $A=\pi x^2$:

$$
n_0=\frac{A}{W_0(A)},\qquad n_1=\frac{A}{W_0(A/e)},\qquad
\ln\Gamma(n_*+1)=A,\quad n_*>1.
$$

$$
\frac{dx}{d\tau}=1-\frac{x}{\ln n},\qquad
\frac{dx}{d\tau}=1-\lambda\frac{x}{\ln n_*}\quad(\lambda>0).
$$

The first is the oreeginal law; the second, a test family, no a derived physical dynamics. On the $n_1$ branch, the positive equilibrium is stable: $x\simeq2.5833628796$. For $n_*$ an $\lambda=1$, there are twa equilibria: an unstable ane, $x_-\simeq0.1657877511$, an a stable ane, $x_+\simeq2.4427577447$. In the exact family, coalescence occurs at $x_c\simeq0.5556882037$ an $\lambda_c\simeq1.4859360074$. The body ablow presents, athoot omittin hypotheses, the entropy an thermodynamics calculations, the quadratures, the global proofs, the boundary an the numerical tests.

## Pairt 1. Area, entropy an inversions

### Definitions an hypotheses

Lat $c$ be the speed o licht, $G_N$ the gravitational constant, $\hbar$ the reduced Planck constant an $k_B$ the Boltzmann constant. The letter $G_N$ distinguishes the gravitational constant frae the auxiliary function $G(u)$ introduced further on. Wi $R_H>0$:

$$
\ell_P^2=\frac{\hbar G_N}{c^3},\quad t_P=\frac{\ell_P}{c},\quad A_H=4\pi R_H^2,\quad A\equiv\frac{A_H}{4\ell_P^2}=\pi\frac{R_H^2}{\ell_P^2}=\frac{S_{BH}}{k_B}.
$$

As a statistical hypothesis, tak $\Omega=\Gamma(n+1)$ an $S_{fat}/k_B=\ln\Omega=\ln\Gamma(n+1)$; this isna a derived coontin rule. Gin $n$ isna an integer, the gamma function is the mathematical continuation o the factorial, no a nummer o integer states that ane automatically has. Distinct problems solve for $n_0$, $n_1$ an $n_*$ ablow. The principal real branch o Lambert is $W_0$, wi $W_0(z)e^{W_0(z)}=z$.

For $n\to\infty$, the [Stirling expansion](https://dlmf.nist.gov/5.11.E1) gies

$$
\ln\Gamma(n+1)=n\ln n-n+\tfrac12\ln(2\pi n)+\frac1{12n}-\frac1{360n^3}+\cdots.
$$

### Three inversions, three meanins

**First approximation, omission o $-n$.** Solvin $n\ln n=A$ wi $y=\ln n$ gies $ye^y=A$, hence

$$
n_0=\frac{A}{W_0(A)},\qquad \ln n_0=W_0(A),\qquad
\ln\Gamma(n_0+1)\simeq A-n_0+\tfrac12\ln(2\pi n_0).
$$

Dominant is the relative deficit $[A-\ln\Gamma(n_0+1)]/A\simeq1/W_0(A)$. Mair, $dn_0/dA=1/(1+\ln n_0)$ an $d(S_{fat}/k_B)/dA=\psi(n_0+1)/(1+\ln n_0)\sim W_0(A)/(1+W_0(A))$ haud.

**Second approximation, retention o $-n$.** Solvin $n(\ln n-1)=A$, puttin $y=\ln n-1$, gies $ye^y=A/e$. Sae,

$$
n_1=\frac{A}{W_0(A/e)},\qquad \ln n_1=1+W_0(A/e),\qquad \frac{dn_1}{dA}=\frac{1}{\ln n_1}.
$$

Bi continuity the limit $n_1(0)=e$ is defined; in direct substitution, the formula wi $A/W_0(A/e)$ gies $0/0$. Seein $\psi=d\ln\Gamma/dn$,

$$
\frac{d(S_{fat}/k_B)}{dA}=\frac{\psi(n_1+1)}{\ln n_1}
=1+\frac{1}{2n_1\ln n_1}-\frac{1}{12n_1^2\ln n_1}+\cdots.
$$
On the same branch, $\ln\Gamma(n_1+1)-A=\tfrac12\ln(2\pi n_1)+1/(12n_1)+\cdots$ isna zero. The auld value $0.99636761$ mixed the coefficient $W/(1+W)$ o the $n_0$ branch wi $W_0(A/e)$ o the $n_1$ branch; it isna the coefficient derived frae $n_1$.

**Exact equality.** We choose $n_*(A)>1$ as the unique solution o

$$
\ln\Gamma(n_*+1)=A,\qquad A>0.
$$

Unique is the solution: for $n\geq1$, $\ln\Gamma(n+1)$ grows strictly, seein $\psi(n+1)\geq\psi(2)=1-\gamma>0$. For $0<n<1$, negative is its logarithm, bi the strict convexity o $\ln\Gamma$ atween $\Gamma(1)=\Gamma(2)=1$. Whan $A\downarrow0$, the exact branch satisfies $n_*\to1$. Its derivative satisfies $dn_*/dA=1/\psi(n_*+1)$; bi construction, $d(S_{fat}/k_B)/dA=1$.

At enormous $A$, a first-order correction aroond $n_1$ is

$$
n_*\simeq n_1-\frac{\tfrac12\ln(2\pi n_1)}{\ln n_1}.
$$

An estimate is the corrected formula; juist the definition bi the gamma maks the residue exactly zero.

### Numerical verification o the calibration

For the hypothetical example $A=10^{122}$, wi roondin:

| Quantity | Value | Interpretation |
|---|---:|---|
| $W_0(A)$ | $275.297528909158$ | $n_0$ branch |
| $n_0$ | $3.63243362177\times10^{119}$ | omits $-n$ |
| $\ln\Gamma(n_0+1)$ | $9.96367566\times10^{121}$ | relative deficit $\simeq0.363243362\%$ |
| $W_0(A/e)$ | $274.301154737577$ | $n_1$ branch |
| $n_1$ | $3.64562810885\times10^{119}$ | retains $-n$ |
| $\ln\Gamma(n_1+1)-A$ | $138.569515902$ | relative residue $1.385695159\times10^{-120}$ |
| $n_*-n_1$ | $\simeq-0.50333794$ | first-order correction |
| first corrective term o $d(S_{fat}/k_B)/dA$ | $4.981838\times10^{-123}$ | on the $n_1$ branch |

Aboot $1.38\times10^{-120}$ is the relative difference atween $n_*$ an $n_1$. Independent derivation o $n$, o $\Omega$ or o the microstates, the numerical precision o the parametrisation disna provide.

## Pairt 2. Thermodynamics, whilk horizon?

Frae the base files, the formal expressions are

$$
E_H=\frac{c^4R_H}{2G_N},\quad S_{BH}=\frac{k_B\pi R_H^2c^3}{\hbar G_N},\quad V_H=\frac{4\pi R_H^3}{3},\quad dE_H=\frac{c^4}{2G_N}dR_H.
$$

**Schwarzschild.** For a neutral, non-rotatin black hole, $R_H=R_S$ an $T_H=\hbar c/(4\pi k_B R_H)$. Hence $T_HdS_{BH}=c^4dR_H/(2G_N)=dE_H$ an $E_H-T_HS_{BH}=E_H/2$, no zero. Athoot the pressure term o the auld version, the standard first law closes in thae variables. Frae this $w=1/3$ isna deduced. See [Jacobson's notes on black hole thermodynamics](https://www.physics.umd.edu/grt/taj/776b/lectures.pdf).

**de Sitter.** For the cosmological horizon o pure de Sitter, $T_{GH}=\hbar c/(2\pi k_BR_H)$ is adopted, wi the correspondin normalisation. Syne $T_{GH}dS_{BH}=2dE_H$. Gin, additionally, the formal convention $dE_H=T_{GH}dS_{BH}-P_{caminho}dV_H$ is imposed alang the family parametrised bi $R_H$,

$$
P_{caminho}=\frac{c^4}{8\pi G_NR_H^2},\qquad
\rho_H=\frac{E_H}{V_H}=\frac{3c^4}{8\pi G_NR_H^2},\qquad
\frac{P_{caminho}}{\rho_H}=\frac13.
$$

This pressure is formal an depends on the energy, temperature, volume an convention adopted; it isna an established local physical pressure, nor dis it demonstrate radiation or an equation o state. For the vacuum content o de Sitter, $p_{dS}=-\rho_H$ an $w=-1$, unnerstandin $\rho_H$ as energy density. Subtleties o normalisation an energy occur at cosmological horizons; see the discussion bi [Myung](https://arxiv.org/abs/0712.3315). The twa horizon identifications maunna be mixed.

## Pairt 3. Coonts an time evolution

### Frae the coonts tae the reduced equation

The expressions postulated in the base documents are

$$
N_{surface}=\frac{4\pi R_H^2}{\ell_P^2}=4\pi x^2,\qquad
N_{volume}=\frac{3V_H}{\ell_P^3\ln n}=\frac{4\pi x^3}{\ln n},\qquad x=\frac{R_H}{\ell_P}.
$$

Consequently, $N_{volume}/N_{surface}=x/\ln n$. For $n=n_1$ an $A=10^{122}$,

$$
\frac{N_{volume}}{N_{surface}}=\frac{\sqrt{A/\pi}}{1+W_0(A/e)}\simeq2.0493542\times10^{58}.
$$

At big radii, $N_{volume}\sim R_H^3/\ln R_H$, while $N_{surface}\sim R_H^2$. Nane o thae coonts is derived frae physical degrees o freedom; nor should $N_{volume}$ be replaced bi $n_1$.

Nou, **juist as a dynamical hypothesis**, lat $V=V_H$ an

$$
\frac{dV}{dt}=c\ell_P^2(N_{surface}-N_{volume}),\qquad \tau=\frac{t}{t_P}.
$$

Seein $dV_H/dt=4\pi R_H^2dR_H/dt$, for $x>0$ we obtain

$$
\frac{dR_H}{dt}=c\left(1-\frac{x}{\ln n}\right),\qquad
\frac{dx}{d\tau}=F(x)=1-\frac{x}{\ln n}.
$$

At the boundary $R_H=0$, the cancellation o $R_H^2$ isna valid. In the big-radius example, the sign is negative; it isna sae at aw positive radii. For ilka branch, the entropy derivative satisfies

$$
\frac{dS_{fat}}{dt}=k_B\frac{d(S_{fat}/k_B)}{dA}\frac{2\pi R_H}{\ell_P^2}\frac{dR_H}{dt}.
$$

On the $n_1$ branch the coefficient is $\psi(n_1+1)/\ln n_1>0$; on the exact ane it is 1. Sae, the sign follows that o $dR_H/dt$, but this disna demonstrate a universal law for the total entropy or for the Universe.

### Equilibria o $n_1$ an $n_*$ in the oreeginal law

Define $L_1(x)=1+W_0(\pi x^2/e)$ an $L_*(x)=\ln n_*(\pi x^2)$. The fields are $F_1=1-x/L_1$ an $F_*=1-x/L_*$. Values obtained numerically, wi $F'$ the derivative o the field wi respect tae $x$ on the $\tau$ scale:

| Branch | $x_{eq}$ | $A=\pi x_{eq}^2$ | $n$ | $F'(x_{eq})$ | Classification |
|---|---:|---:|---:|---:|---|
| $n_1$ | 2.583362879643837 | 20.9662472251 | 13.2415932536 | -0.2034155869 | stable |
| $n_*$ | 0.165787751073324 | 0.0863484912 | 1.1803225529 | +3.9563847270 | unstable |
| $n_*$ | 2.442757744697504 | 18.7460888219 | 11.5047241273 | -0.1896509809 | stable |

In the approximate field, ilka positive initial condition tends tae the single equilibrium. In the exact ane, ablow the smawer equilibrium $F_*<0$ hauds, atween thaim $F_*>0$ an abuin the bigger $F_*<0$. The condition exactly at the smawer equilibrium bides there accordin tae the deterministic equation; ablow it, the solution reaches the boundary in finite time; abuin it, it tends tae the bigger, reached juist in the limit o infinite time. The global proof follows ablow, athoot dependin on a scan.

### Integrated time, no juist a local rate

In ony interval that disna cross a zero o the field an in whilk $F$ disna chynge sign, the solution obeys the exact quadrature

$$
\tau-\tau_0=\int_{x_0}^{x}\frac{ds}{F(s)},\qquad t-t_0=t_P(\tau-\tau_0).
$$

In the contraction frae $x_0$ tae $x_f$, gin $x_0>x_f$ an $s>L(s)$ throuoot the interval, the quadrature is written thus:

$$
\Delta\tau=\int_{x_f}^{x_0}\frac{L(s)}{s-L(s)}\,ds.
$$

Wi $L=L_1$ or $L=L_*$, the exact integrals o the approximate dynamics or o the exact dynamics are obtained, respectively. On the exact branch, $L_*$ is defined implicitly bi the gamma; it maunna be replaced bi $L_1$ athoot markin the approximation. Finite is the integral up tae ony $x_f$ abuin the stable equilibrium; whan $x_f\downarrow x_s$, it diverges logarithmically, seein $F(x)\sim F'(x_s)(x-x_s)$. Sae, the time tae the equilibrium itsel is infinite; asymptotically, the distance decreases as $Ce^{F'(x_s)\tau}$.

In the lower region o the exact branch, for $0<x_0<x_u$,

$$
T-\tau_0=\int_0^{x_0}\frac{L_*(s)}{s-L_*(s)}\,ds<\infty.
$$

Improper is this integral doon tae zero, but convergent bi the boundary expansion ablow. For $x_{\rm inicial}=0.1$, the initial condition o this example, independent numerical calculation gies $T-\tau_0\simeq0.07237702457675$ in units o $t_P$. This example extrapolates the postulate mathematically; it isna a validated physical time.

The **instantaneous** scale, different frae the integrated time, is

$$
\tau_{inst}=\frac{x_0}{|F(x_0)|}=\frac{x_0L(x_0)}{x_0-L(x_0)}\simeq L(x_0),
$$

whan $x_0\gg L(x_0)$. For $A_0=10^{122}$ an $n_1$, $x_0=5.64189583548\times10^{60}$ an $\tau_{inst}\simeq275.3011547376$, that is, $t_{inst}\simeq275.3011547376\,t_P$. It isna the total contraction time, nor the time tae the equilibrium.

### Controlled asymptotic integration at big radii

On the $n_1$ branch, tak $u=W_0(\pi x^2/e)>0$; hence $L_1=1+u$ an

$$
d\ln x=\frac12\left(1+\frac1u\right)du,\qquad
J(u)=\frac{u^2}{4}+u+\frac12\ln u,\qquad dJ=\frac{L_1}{x}dx.
$$

Athoot turnin an equality intae an approximation, the exact integral is decomposed intae

$$
\Delta\tau=J(u_0)-J(u_f)+\int_{x_f}^{x_0}\frac{L_1(s)^2}{s-L_1(s)}\,ds.
$$

Gin $L_1(s)/s\le\varepsilon<1$ throuoot the interval, the last term is positive an bounded abuin bi $\frac{\varepsilon}{1-\varepsilon}[J(u_0)-J(u_f)]$. Seein $d(L_1/x)/dx<0$ for $x>0$, ane may tak $\varepsilon=L_1(x_f)/x_f$.

Concrete example: $A_0=10^{122}$, $x_f=10^{10}$. Syne $u_0=274.301154737577$, $u_f=42.448148451095$, $J(u_0)=19087.3891406335$, $J(u_f)=494.7836168300$ an

$$
18592.6055238035\le\Delta\tau\le18592.6056045850.
$$

Here, $\varepsilon\simeq4.344814845\times10^{-9}$, an the correction is less than $0.000080782$. This is the time for an explicitly chosen interval, no the total time tae the equilibrium, whilk diverges. For $n_*$ too, the big-radius approximation describes the dominant term, seein $L_*-L_1\to0$ whan $A\to\infty$; for exact calculation or sma radii, uise the quadrature o $L_*$.

## Boundary $x\to0^+$

Lat $b=1-\gamma=0.422784335098467\ldots$ an $a=\zeta(2)-1$. Uisin $\psi(2)=b$ an $\psi'(2)=a$, frae the [digamma values](https://dlmf.nist.gov/5.4.E14) an thair recurrence relations, $\ln\Gamma(2+\delta)=b\delta+\frac a2\delta^2+O(\delta^3)$. Invertin,

$$
n_*=1+\frac{A}{b}-\frac{a}{2b^3}A^2+O(A^3),\qquad
\ln n_*=\frac{A}{b}-\frac{\zeta(2)-\gamma}{2b^3}A^2+O(A^3).
$$

Wi $A=\pi x^2$, for the oreeginal law $\lambda=1$,

$$
F_*(x)=1-\frac{b}{\pi x}-\frac{\zeta(2)-\gamma}{2b}x+O(x^3)\longrightarrow-\infty.
$$

For a solution in the lower basin that reaches the boundary at instant $T$,

$$
T-\tau\sim\frac{\pi x^2}{2b},\qquad x(\tau)\sim\sqrt{\frac{2b}{\pi}(T-\tau)}.
$$

Arrival in finite time occurs juist as the limit o solutions wi $x>0$. At $x=0$, $0/0$ occurs in the oreeginal expression for $N_{volume}$; in the limit, houiver, $N_{volume}\sim4bx\to0$ an $N_{surface}=4\pi x^2\to0$. **Choosin** tae extend the volume rate continuously, assignin it the value zero at $V=0$ an keepin $V=0$ efter arrival, is possible. This is an additional rule for the variable $V$: it isna a valid substitution in the oreeginal formula, it disna remove the singularity o $F_*$ nor mak $x=0$ an equilibrium o the reduced field, whilk isna defined there. Nor dis it establish ony physical continuation.
In contrast, $n_1=e+A+O(A^2)$, $\ln n_1=1+A/e+O(A^2)$ an

$$
F_1(x)=1-x+\frac{\pi}{e}x^3+O(x^5)\longrightarrow1.
$$

The chosen extension $F_1(0)=1$ pynts ootwards; it also disna follow direct frae cancellin the factor $x^2$ in the volume law. The difference arises acause $n_1$ solves $n\ln n-n=A$ ootside the asymptotic region, an gies $n_1\to e$ instead o $n_*\to1$. At the approximate equilibrium itsel, $\ln\Gamma(n_1+1)-A\simeq2.21691208$, aboot $10.57\%$ o $A$.

## Global proofs o equilibrium an mathematical robustness test $\lambda$

### Uniqueness on the approximate branch

For $F_1=0$, $x=\ln n_1$ an $n_1=e^x$. The equation $n_1(\ln n_1-1)=\pi x^2$ becomes

$$
(x-1)e^x=\pi x^2,\qquad x>1,\qquad h(x)=\frac{(x-1)e^x}{\pi x^2}.
$$

For $x>1$,

$$
\frac{d}{dx}\ln h(x)=\frac{x^2-2x+2}{x(x-1)}>0.
$$

Seein $h(1^+)=0$ an $h(\infty)=\infty$, there is exactly ane root. Afore it, $+$ is the sign o the field; efter it, $-$. Stability is sae established, as is the convergence o aw positive initial conditions.

### Controlled introduction o $\lambda$

Juist the wecht o the volume coont dis the test modify in the postulated law:

$$
\frac{dV}{dt}=c\ell_P^2(N_{surface}-\lambda N_{volume}),\qquad
\frac{dx}{d\tau}=F_\lambda(x)=1-\lambda\frac{x}{\ln n_*},\qquad
\ln\Gamma(n_*+1)=\pi x^2,\quad\lambda>0,\;x>0.
$$

Here, $V=V_H=4\pi\ell_P^3x^3/3\propto x^3$. The oreeginal law is recovered wi $\lambda=1$. **A mathematical parameter introduced tae test robustness is $\lambda$**, no a measured physical quantity, an experimental error bar or an estimated physical uncertainty. The results demonstrate juist properties o the chosen family o equations.

### Construction o the equilibrium function

Lat

$$
u=\ln n_*>0,\qquad G(u)=\ln\Gamma(1+e^u),\qquad
x(u)=\sqrt{\frac{G(u)}{\pi}},\qquad
\Lambda(u)=\frac{u}{x(u)}=\frac{\sqrt\pi\,u}{\sqrt{G(u)}}.
$$

For $u\geq0$, $G'(u)=e^u\psi(1+e^u)>0$ an $G(0)=0$; sae, $G(u)>0$ for $u>0$, an frae zero tae infinity $x(u)$ grows strictly. In the positive domain the equivalence atween positive equilibrium an $\lambda=\Lambda(u)$ hauds. At $u=0$, $0/0$ is the oreeginal expression for $\Lambda$, although its limit is $0$; bi continuity we define $\Lambda(0)=0$. Extension o the auxiliary function is this definition: it disna turn $x=0$ intae an equilibrium o the dynamics.

### Proof o $G'''(u)>0$ in the necessary domain

For $z=e^u\geq1$, the [Euler product for the gamma](https://dlmf.nist.gov/5.8.E2), differentiated, gies

$$
G'''(u)=z\left[-\gamma+\sum_{k=1}^{\infty}\left(\frac1k-\frac{k(k-z)}{(k+z)^3}\right)\right].
$$

Combined maun the terms in parentheses bide: separately, the twa series diverge. On compacts o $u\geq0$, uniformly $O(k^{-2})$ are the combined terms an thair necessary derivatives; differentiation term bi term is sae justified. Positive is ilka combined term: for $k<z$, negative is the second fraction; for $k\geq z$, $(k+z)^3>k^2(k-z)$. For $z\geq1$, at least 1 is the $k=1$ term. Hence

$$
G'''(u)\geq(1-\gamma)e^u=b e^u>0,\qquad u\geq0.
$$
The bound is demonstrated juist in the necessary domain; for aw real $u$, it isna.

### Strict convexity, limits an unique maximum

Define $H(u)=uG'(u)-2G(u)$. Bi differentiation,

$$
H(0)=0,\quad H'(0)=-b<0,\quad H''(u)=uG'''(u)>0\;(u>0),\quad H''(0)=0,\quad
\Lambda'(u)=-\frac{\sqrt{\pi}H(u)}{2G(u)^{3/2}}.
$$

Strictly convex on $u>0$ is, sae, $H$; initially negative, seein $H'(0)=-b<0$. A strictly convex function canna hae three distinct zeros: at the intermediate zero, the strict inequality wi respect tae the chord joinin the extreme zeros would be incompatible wi a zero value. Seein $H(0)=0$, at maist ane positive zero exists. Bi the Stirling expansion, $G(u)=e^u(u-1)+O(u)$, $G'(u)\sim ue^u$ an $H(u)\sim u^2e^u\to+\infty$. Hence, negative is $H$ juist tae the richt o the origin, positive for sufficiently big $u$; bi continuity, at least ane positive zero exists. It is concluded, sae, that there is a single positive zero, $u_c$. Seein $\Lambda'(u)=-\sqrt{\pi}H/(2G^{3/2})$, up tae $u_c$ $\Lambda$ grows strictly an, efterwards, decreases.

The twa ends arena omitted:

$$
G(u)=bu+O(u^2),\quad \Lambda(u)\sim\sqrt{\frac{\pi}{b}}\sqrt u\to0\quad(u\downarrow0),
$$

$$
G(u)\sim e^u(u-1),\quad \Lambda(u)\sim\sqrt{\pi u}\,e^{-u/2}\to0\quad(u\to\infty).
$$

Global is, syne, the unique maximum. The critical condition $H(u_c)=0$ an the definitions gie

$$
\begin{aligned}
u_c&=0.8257171108208020, & x_c&=0.5556882037348046,\\
n_c&=e^{u_c}=2.283517713584405, & \lambda_c&=1.4859360074068902.
\end{aligned}
$$

Sae as no tae confuse variables, define the composition $\mathcal{L}(x)=\Lambda(u(x))$. At the critical pynt, $dx/du=x_c/u_c=1/\lambda_c$; bi the chain rule, ane obtains

$$
\Lambda_{uu}(u_c)\simeq-1.0401105336\ne0,\qquad
\mathcal{L}_{xx}(x_c)=\lambda_c^2\Lambda_{uu}(u_c)\simeq-2.2965701097,
$$

$$
F_{\lambda_c,xx}(x_c)=\frac{\mathcal{L}_{xx}(x_c)}{\lambda_c}=\lambda_c\Lambda_{uu}(u_c)\simeq-1.5455376936.
$$

Different is the value o the second derivative in $u$ o $F_{\lambda_c}(x(u))$: $\Lambda_{uu}(u_c)/\lambda_c\simeq-0.6999699371$. Also $H'(u_c)\simeq1.1213802316>0$. Quadratic an non-degenerate is the maximum.

### Coontin, stability an basins

Frae $F_\lambda=1-\lambda/\Lambda(u)$ an the growth o $x(u)$, it follows:

| Parameter | Positive equilibria | Sign an evolution |
|---|---:|---|
| $0<\lambda<\lambda_c$ | twa, $x_-<x_+$ | $F<0$ ablow $x_-$, $F>0$ atween thaim, $F<0$ abuin $x_+$; $x_-$ unstable, $x_+$ stable |
| $\lambda=\lambda_c$ | ane, $x_c$ | $F<0$ on baith sides; semi-stable, attracts frae the richt an repels frae the left |
| $\lambda>\lambda_c$ | nane | $F<0$ for aw $x>0$; aw positive trajectories reach the boundary in finite time |

At the simple pynts, $F_\lambda'(x_i)=\mathcal{L}'(x_i)/\lambda$: positive at the smawer root, negative at the bigger. Gin the initial condition is exactly a positive root, the solution bides in it. In finite time the arrival at the boundary occurs: for $0<\lambda<\lambda_c$, whan $0<x_{\rm inicial}<x_-$; for $\lambda=\lambda_c$, whan $0<x_{\rm inicial}<x_c$; an for $\lambda>\lambda_c$, for ony finite $x_{\rm inicial}>0$. In the twa cases ablow the threshold, gin the initial condition lies atween the unstable an stable roots, the solution grows tae $x_+$; gin it lies abuin the stable root, it decreases towards $x_+$. At the threshold, the solution stairtit at $x_c$ bides still, an thae stairtit abuin tend tae $x_c$ in infinite time. The reference case, $\lambda=1<\lambda_c$, presents exactly the twa roots o the previous table.

Tae verify the slopes, at an equilibrium wi $u=\ln n_*$

$$
F_\lambda'(x)= -\frac1x+\frac{2}{\pi x}{u e^u\psi(1+e^u)}.
$$

At $\lambda=1$, $u=x$, an this reduces tae $2\pi/[e^x\psi(1+e^x)]-1/x$. For $\lambda=0.5$, the roots are $x_-\simeq0.0703415202$ an $x_+\simeq8.4584518276$; for $\lambda=1.4$, $x_-\simeq0.3434213206$ an $x_+\simeq0.9390632675$. The examples confirm the classification, but dinna replace the global proof.

Near the lower threshold in $\lambda$, $x_-\sim b\lambda/\pi$ whan $\lambda\to0^+$ an $x_+\to\infty$. Exactly at $\lambda=0$, ootside the domain o this test, $F_0\equiv1$ for $x>0$ an there is nae equilibrium. Near the upper threshold frae the left,

$$
x_\pm=x_c\pm\sqrt{\frac{2(\lambda_c-\lambda)}{|\mathcal{L}_{xx}(x_c)|}}+o\!\left(\sqrt{\lambda_c-\lambda}\right),
$$

wi coefficient $\sqrt{2/|\mathcal{L}_{xx}(x_c)|}\simeq0.9332008889$. The coalescence is, sae, o saddle-node type in the mathematical family.

### Boundary an time wi $\lambda=0$

Seein $V=V_H=4\pi\ell_P^3x^3/3$, the boundary $V=0$ corresponds tae $x=0$. The correct expansion for the family is

$$
F_\lambda(x)=1-\frac{\lambda b}{\pi x}-\lambda\frac{\zeta(2)-\gamma}{2b}x+O(x^3),\qquad x\downarrow0.
$$

In particular,

$$
F_\lambda(x)=-\frac{\lambda(1-\gamma)}{\pi x}+1+o(1/x)\longrightarrow-\infty.
$$

Sae, $x=0$ is a singular boundary, no an equilibrium: there the reduced equation $dx/d\tau=1-\lambda x/\ln n_*$ is undefined, even though the volume rate extends continuously.

Hence, for the trajectories that reach the boundary,

$$
T-\tau\sim\frac{\pi x^2}{2\lambda b},\qquad
x(\tau)\sim\sqrt{\frac{2\lambda b}{\pi}(T-\tau)}.
$$

On the contraction stretch, the quadrature is $\Delta\tau=\int_{x_f}^{x_{\rm inicial}} L_*(s)/[\lambda s-L_*(s)]\,ds$, gin $\lambda s>L_*(s)$ in the interval. In the cases indicated, its improper version at $x_f=0$ is finite. For $\lambda=1$ an $x_{\rm inicial}=0.1$, the result is $T/t_P\simeq0.07237702458$.

<div style="break-before: page;"></div>

### Whit the test disna prove

The threshold shaws that, on varyin the volume wecht, the coont an the type o equilibria **chynge in the chosen family**. Houiver, the test disna measure sensitivity tae kent physical errors, disna derive the law, disna validate the coonts, disna establish a cosmological transition nor prove collapse, remnant, formation or evolution o a real horizon. Particularly uncertain is the extrapolation tae radii o order $\ell_P$. For a physical proposal, operational definitions o $n$ an o the degrees o freedom, treatment o integrality, correct identification o the horizon, independent origin o $N_{volume}$, dynamical law an wark term are needed, as weel as confrontation wi observations an a domain o validity.

## Checks an sources

*Three-pairt analysis, revised v3* an *Calculation in equations, revised v3* are the base documents. Incorporated an expanded wi the $\lambda$ test an the time integration abuin wis the v4 analytical dynamics note. Muse checked the critical values an the numerical quadrature an criticised the proposed wordin: it pyntit oot the distinction atween derivatives in $u$ an in $x$, the strict convexity, the limits at the twa ends an the distinction atween extension an equilibrium at the boundary. The present version incorporates thae corrections an maks the chain rule explicit. The values are roondit; the exact equalities an the approximations are identified.

Sources o the special identities: [NIST DLMF, Stirling](https://dlmf.nist.gov/5.11), [Euler product](https://dlmf.nist.gov/5.8.E2) an [digamma](https://dlmf.nist.gov/5.4.E14). For the horizon conventions, [Jacobson, Introductory Lectures on Black Hole Thermodynamics](https://www.physics.umd.edu/grt/taj/776b/lectures.pdf) an [Myung, Thermodynamics of Schwarzschild-de Sitter black hole](https://arxiv.org/abs/0712.3315). Thae sources ground identities an conventions; thay dinna validate the postulated dynamical model.
