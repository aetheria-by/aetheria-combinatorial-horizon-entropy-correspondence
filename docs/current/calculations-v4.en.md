> English translation of the Portuguese original: [calculations-v4.md](calculations-v4.md). The Portuguese text is authoritative.

# Combinatorial correspondence between horizon and entropy: calculation in equations, revision 4

**Complete mathematical derivation:** formulae, values, proofs of uniqueness and stability, time quadratures and the $\lambda$ test.

## Map of equations and results

For $x=R_H/\ell_P>0$, $\tau=t/t_P$ and $A=\pi x^2$:

$$
n_0=\frac{A}{W_0(A)},\qquad n_1=\frac{A}{W_0(A/e)},\qquad
\ln\Gamma(n_*+1)=A,\quad n_*>1.
$$

$$
\frac{dx}{d\tau}=1-\frac{x}{\ln n},\qquad
\frac{dx}{d\tau}=1-\lambda\frac{x}{\ln n_*}\quad(\lambda>0).
$$

The first is the original law; the second, a test family, not a derived physical dynamics. On the $n_1$ branch, the positive equilibrium is stable: $x\simeq2.5833628796$. For $n_*$ and $\lambda=1$, there are two equilibria: an unstable one, $x_-\simeq0.1657877511$, and a stable one, $x_+\simeq2.4427577447$. In the exact family, coalescence occurs at $x_c\simeq0.5556882037$ and $\lambda_c\simeq1.4859360074$. The body below presents, without omitting hypotheses, the entropy and thermodynamics calculations, the quadratures, the global proofs, the boundary and the numerical tests.

## Part 1. Area, entropy and inversions

### Definitions and hypotheses

Let $c$ be the speed of light, $G_N$ the gravitational constant, $\hbar$ the reduced Planck constant and $k_B$ the Boltzmann constant. The letter $G_N$ distinguishes the gravitational constant from the auxiliary function $G(u)$ introduced further on. With $R_H>0$:

$$
\ell_P^2=\frac{\hbar G_N}{c^3},\quad t_P=\frac{\ell_P}{c},\quad A_H=4\pi R_H^2,\quad A\equiv\frac{A_H}{4\ell_P^2}=\pi\frac{R_H^2}{\ell_P^2}=\frac{S_{BH}}{k_B}.
$$

As a statistical hypothesis, take $\Omega=\Gamma(n+1)$ and $S_{fat}/k_B=\ln\Omega=\ln\Gamma(n+1)$; this is not a derived counting rule. If $n$ is not an integer, the gamma function is the mathematical continuation of the factorial, not a number of integer states that one automatically has. Distinct problems solve for $n_0$, $n_1$ and $n_*$ below. The principal real branch of Lambert is $W_0$, with $W_0(z)e^{W_0(z)}=z$.

