> English translation of the Portuguese original: [analysis-v4.md](analysis-v4.md). The Portuguese text is authoritative.

# Combinatorial Horizon-Entropy Correspondence: analysis in three parts, revision 4

**Complete mathematical revision:** inversions of the entropy, conditional thermodynamics, integrated dynamics and sensitivity to the parameter $\lambda$.

The postulated law produces distinct results according to the inversion adopted. In the $n_1$ approximation there is a stable positive equilibrium; in the exact inversion $n_*$, two exist in the original case: one unstable, another stable. Certain trajectories tend towards the stable equilibrium, but only reach it in infinite time; in part of the exact basin, the boundary is reached in finite time, taken as a mathematical limit. The explicit integration and the global proof are presented in full below.

On varying only the weight of the volume count, the test finds a threshold $\lambda_c\simeq1.485936$ and coalescence at $x_c\simeq0.555688$. The parameter is a testing instrument, not a measured physical uncertainty. By themselves, these calculations do not demonstrate a real cosmological dynamics. This version preserves the caveats and conventions of the v3 texts and adds, indeed, the steps needed to verify the new conclusions.

## Part 1. Area, entropy and inversions

### Definitions and hypotheses

Let $c$ be the speed of light, $G_N$ the gravitational constant, $\hbar$ the reduced Planck constant and $k_B$ the Boltzmann constant. The letter $G_N$ distinguishes the gravitational constant from the auxiliary function $G(u)$ introduced further on. With $R_H>0$:

$$
\ell_P^2=\frac{\hbar G_N}{c^3},\quad t_P=\frac{\ell_P}{c},\quad A_H=4\pi R_H^2,\quad A\equiv\frac{A_H}{4\ell_P^2}=\pi\frac{R_H^2}{\ell_P^2}=\frac{S_{BH}}{k_B}.
$$

The statistical hypothesis is $\Omega=\Gamma(n+1)$ and $S_{fat}/k_B=\ln\Omega=\ln\Gamma(n+1)$; the counting rule derived from it, however, is not: it is a hypothesis. For non-integer $n$, the gamma function is the mathematical continuation of the factorial; it does not automatically follow from this that there is an integer number of states. Below, $n_0$, $n_1$ and $n_*$ solve different problems. The function $W_0$ is the principal real branch of Lambert $W$, $W_0(z)e^{W_0(z)}=z$.