For $n\to\infty$, the [Stirling expansion](https://dlmf.nist.gov/5.11.E1) gives

$$
\ln\Gamma(n+1)=n\ln n-n+\tfrac12\ln(2\pi n)+\frac1{12n}-\frac1{360n^3}+\cdots.
$$

### Three inversions, three meanings

**First approximation, omission of $-n$.** Solving $n\ln n=A$ with $y=\ln n$ gives $ye^y=A$, hence

$$
n_0=\frac{A}{W_0(A)},\qquad \ln n_0=W_0(A),\qquad
\ln\Gamma(n_0+1)\simeq A-n_0+\tfrac12\ln(2\pi n_0).
$$

Dominant is the relative deficit $[A-\ln\Gamma(n_0+1)]/A\simeq1/W_0(A)$. Moreover, $dn_0/dA=1/(1+\ln n_0)$ and $d(S_{fat}/k_B)/dA=\psi(n_0+1)/(1+\ln n_0)\sim W_0(A)/(1+W_0(A))$ hold.

**Second approximation, retention of $-n$.** Solving $n(\ln n-1)=A$, putting $y=\ln n-1$, gives $ye^y=A/e$. Thus,

$$
n_1=\frac{A}{W_0(A/e)},\qquad \ln n_1=1+W_0(A/e),\qquad \frac{dn_1}{dA}=\frac{1}{\ln n_1}.
$$

By continuity the limit $n_1(0)=e$ is defined; in direct substitution, the formula with $A/W_0(A/e)$ gives $0/0$. Since $\psi=d\ln\Gamma/dn$,

$$
\frac{d(S_{fat}/k_B)}{dA}=\frac{\psi(n_1+1)}{\ln n_1}
=1+\frac{1}{2n_1\ln n_1}-\frac{1}{12n_1^2\ln n_1}+\cdots.
$$
On the same branch, $\ln\Gamma(n_1+1)-A=\tfrac12\ln(2\pi n_1)+1/(12n_1)+\cdots$ is not zero. The old value $0.99636761$ mixed the coefficient $W/(1+W)$ of the $n_0$ branch with $W_0(A/e)$ of the $n_1$ branch; it is not the coefficient derived from $n_1$.

**Exact equality.** We choose $n_*(A)>1$ as the unique solution of

$$
\ln\Gamma(n_*+1)=A,\qquad A>0.
$$

Unique is the solution: for $n\geq1$, $\ln\Gamma(n+1)$ grows strictly, since $\psi(n+1)\geq\psi(2)=1-\gamma>0$. For $0<n<1$, negative is its logarithm, by the strict convexity of $\ln\Gamma$ between $\Gamma(1)=\Gamma(2)=1$. When $A\downarrow0$, the exact branch satisfies $n_*\to1$. Its derivative satisfies $dn_*/dA=1/\psi(n_*+1)$; by construction, $d(S_{fat}/k_B)/dA=1$.

At enormous $A$, a first-order correction around $n_1$ is

$$
n_*\simeq n_1-\frac{\tfrac12\ln(2\pi n_1)}{\ln n_1}.
$$

An estimate is the corrected formula; only the definition by the gamma makes the residue exactly zero.

### Numerical verification of the calibration

For the hypothetical example $A=10^{122}$, with rounding:

| Quantity | Value | Interpretation |
|---|---:|---|
| $W_0(A)$ | $275.297528909158$ | $n_0$ branch |
| $n_0$ | $3.63243362177\times10^{119}$ | omits $-n$ |
| $\ln\Gamma(n_0+1)$ | $9.96367566\times10^{121}$ | relative deficit $\simeq0.363243362\%$ |
| $W_0(A/e)$ | $274.301154737577$ | $n_1$ branch |
| $n_1$ | $3.64562810885\times10^{119}$ | retains $-n$ |
| $\ln\Gamma(n_1+1)-A$ | $138.569515902$ | relative residue $1.385695159\times10^{-120}$ |
| $n_*-n_1$ | $\simeq-0.50333794$ | first-order correction |
| first corrective term of $d(S_{fat}/k_B)/dA$ | $4.981838\times10^{-123}$ | on the $n_1$ branch |

About $1.38\times10^{-120}$ is the relative difference between $n_*$ and $n_1$. Independent derivation of $n$, of $\Omega$ or of the microstates, the numerical precision of the parametrisation does not provide.

## Part 2. Thermodynamics, which horizon?

From the base files, the formal expressions are

$$
E_H=\frac{c^4R_H}{2G_N},\quad S_{BH}=\frac{k_B\pi R_H^2c^3}{\hbar G_N},\quad V_H=\frac{4\pi R_H^3}{3},\quad dE_H=\frac{c^4}{2G_N}dR_H.
$$

**Schwarzschild.** For a neutral, non-rotating black hole, $R_H=R_S$ and $T_H=\hbar c/(4\pi k_B R_H)$. Hence $T_HdS_{BH}=c^4dR_H/(2G_N)=dE_H$ and $E_H-T_HS_{BH}=E_H/2$, not zero. Without the pressure term of the old version, the standard first law closes in these variables. From this $w=1/3$ is not deduced. See [Jacobson's notes on black hole thermodynamics](https://www.physics.umd.edu/grt/taj/776b/lectures.pdf).

**de Sitter.** For the cosmological horizon of pure de Sitter, $T_{GH}=\hbar c/(2\pi k_BR_H)$ is adopted, with the corresponding normalisation. Then $T_{GH}dS_{BH}=2dE_H$. If, additionally, the formal convention $dE_H=T_{GH}dS_{BH}-P_{caminho}dV_H$ is imposed along the family parametrised by $R_H$,

$$
P_{caminho}=\frac{c^4}{8\pi G_NR_H^2},\qquad
\rho_H=\frac{E_H}{V_H}=\frac{3c^4}{8\pi G_NR_H^2},\qquad
\frac{P_{caminho}}{\rho_H}=\frac13.
$$

This pressure is formal and depends on the energy, temperature, volume and convention adopted; it is not an established local physical pressure, nor does it demonstrate radiation or an equation of state. For the vacuum content of de Sitter, $p_{dS}=-\rho_H$ and $w=-1$, understanding $\rho_H$ as energy density. Subtleties of normalisation and energy occur at cosmological horizons; see the discussion by [Myung](https://arxiv.org/abs/0712.3315). The two horizon identifications must not be mixed.

## Part 3. Counts and time evolution

### From the counts to the reduced equation

The expressions postulated in the base documents are

$$
N_{surface}=\frac{4\pi R_H^2}{\ell_P^2}=4\pi x^2,\qquad
N_{volume}=\frac{3V_H}{\ell_P^3\ln n}=\frac{4\pi x^3}{\ln n},\qquad x=\frac{R_H}{\ell_P}.
$$

Consequently, $N_{volume}/N_{surface}=x/\ln n$. For $n=n_1$ and $A=10^{122}$,

$$
\frac{N_{volume}}{N_{surface}}=\frac{\sqrt{A/\pi}}{1+W_0(A/e)}\simeq2.0493542\times10^{58}.
$$

At large radii, $N_{volume}\sim R_H^3/\ln R_H$, while $N_{surface}\sim R_H^2$. None of these counts is derived from physical degrees of freedom; nor should $N_{volume}$ be replaced by $n_1$.

Now, **only as a dynamical hypothesis**, let $V=V_H$ and

$$
\frac{dV}{dt}=c\ell_P^2(N_{surface}-N_{volume}),\qquad \tau=\frac{t}{t_P}.
$$

Since $dV_H/dt=4\pi R_H^2dR_H/dt$, for $x>0$ we obtain

$$
\frac{dR_H}{dt}=c\left(1-\frac{x}{\ln n}\right),\qquad
\frac{dx}{d\tau}=F(x)=1-\frac{x}{\ln n}.
$$

At the boundary $R_H=0$, the cancellation of $R_H^2$ is not valid. In the large-radius example, the sign is negative; it is not so at all positive radii. For each branch, the entropy derivative satisfies

$$
\frac{dS_{fat}}{dt}=k_B\frac{d(S_{fat}/k_B)}{dA}\frac{2\pi R_H}{\ell_P^2}\frac{dR_H}{dt}.
$$

On the $n_1$ branch the coefficient is $\psi(n_1+1)/\ln n_1>0$; on the exact one it is 1. Thus, the sign follows that of $dR_H/dt$, but this does not demonstrate a universal law for the total entropy or for the Universe.

### Equilibria of $n_1$ and $n_*$ in the original law

Define $L_1(x)=1+W_0(\pi x^2/e)$ and $L_*(x)=\ln n_*(\pi x^2)$. The fields are $F_1=1-x/L_1$ and $F_*=1-x/L_*$. Values obtained numerically, with $F'$ the derivative of the field with respect to $x$ on the $\tau$ scale:

| Branch | $x_{eq}$ | $A=\pi x_{eq}^2$ | $n$ | $F'(x_{eq})$ | Classification |
|---|---:|---:|---:|---:|---|
| $n_1$ | 2.583362879643837 | 20.9662472251 | 13.2415932536 | -0.2034155869 | stable |
| $n_*$ | 0.165787751073324 | 0.0863484912 | 1.1803225529 | +3.9563847270 | unstable |
| $n_*$ | 2.442757744697504 | 18.7460888219 | 11.5047241273 | -0.1896509809 | stable |

In the approximate field, every positive initial condition tends to the single equilibrium. In the exact one, below the smaller equilibrium $F_*<0$ holds, between them $F_*>0$ and above the larger $F_*<0$. The condition exactly at the smaller equilibrium remains there according to the deterministic equation; below it, the solution reaches the boundary in finite time; above it, it tends to the larger, reached only in the limit of infinite time. The global proof follows below, without depending on a scan.

### Integrated time, not only a local rate

In any interval that does not cross a zero of the field and in which $F$ does not change sign, the solution obeys the exact quadrature

$$
\tau-\tau_0=\int_{x_0}^{x}\frac{ds}{F(s)},\qquad t-t_0=t_P(\tau-\tau_0).
$$

In the contraction from $x_0$ to $x_f$, if $x_0>x_f$ and $s>L(s)$ throughout the interval, the quadrature is written thus:

$$
\Delta\tau=\int_{x_f}^{x_0}\frac{L(s)}{s-L(s)}\,ds.
$$

With $L=L_1$ or $L=L_*$, the exact integrals of the approximate dynamics or of the exact dynamics are obtained, respectively. On the exact branch, $L_*$ is defined implicitly by the gamma; it must not be replaced by $L_1$ without marking the approximation. Finite is the integral up to any $x_f$ above the stable equilibrium; when $x_f\downarrow x_s$, it diverges logarithmically, since $F(x)\sim F'(x_s)(x-x_s)$. Therefore, the time to the equilibrium itself is infinite; asymptotically, the distance decreases as $Ce^{F'(x_s)\tau}$.

In the lower region of the exact branch, for $0<x_0<x_u$,

$$
T-\tau_0=\int_0^{x_0}\frac{L_*(s)}{s-L_*(s)}\,ds<\infty.
$$

Improper is this integral down to zero, but convergent by the boundary expansion below. For $x_{\rm inicial}=0.1$, the initial condition of this example, independent numerical calculation gives $T-\tau_0\simeq0.07237702457675$ in units of $t_P$. This example extrapolates the postulate mathematically; it is not a validated physical time.

The **instantaneous** scale, different from the integrated time, is

$$
\tau_{inst}=\frac{x_0}{|F(x_0)|}=\frac{x_0L(x_0)}{x_0-L(x_0)}\simeq L(x_0),
$$

when $x_0\gg L(x_0)$. For $A_0=10^{122}$ and $n_1$, $x_0=5.64189583548\times10^{60}$ and $\tau_{inst}\simeq275.3011547376$, that is, $t_{inst}\simeq275.3011547376\,t_P$. It is not the total contraction time, nor the time to the equilibrium.

### Controlled asymptotic integration at large radii

On the $n_1$ branch, take $u=W_0(\pi x^2/e)>0$; hence $L_1=1+u$ and

$$
d\ln x=\frac12\left(1+\frac1u\right)du,\qquad
J(u)=\frac{u^2}{4}+u+\frac12\ln u,\qquad dJ=\frac{L_1}{x}dx.
$$

Without turning an equality into an approximation, the exact integral is decomposed into

$$
\Delta\tau=J(u_0)-J(u_f)+\int_{x_f}^{x_0}\frac{L_1(s)^2}{s-L_1(s)}\,ds.
$$

If $L_1(s)/s\le\varepsilon<1$ throughout the interval, the last term is positive and bounded above by $\frac{\varepsilon}{1-\varepsilon}[J(u_0)-J(u_f)]$. Since $d(L_1/x)/dx<0$ for $x>0$, one may take $\varepsilon=L_1(x_f)/x_f$.

Concrete example: $A_0=10^{122}$, $x_f=10^{10}$. Then $u_0=274.301154737577$, $u_f=42.448148451095$, $J(u_0)=19087.3891406335$, $J(u_f)=494.7836168300$ and

$$
18592.6055238035\le\Delta\tau\le18592.6056045850.
$$

Here, $\varepsilon\simeq4.344814845\times10^{-9}$, and the correction is less than $0.000080782$. This is the time for an explicitly chosen interval, not the total time to the equilibrium, which diverges. For $n_*$ too, the large-radius approximation describes the dominant term, since $L_*-L_1\to0$ when $A\to\infty$; for exact calculation or small radii, use the quadrature of $L_*$.

## Boundary $x\to0^+$

Let $b=1-\gamma=0.422784335098467\ldots$ and $a=\zeta(2)-1$. Using $\psi(2)=b$ and $\psi'(2)=a$, from the [digamma values](https://dlmf.nist.gov/5.4.E14) and their recurrence relations, $\ln\Gamma(2+\delta)=b\delta+\frac a2\delta^2+O(\delta^3)$. Inverting,

$$
n_*=1+\frac{A}{b}-\frac{a}{2b^3}A^2+O(A^3),\qquad
\ln n_*=\frac{A}{b}-\frac{\zeta(2)-\gamma}{2b^3}A^2+O(A^3).
$$

With $A=\pi x^2$, for the original law $\lambda=1$,

$$
F_*(x)=1-\frac{b}{\pi x}-\frac{\zeta(2)-\gamma}{2b}x+O(x^3)\longrightarrow-\infty.
$$

For a solution in the lower basin that reaches the boundary at instant $T$,

$$
T-\tau\sim\frac{\pi x^2}{2b},\qquad x(\tau)\sim\sqrt{\frac{2b}{\pi}(T-\tau)}.
$$

Arrival in finite time occurs only as the limit of solutions with $x>0$. At $x=0$, $0/0$ occurs in the original expression for $N_{volume}$; in the limit, however, $N_{volume}\sim4bx\to0$ and $N_{surface}=4\pi x^2\to0$. **Choosing** to extend the volume rate continuously, assigning it the value zero at $V=0$ and keeping $V=0$ after arrival, is possible. This is an additional rule for the variable $V$: it is not a valid substitution in the original formula, it does not remove the singularity of $F_*$ nor make $x=0$ an equilibrium of the reduced field, which is not defined there. Nor does it establish any physical continuation.
In contrast, $n_1=e+A+O(A^2)$, $\ln n_1=1+A/e+O(A^2)$ and

$$
F_1(x)=1-x+\frac{\pi}{e}x^3+O(x^5)\longrightarrow1.
$$

The chosen extension $F_1(0)=1$ points outwards; it also does not follow directly from cancelling the factor $x^2$ in the volume law. The difference arises because $n_1$ solves $n\ln n-n=A$ outside the asymptotic region, and gives $n_1\to e$ instead of $n_*\to1$. At the approximate equilibrium itself, $\ln\Gamma(n_1+1)-A\simeq2.21691208$, about $10.57\%$ of $A$.

## Global proofs of equilibrium and mathematical robustness test $\lambda$

### Uniqueness on the approximate branch

For $F_1=0$, $x=\ln n_1$ and $n_1=e^x$. The equation $n_1(\ln n_1-1)=\pi x^2$ becomes

$$
(x-1)e^x=\pi x^2,\qquad x>1,\qquad h(x)=\frac{(x-1)e^x}{\pi x^2}.
$$

For $x>1$,

$$
\frac{d}{dx}\ln h(x)=\frac{x^2-2x+2}{x(x-1)}>0.
$$

Since $h(1^+)=0$ and $h(\infty)=\infty$, there is exactly one root. Before it, $+$ is the sign of the field; after it, $-$. Stability is thus established, as is the convergence of all positive initial conditions.

### Controlled introduction of $\lambda$

Only the weight of the volume count does the test modify in the postulated law:

$$
\frac{dV}{dt}=c\ell_P^2(N_{surface}-\lambda N_{volume}),\qquad
\frac{dx}{d\tau}=F_\lambda(x)=1-\lambda\frac{x}{\ln n_*},\qquad
\ln\Gamma(n_*+1)=\pi x^2,\quad\lambda>0,\;x>0.
$$

Here, $V=V_H=4\pi\ell_P^3x^3/3\propto x^3$. The original law is recovered with $\lambda=1$. **A mathematical parameter introduced to test robustness is $\lambda$**, not a measured physical quantity, an experimental error bar or an estimated physical uncertainty. The results demonstrate only properties of the chosen family of equations.

### Construction of the equilibrium function

Let

$$
u=\ln n_*>0,\qquad G(u)=\ln\Gamma(1+e^u),\qquad
x(u)=\sqrt{\frac{G(u)}{\pi}},\qquad
\Lambda(u)=\frac{u}{x(u)}=\frac{\sqrt\pi\,u}{\sqrt{G(u)}}.
$$

For $u\geq0$, $G'(u)=e^u\psi(1+e^u)>0$ and $G(0)=0$; therefore, $G(u)>0$ for $u>0$, and from zero to infinity $x(u)$ grows strictly. In the positive domain the equivalence between positive equilibrium and $\lambda=\Lambda(u)$ holds. At $u=0$, $0/0$ is the original expression for $\Lambda$, although its limit is $0$; by continuity we define $\Lambda(0)=0$. Extension of the auxiliary function is this definition: it does not turn $x=0$ into an equilibrium of the dynamics.

### Proof of $G'''(u)>0$ in the necessary domain

For $z=e^u\geq1$, the [Euler product for the gamma](https://dlmf.nist.gov/5.8.E2), differentiated, gives

$$
G'''(u)=z\left[-\gamma+\sum_{k=1}^{\infty}\left(\frac1k-\frac{k(k-z)}{(k+z)^3}\right)\right].
$$

Combined must the terms in parentheses remain: separately, the two series diverge. On compacts of $u\geq0$, uniformly $O(k^{-2})$ are the combined terms and their necessary derivatives; differentiation term by term is thus justified. Positive is each combined term: for $k<z$, negative is the second fraction; for $k\geq z$, $(k+z)^3>k^2(k-z)$. For $z\geq1$, at least 1 is the $k=1$ term. Hence

$$
G'''(u)\geq(1-\gamma)e^u=b e^u>0,\qquad u\geq0.
$$
The bound is demonstrated only in the necessary domain; for all real $u$, it is not.

### Strict convexity, limits and unique maximum

Define $H(u)=uG'(u)-2G(u)$. By differentiation,

$$
H(0)=0,\quad H'(0)=-b<0,\quad H''(u)=uG'''(u)>0\;(u>0),\quad H''(0)=0,\quad
\Lambda'(u)=-\frac{\sqrt{\pi}H(u)}{2G(u)^{3/2}}.
$$

Strictly convex on $u>0$ is, therefore, $H$; initially negative, since $H'(0)=-b<0$. A strictly convex function cannot have three distinct zeros: at the intermediate zero, the strict inequality with respect to the chord joining the extreme zeros would be incompatible with a zero value. Since $H(0)=0$, at most one positive zero exists. By the Stirling expansion, $G(u)=e^u(u-1)+O(u)$, $G'(u)\sim ue^u$ and $H(u)\sim u^2e^u\to+\infty$. Hence, negative is $H$ just to the right of the origin, positive for sufficiently large $u$; by continuity, at least one positive zero exists. It is concluded, therefore, that there is a single positive zero, $u_c$. Since $\Lambda'(u)=-\sqrt{\pi}H/(2G^{3/2})$, up to $u_c$ $\Lambda$ grows strictly and, afterwards, decreases.

The two ends are not omitted:

$$
G(u)=bu+O(u^2),\quad \Lambda(u)\sim\sqrt{\frac{\pi}{b}}\sqrt u\to0\quad(u\downarrow0),
$$

$$
G(u)\sim e^u(u-1),\quad \Lambda(u)\sim\sqrt{\pi u}\,e^{-u/2}\to0\quad(u\to\infty).
$$

Global is, then, the unique maximum. The critical condition $H(u_c)=0$ and the definitions give

$$
\begin{aligned}
u_c&=0.8257171108208020, & x_c&=0.5556882037348046,\\
n_c&=e^{u_c}=2.283517713584405, & \lambda_c&=1.4859360074068902.
\end{aligned}
$$

So as not to confuse variables, define the composition $\mathcal{L}(x)=\Lambda(u(x))$. At the critical point, $dx/du=x_c/u_c=1/\lambda_c$; by the chain rule, one obtains

$$
\Lambda_{uu}(u_c)\simeq-1.0401105336\ne0,\qquad
\mathcal{L}_{xx}(x_c)=\lambda_c^2\Lambda_{uu}(u_c)\simeq-2.2965701097,
$$

$$
F_{\lambda_c,xx}(x_c)=\frac{\mathcal{L}_{xx}(x_c)}{\lambda_c}=\lambda_c\Lambda_{uu}(u_c)\simeq-1.5455376936.
$$

Different is the value of the second derivative in $u$ of $F_{\lambda_c}(x(u))$: $\Lambda_{uu}(u_c)/\lambda_c\simeq-0.6999699371$. Also $H'(u_c)\simeq1.1213802316>0$. Quadratic and non-degenerate is the maximum.

### Counting, stability and basins

From $F_\lambda=1-\lambda/\Lambda(u)$ and the growth of $x(u)$, it follows:

| Parameter | Positive equilibria | Sign and evolution |
|---|---:|---|
| $0<\lambda<\lambda_c$ | two, $x_-<x_+$ | $F<0$ below $x_-$, $F>0$ between them, $F<0$ above $x_+$; $x_-$ unstable, $x_+$ stable |
| $\lambda=\lambda_c$ | one, $x_c$ | $F<0$ on both sides; semi-stable, attracts from the right and repels from the left |
| $\lambda>\lambda_c$ | none | $F<0$ for all $x>0$; all positive trajectories reach the boundary in finite time |

At the simple points, $F_\lambda'(x_i)=\mathcal{L}'(x_i)/\lambda$: positive at the smaller root, negative at the larger. If the initial condition is exactly a positive root, the solution remains in it. In finite time the arrival at the boundary occurs: for $0<\lambda<\lambda_c$, when $0<x_{\rm inicial}<x_-$; for $\lambda=\lambda_c$, when $0<x_{\rm inicial}<x_c$; and for $\lambda>\lambda_c$, for any finite $x_{\rm inicial}>0$. In the two cases below the threshold, if the initial condition lies between the unstable and stable roots, the solution grows to $x_+$; if it lies above the stable root, it decreases towards $x_+$. At the threshold, the solution started at $x_c$ remains still, and those started above tend to $x_c$ in infinite time. The reference case, $\lambda=1<\lambda_c$, presents exactly the two roots of the previous table.

To verify the slopes, at an equilibrium with $u=\ln n_*$

$$
F_\lambda'(x)= -\frac1x+\frac{2}{\pi x}{u e^u\psi(1+e^u)}.
$$

At $\lambda=1$, $u=x$, and this reduces to $2\pi/[e^x\psi(1+e^x)]-1/x$. For $\lambda=0.5$, the roots are $x_-\simeq0.0703415202$ and $x_+\simeq8.4584518276$; for $\lambda=1.4$, $x_-\simeq0.3434213206$ and $x_+\simeq0.9390632675$. The examples confirm the classification, but do not replace the global proof.

Near the lower threshold in $\lambda$, $x_-\sim b\lambda/\pi$ when $\lambda\to0^+$ and $x_+\to\infty$. Exactly at $\lambda=0$, outside the domain of this test, $F_0\equiv1$ for $x>0$ and there is no equilibrium. Near the upper threshold from the left,

$$
x_\pm=x_c\pm\sqrt{\frac{2(\lambda_c-\lambda)}{|\mathcal{L}_{xx}(x_c)|}}+o\!\left(\sqrt{\lambda_c-\lambda}\right),
$$

with coefficient $\sqrt{2/|\mathcal{L}_{xx}(x_c)|}\simeq0.9332008889$. The coalescence is, therefore, of saddle-node type in the mathematical family.

### Boundary and time with $\lambda=0$

Since $V=V_H=4\pi\ell_P^3x^3/3$, the boundary $V=0$ corresponds to $x=0$. The correct expansion for the family is

$$
F_\lambda(x)=1-\frac{\lambda b}{\pi x}-\lambda\frac{\zeta(2)-\gamma}{2b}x+O(x^3),\qquad x\downarrow0.
$$

In particular,

$$
F_\lambda(x)=-\frac{\lambda(1-\gamma)}{\pi x}+1+o(1/x)\longrightarrow-\infty.
$$

Thus, $x=0$ is a singular boundary, not an equilibrium: there the reduced equation $dx/d\tau=1-\lambda x/\ln n_*$ is undefined, even though the volume rate extends continuously.

Hence, for the trajectories that reach the boundary,

$$
T-\tau\sim\frac{\pi x^2}{2\lambda b},\qquad
x(\tau)\sim\sqrt{\frac{2\lambda b}{\pi}(T-\tau)}.
$$

On the contraction stretch, the quadrature is $\Delta\tau=\int_{x_f}^{x_{\rm inicial}} L_*(s)/[\lambda s-L_*(s)]\,ds$, if $\lambda s>L_*(s)$ in the interval. In the cases indicated, its improper version at $x_f=0$ is finite. For $\lambda=1$ and $x_{\rm inicial}=0.1$, the result is $T/t_P\simeq0.07237702458$.

<div style="break-before: page;"></div>

### What the test does not prove

The threshold shows that, on varying the volume weight, the count and the type of equilibria **change in the chosen family**. However, the test does not measure sensitivity to known physical errors, does not derive the law, does not validate the counts, does not establish a cosmological transition nor prove collapse, remnant, formation or evolution of a real horizon. Particularly uncertain is the extrapolation to radii of order $\ell_P$. For a physical proposal, operational definitions of $n$ and of the degrees of freedom, treatment of integrality, correct identification of the horizon, independent origin of $N_{volume}$, dynamical law and work term are needed, as well as confrontation with observations and a domain of validity.

## Checks and sources

*Three-part analysis, revised v3* and *Calculation in equations, revised v3* are the base documents. Incorporated and expanded with the $\lambda$ test and the time integration above was the v4 analytical dynamics note. Muse checked the critical values and the numerical quadrature and criticised the proposed wording: it pointed out the distinction between derivatives in $u$ and in $x$, the strict convexity, the limits at the two ends and the distinction between extension and equilibrium at the boundary. The present version incorporates these corrections and makes the chain rule explicit. The values are rounded; the exact equalities and the approximations are identified.

Sources of the special identities: [NIST DLMF, Stirling](https://dlmf.nist.gov/5.11), [Euler product](https://dlmf.nist.gov/5.8.E2) and [digamma](https://dlmf.nist.gov/5.4.E14). For the horizon conventions, [Jacobson, Introductory Lectures on Black Hole Thermodynamics](https://www.physics.umd.edu/grt/taj/776b/lectures.pdf) and [Myung, Thermodynamics of Schwarzschild-de Sitter black hole](https://arxiv.org/abs/0712.3315). These sources ground identities and conventions; they do not validate the postulated dynamical model.