For $n\to\infty$, the [Stirling expansion](https://dlmf.nist.gov/5.11.E1) gives

$$
\ln\Gamma(n+1)=n\ln n-n+\tfrac12\ln(2\pi n)+\frac1{12n}-\frac1{360n^3}+\cdots.
$$

### Three inversions, three meanings

**First approximation, omission of $-n$.** Solving $n\ln n=A$ by $y=\ln n$ gives $ye^y=A$, therefore

$$
n_0=\frac{A}{W_0(A)},\qquad \ln n_0=W_0(A),\qquad
\ln\Gamma(n_0+1)\simeq A-n_0+\tfrac12\ln(2\pi n_0).
$$

The dominant relative deficit is $[A-\ln\Gamma(n_0+1)]/A\simeq1/W_0(A)$. Moreover, $dn_0/dA=1/(1+\ln n_0)$ and $d(S_{fat}/k_B)/dA=\psi(n_0+1)/(1+\ln n_0)\sim W_0(A)/(1+W_0(A))$.

**Second approximation, retention of $-n$.** Solving $n(\ln n-1)=A$, putting $y=\ln n-1$, gives $ye^y=A/e$. Thus,

$$
n_1=\frac{A}{W_0(A/e)},\qquad \ln n_1=1+W_0(A/e),\qquad \frac{dn_1}{dA}=\frac{1}{\ln n_1}.
$$

The limit $n_1(0)=e$ is defined by continuity; the formula with $A/W_0(A/e)$ is $0/0$ on direct substitution. Since $\psi=d\ln\Gamma/dn$,

$$
\frac{d(S_{fat}/k_B)}{dA}=\frac{\psi(n_1+1)}{\ln n_1}
=1+\frac{1}{2n_1\ln n_1}-\frac{1}{12n_1^2\ln n_1}+\cdots.
$$

On the same branch, $\ln\Gamma(n_1+1)-A=\tfrac12\ln(2\pi n_1)+1/(12n_1)+\cdots$, not zero. The old value $0.99636761$ mixed the coefficient $W/(1+W)$ of the $n_0$ branch with $W_0(A/e)$ of the $n_1$ branch and is not the coefficient derived from $n_1$.

**Exact equality.** We choose $n_*(A)>1$ as the unique solution of

$$
\ln\Gamma(n_*+1)=A,\qquad A>0.
$$

The solution is unique, since $\ln\Gamma(n+1)$ grows strictly for $n\geq1$, as $\psi(n+1)\geq\psi(2)=1-\gamma>0$. For $0<n<1$, its logarithm is negative, by the strict convexity of $\ln\Gamma$ between $\Gamma(1)=\Gamma(2)=1$. When $A\downarrow0$, the exact branch satisfies $n_*\to1$. Its derivative satisfies $dn_*/dA=1/\psi(n_*+1)$ and, by construction, $d(S_{fat}/k_B)/dA=1$.

At enormous $A$, a first-order correction around $n_1$ is

$$
n_*\simeq n_1-\frac{\tfrac12\ln(2\pi n_1)}{\ln n_1}.
$$

The corrected formula is an estimate only; only the definition by the gamma function makes the residual exactly zero.
### Numerical verification of the calibration

For the hypothetical example $A=10^{122}$, with rounding:

| Quantity | Value | Interpretation |
|---|---:|---|
| $W_0(A)$ | $275.297528909158$ | $n_0$ branch |
| $n_0$ | $3.63243362177\times10^{119}$ | omits $-n$ |
| $\ln\Gamma(n_0+1)$ | $9.96367566\times10^{121}$ | relative deficit $\simeq0.363243362\%$ |
| $W_0(A/e)$ | $274.301154737577$ | $n_1$ branch |
| $n_1$ | $3.64562810885\times10^{119}$ | retains $-n$ |
| $\ln\Gamma(n_1+1)-A$ | $138.569515902$ | relative residual $1.385695159\times10^{-120}$ |
| $n_*-n_1$ | $\simeq-0.50333794$ | first-order correction |
| first correction to $d(S_{fat}/k_B)/dA$ | $4.981838\times10^{-123}$ | on the $n_1$ branch |

The relative difference between $n_*$ and $n_1$ is about $1.38\times10^{-120}$. The numerical precision of the parametrisation, however, does not provide an independent derivation of $n$, of $\Omega$ or of the microstates.

## Part 2. Thermodynamics, which horizon?

The same formal expressions as in the base files are

$$
E_H=\frac{c^4R_H}{2G_N},\quad S_{BH}=\frac{k_B\pi R_H^2c^3}{\hbar G_N},\quad V_H=\frac{4\pi R_H^3}{3},\quad dE_H=\frac{c^4}{2G_N}dR_H.
$$

**Schwarzschild.** For a neutral, non-rotating black hole, $R_H=R_S$ and $T_H=\hbar c/(4\pi k_B R_H)$. Hence $T_HdS_{BH}=c^4dR_H/(2G_N)=dE_H$ and $E_H-T_HS_{BH}=E_H/2$, not zero. The standard first law closes in these variables without the pressure term used in the old version. It does not follow from this that $w=1/3$. See [Jacobson's notes on black hole thermodynamics](https://www.physics.umd.edu/grt/taj/776b/lectures.pdf).

**de Sitter.** For the cosmological horizon of pure de Sitter, $T_{GH}=\hbar c/(2\pi k_B R_H)$ is adopted, with the corresponding normalisation. Then $T_{GH}dS_{BH}=2dE_H$. If, additionally, the formal convention $dE_H=T_{GH}dS_{BH}-P_{caminho}dV_H$ is imposed along the family parametrised by $R_H$,

$$
P_{caminho}=\frac{c^4}{8\pi G_NR_H^2},\qquad
\rho_H=\frac{E_H}{V_H}=\frac{3c^4}{8\pi G_NR_H^2},\qquad
\frac{P_{caminho}}{\rho_H}=\frac13.
$$

This pressure is formal and depends on the energy, temperature, volume and convention adopted; it is not an established local physical pressure, nor does it demonstrate radiation or an equation of state. For the vacuum content of de Sitter, $p_{dS}=-\rho_H$ and $w=-1$, with $\rho_H$ understood as energy density. There are subtleties of normalisation and energy in cosmological horizons; see the discussion by [Myung](https://arxiv.org/abs/0712.3315). The two horizon identifications must not be mixed.

## Part 3. Counts and time evolution

### From counts to the reduced equation

The postulated expressions in the base documents are

$$
N_{surface}=\frac{4\pi R_H^2}{\ell_P^2}=4\pi x^2,\qquad
N_{volume}=\frac{3V_H}{\ell_P^3\ln n}=\frac{4\pi x^3}{\ln n},\qquad x=\frac{R_H}{\ell_P}.
$$

Consequently, $N_{volume}/N_{surface}=x/\ln n$. For $n=n_1$ and $A=10^{122}$,

$$
\frac{N_{volume}}{N_{surface}}=\frac{\sqrt{A/\pi}}{1+W_0(A/e)}\simeq2.0493542\times10^{58}.
$$

At large radii, $N_{volume}\sim R_H^3/\ln R_H$, while $N_{surface}\sim R_H^2$. None of these counts is derived from physical degrees of freedom, and $N_{volume}$ must not be replaced by $n_1$.
Now, **only as a dynamical hypothesis**, let $V=V_H$ and

$$
\frac{dV}{dt}=c\ell_P^2(N_{surface}-N_{volume}),\qquad \tau=\frac{t}{t_P}.
$$

Since $dV_H/dt=4\pi R_H^2dR_H/dt$, for $x>0$ we obtain

$$
\frac{dR_H}{dt}=c\left(1-\frac{x}{\ln n}\right),\qquad
\frac{dx}{d\tau}=F(x)=1-\frac{x}{\ln n}.
$$

The cancellation of $R_H^2$ is not valid at the boundary $R_H=0$. The negative sign occurs in the large-radius example, not at all positive radii. The entropy derivative satisfies, for each branch,

$$
\frac{dS_{fat}}{dt}=k_B\frac{d(S_{fat}/k_B)}{dA}\frac{2\pi R_H}{\ell_P^2}\frac{dR_H}{dt}.
$$

On the $n_1$ branch, the coefficient is $\psi(n_1+1)/\ln n_1>0$; on the exact branch, it is 1. Thus, the sign follows that of $dR_H/dt$, but this does not demonstrate a universal law for the total entropy or for the Universe.

### Equilibria of $n_1$ and $n_*$ in the original law

Define $L_1(x)=1+W_0(\pi x^2/e)$ and $L_*(x)=\ln n_*(\pi x^2)$. The fields are $F_1=1-x/L_1$ and $F_*=1-x/L_*$. Values obtained numerically, with $F'$ the derivative of the field with respect to $x$ on the $\tau$ scale:

| Branch | $x_{eq}$ | $A=\pi x_{eq}^2$ | $n$ | $F'(x_{eq})$ | Classification |
|---|---:|---:|---:|---:|---|
| $n_1$ | 2.583362879643837 | 20.9662472251 | 13.2415932536 | -0.2034155869 | stable |
| $n_*$ | 0.165787751073324 | 0.0863484912 | 1.1803225529 | +3.9563847270 | unstable |
| $n_*$ | 2.442757744697504 | 18.7460888219 | 11.5047241273 | -0.1896509809 | stable |

In the approximate field, every positive initial condition tends towards the single equilibrium. In the exact field, below the smaller equilibrium $F_*<0$; between them, $F_*>0$; above the larger, $F_*<0$. Exactly at the smaller one, the condition remains there in the deterministic equation; below it, the boundary is reached in finite time; above it, the solution tends towards the larger one, reached only in the limit of infinite time. The global proof follows, without dependence on a scan.

### Integrated time, not only a local rate

On any interval that does not cross a zero of the field and on which $F$ does not change sign, the solution obeys the exact quadrature

$$
\tau-\tau_0=\int_{x_0}^{x}\frac{ds}{F(s)},\qquad t-t_0=t_P(\tau-\tau_0).
$$

For contraction from $x_0$ to $x_f$, with $x_0>x_f$ and $s>L(s)$ throughout the interval, this quadrature is

$$
\Delta\tau=\int_{x_f}^{x_0}\frac{L(s)}{s-L(s)}\,ds.
$$

Using $L=L_1$ or $L=L_*$ gives, respectively, the exact integrals of the approximate or the exact dynamics. For the exact branch $L_*$ is defined implicitly by the gamma function; it must not be replaced by $L_1$ without marking the approximation. The integral to any $x_f$ above the stable equilibrium is finite; when $x_f\downarrow x_s$, $F(x)\sim F'(x_s)(x-x_s)$ and it diverges logarithmically. Thus the arrival time at the equilibrium itself is infinite; the distance decreases asymptotically as $Ce^{F'(x_s)\tau}$.

In the lower region of the exact branch, for $0<x_0<x_u$,

$$
T-\tau_0=\int_0^{x_0}\frac{L_*(s)}{s-L_*(s)}\,ds<\infty.
$$

This integral to zero is improper, but convergent by the boundary expansion below. For the initial condition of this example, $x_{\rm inicial}=0.1$, the independent numerical calculation gives $T-\tau_0\simeq0.07237702457675$ in units of $t_P$. This example is a mathematical extrapolation of the postulate, not a validated physical time.

The **instantaneous** scale, different from the integrated time, is

$$
\tau_{inst}=\frac{x_0}{|F(x_0)|}=\frac{x_0L(x_0)}{x_0-L(x_0)}\simeq L(x_0),
$$

when $x_0\gg L(x_0)$. For $A_0=10^{122}$ and $n_1$, $x_0=5.64189583548\times10^{60}$ and $\tau_{inst}\simeq275.3011547376$, that is, $t_{inst}\simeq275.3011547376\,t_P$. It is neither the total contraction time nor the time to equilibrium.

### Controlled asymptotic integration at large radii

On the $n_1$ branch, put $u=W_0(\pi x^2/e)>0$, so that $L_1=1+u$ and

$$
d\ln x=\frac12\left(1+\frac1u\right)du,\qquad
J(u)=\frac{u^2}{4}+u+\frac12\ln u,\qquad dJ=\frac{L_1}{x}dx.
$$

The exact integral can be decomposed, without exchanging equality for approximation, into

$$
\Delta\tau=J(u_0)-J(u_f)+\int_{x_f}^{x_0}\frac{L_1(s)^2}{s-L_1(s)}\,ds.
$$

If $L_1(s)/s\le\varepsilon<1$ throughout the interval, the last term is positive and bounded above by $\frac{\varepsilon}{1-\varepsilon}[J(u_0)-J(u_f)]$. Since $d(L_1/x)/dx<0$ for $x>0$, one may take $\varepsilon=L_1(x_f)/x_f$.

Concrete example: $A_0=10^{122}$, $x_f=10^{10}$. Then $u_0=274.301154737577$, $u_f=42.448148451095$, $J(u_0)=19087.3891406335$, $J(u_f)=494.7836168300$ and

$$
18592.6055238035\le\Delta\tau\le18592.6056045850.
$$

Here $\varepsilon\simeq4.344814845\times10^{-9}$ and the correction is less than $0.000080782$. It is the time of an explicitly chosen interval, not the total time to equilibrium, which diverges. The large-radius approximation also describes the dominant term for $n_*$, since $L_*-L_1\to0$ when $A\to\infty$; for the exact calculation or small radii the $L_*$ quadrature must be used.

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

For a solution in the lower basin that reaches the boundary at time $T$,

$$
T-\tau\sim\frac{\pi x^2}{2b},\qquad x(\tau)\sim\sqrt{\frac{2b}{\pi}(T-\tau)}.
$$

This arrival in finite time occurs only as the limit of solutions with $x>0$. In the original expression for $N_{volume}$ there is $0/0$ at $x=0$, but in the limit $N_{volume}\sim4bx\to0$ and $N_{surface}=4\pi x^2\to0$. One may **choose** to extend continuously the volume rate with value zero at $V=0$ and keep $V=0$ after arrival. This is an additional rule for the variable $V$, not a valid substitution in the original formula, it does not remove the singularity of $F_*$ and it does not make $x=0$ an equilibrium of the reduced field, which is not defined there. Nor does it establish any physical continuation.

In contrast, $n_1=e+A+O(A^2)$, $\ln n_1=1+A/e+O(A^2)$ and

$$
F_1(x)=1-x+\frac{\pi}{e}x^3+O(x^5)\longrightarrow1.
$$

The chosen extension $F_1(0)=1$ points outwards; it also does not follow directly from cancelling the factor $x^2$ in the volume law. The difference arises because $n_1$ solves $n\ln n-n=A$ outside its asymptotic region, giving $n_1\to e$ instead of $n_*\to1$. At the approximate equilibrium itself, $\ln\Gamma(n_1+1)-A\simeq2.21691208$, about $10.57\%$ of $A$.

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

Since $h(1^+)=0$ and $h(\infty)=\infty$, there is exactly one root. The field has signs $+$ before it and $-$ after it, establishing stability and the convergence of all positive initial conditions.

### Controlled introduction of $\lambda$

The test modifies only the weight of the volume count in the postulated law:

$$
\frac{dV}{dt}=c\ell_P^2(N_{surface}-\lambda N_{volume}),\qquad
\frac{dx}{d\tau}=F_\lambda(x)=1-\lambda\frac{x}{\ln n_*},\qquad
\ln\Gamma(n_*+1)=\pi x^2,\quad\lambda>0,\;x>0.
$$

Here $V=V_H=4\pi\ell_P^3x^3/3\propto x^3$. $\lambda=1$ recovers the original law. **$\lambda$ is a mathematical parameter introduced to test robustness**, not a measured physical quantity, an experimental error bar or an estimated physical uncertainty. The results only demonstrate properties of the chosen family of equations.

### Construction of the equilibrium function

Let

$$
u=\ln n_*>0,\qquad G(u)=\ln\Gamma(1+e^u),\qquad
x(u)=\sqrt{\frac{G(u)}{\pi}},\qquad
\Lambda(u)=\frac{u}{x(u)}=\frac{\sqrt\pi\,u}{\sqrt{G(u)}}.
$$

$G(0)=0$ and $G'(u)=e^u\psi(1+e^u)>0$ for $u\geq0$, therefore $G(u)>0$ for $u>0$ and $x(u)$ grows strictly from zero to infinity. The equivalence between a positive equilibrium and $\lambda=\Lambda(u)$ is valid in the positive domain. Although the original expression for $\Lambda$ is $0/0$ at $u=0$, its limit is $0$; we define $\Lambda(0)=0$ by continuity. This extension of the auxiliary function does not turn $x=0$ into an equilibrium of the dynamics.

### Proof of $G'''(u)>0$ on the domain needed

For $z=e^u\geq1$, the [Euler product for the gamma function](https://dlmf.nist.gov/5.8.E2), differentiated, gives

$$
G'''(u)=z\left[-\gamma+\sum_{k=1}^{\infty}\left(\frac1k-\frac{k(k-z)}{(k+z)^3}\right)\right].
$$

The terms in parentheses must remain combined: the two separate series diverge. On compact sets of $u\geq0$, the combined terms and their necessary derivatives are uniformly $O(k^{-2})$, justifying term-by-term differentiation. Each combined term is positive: if $k<z$, the second fraction is negative; if $k\geq z$, $(k+z)^3>k^2(k-z)$. The $k=1$ term is at least 1 for $z\geq1$. Hence

$$
G'''(u)\geq(1-\gamma)e^u=b e^u>0,\qquad u\geq0.
$$

The bound is demonstrated only on the domain needed, not for all real $u$.

### Strict convexity, limits and unique maximum

Define $H(u)=uG'(u)-2G(u)$. By differentiation,

$$
H(0)=0,\qquad H'(0)=-b<0,\qquad H''(u)=uG'''(u)>0\;(u>0),\qquad H''(0)=0,\qquad
\Lambda'(u)=-\frac{\sqrt\pi H(u)}{2G(u)^{3/2}}.
$$
Therefore $H$ is strictly convex for $u>0$ and initially negative, since $H'(0)=-b<0$. A strictly convex function cannot have three distinct zeros: at the intermediate zero, the strict inequality with respect to the chord between the extreme zeros would be incompatible with a zero value. Since $H(0)=0$, there is at most one positive zero. By the Stirling expansion, $G(u)=e^u(u-1)+O(u)$, $G'(u)\sim ue^u$ and $H(u)\sim u^2e^u\to+\infty$. Thus $H$ is negative just to the right of the origin and positive for sufficiently large $u$; by continuity, there is at least one positive zero. It follows that there is exactly one, $u_c$. Since $\Lambda'(u)=-\sqrt{\pi}H/(2G^{3/2})$, $\Lambda$ grows strictly up to $u_c$ and decreases strictly afterwards.

The two ends are not omitted:

$$
G(u)=bu+O(u^2),\quad \Lambda(u)\sim\sqrt{\frac{\pi}{b}}\sqrt u\to0\quad(u\downarrow0),
$$

$$
G(u)\sim e^u(u-1),\quad \Lambda(u)\sim\sqrt{\pi u}\,e^{-u/2}\to0\quad(u\to\infty).
$$

The maximum is, therefore, global and unique. The critical condition $H(u_c)=0$ and the definitions give

$$
\begin{aligned}
u_c&=0.8257171108208020, & x_c&=0.5556882037348046,\\
n_c&=e^{u_c}=2.283517713584405, & \lambda_c&=1.4859360074068902.
\end{aligned}
$$

To avoid ambiguity between variables, define the composition $\mathcal{L}(x)=\Lambda(u(x))$. At the critical point, $dx/du=x_c/u_c=1/\lambda_c$, and the chain rule gives

$$
\Lambda_{uu}(u_c)\simeq-1.0401105336\ne0,\qquad
\mathcal{L}_{xx}(x_c)=\lambda_c^2\Lambda_{uu}(u_c)\simeq-2.2965701097,
$$

$$
F_{\lambda_c,xx}(x_c)=\frac{\mathcal{L}_{xx}(x_c)}{\lambda_c}=\lambda_c\Lambda_{uu}(u_c)\simeq-1.5455376936.
$$

But the derivative of $F_{\lambda_c}(x(u))$ twice in $u$ is $\Lambda_{uu}(u_c)/\lambda_c\simeq-0.6999699371$, a different value. Also $H'(u_c)\simeq1.1213802316>0$. The maximum is quadratic and non-degenerate.

### Counting, stability and basins

Since $F_\lambda=1-\lambda/\Lambda(u)$ and $x(u)$ grows, we obtain:

| Parameter | Positive equilibria | Sign and evolution |
|---|---:|---|
| $0<\lambda<\lambda_c$ | two, $x_-<x_+$ | $F<0$ below $x_-$, $F>0$ between them, $F<0$ above $x_+$; $x_-$ unstable, $x_+$ stable |
| $\lambda=\lambda_c$ | one, $x_c$ | $F<0$ on both sides; semi-stable, attracts from the right and repels from the left |
| $\lambda>\lambda_c$ | none | $F<0$ for all $x>0$; all positive trajectories reach the boundary in finite time |

At simple points, $F_\lambda'(x_i)=\mathcal{L}'(x_i)/\lambda$: positive at the smaller root, negative at the larger. In the condition exactly equal to a positive root, the solution remains there. Arrival at the boundary in finite time occurs: for $0<\lambda<\lambda_c$, if $0<x_{\rm inicial}<x_-$; for $\lambda=\lambda_c$, if $0<x_{\rm inicial}<x_c$; and for $\lambda>\lambda_c$, for any finite $x_{\rm inicial}>0$. In the two cases below the threshold, between the unstable root and the stable root the solution grows to $x_+$, and above the stable root it decreases towards $x_+$; at the threshold, the solution at $x_c$ stays still and those started above tend towards $x_c$ in infinite time. The reference case $\lambda=1<\lambda_c$ has exactly the two roots of the previous table.

To verify the slopes, at an equilibrium with $u=\ln n_*$

$$
F_\lambda'(x)= -\frac1x+\frac{2}{\pi x}{u e^u\psi(1+e^u)}.
$$

At $\lambda=1$, $u=x$, and this reduces to $2\pi/[e^x\psi(1+e^x)]-1/x$. For $\lambda=0.5$, the roots are $x_-\simeq0.0703415202$ and $x_+\simeq8.4584518276$; for $\lambda=1.4$, $x_-\simeq0.3434213206$ and $x_+\simeq0.9390632675$. These examples confirm the classification, but do not replace the global proof.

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

Thus, $x=0$ is a singular boundary, not an equilibrium: the reduced equation $dx/d\tau=1-\lambda x/\ln n_*$ is undefined there, even if the volume rate is extended continuously.

Hence, for the trajectories that reach the boundary,

$$
T-\tau\sim\frac{\pi x^2}{2\lambda b},\qquad
x(\tau)\sim\sqrt{\frac{2\lambda b}{\pi}(T-\tau)}.
$$

The quadrature on the contraction stretch is $\Delta\tau=\int_{x_f}^{x_{\rm inicial}} L_*(s)/[\lambda s-L_*(s)]\,ds$, when $\lambda s>L_*(s)$ on the interval. Its improper version at $x_f=0$ is finite in the cases indicated. For $\lambda=1$ and $x_{\rm inicial}=0.1$, it gives $T/t_P\simeq0.07237702458$.

<div style="break-before: page;"></div>

### What the test does not prove

On varying the volume weight, the test shows that the count and the type of equilibria **change in the chosen family**. It does not, however, measure sensitivity to known physical errors; nor does it derive the law, validate the counts, establish a cosmological transition or prove collapse, remnant, formation or evolution of a real horizon. Particularly uncertain is the extrapolation to radii of the order of $\ell_P$. For a physical proposal, operational definitions of $n$ and of the degrees of freedom, treatment of integrality, correct identification of the horizon, independent origin of $N_{volume}$, dynamical law and work term are needed, as well as confrontation with observations and definition of the domain of validity.

## Checks and sources

The base documents are *Analysis in three parts, revised v3* and *Calculation in equations, revised v3*. The v4 analytical dynamics note was incorporated and expanded with the $\lambda$ test and the time integration above. Muse checked the critical values and the numerical quadrature and criticised the proposed wording: it pointed out the distinction between derivatives in $u$ and in $x$, strict convexity, the limits at the two ends and the distinction between extension and equilibrium at the boundary. The present version incorporates these corrections and makes the chain rule explicit. The values are rounded; the exact equalities and the approximations are identified.

Sources for the special identities: [NIST DLMF, Stirling](https://dlmf.nist.gov/5.11), [Euler product](https://dlmf.nist.gov/5.8.E2) and [digamma](https://dlmf.nist.gov/5.4.E14). For the horizon conventions, [Jacobson, Introductory Lectures on Black Hole Thermodynamics](https://www.physics.umd.edu/grt/taj/776b/lectures.pdf) and [Myung, Thermodynamics of Schwarzschild-de Sitter black hole](https://arxiv.org/abs/0712.3315). These sources ground identities and conventions; they do not validate the postulated dynamical model.
