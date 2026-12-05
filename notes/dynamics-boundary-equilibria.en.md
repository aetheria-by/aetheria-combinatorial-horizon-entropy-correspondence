> English translation of the Portuguese original: [dynamics-boundary-equilibria.md](dynamics-boundary-equilibria.md). The Portuguese text is authoritative.

# Combinatorial Correspondence between Horizon and Entropy: dynamics, boundary and equilibria

The exact inversion produces, in relation to the Stirling approximation, a structural difference: for the law examined and positive radii, there are **two exact equilibria**, one unstable and one stable; the approximate law, with $n_1$, has **a single equilibrium, stable**. The global count, proved below, does not rest only on numerical scans. All these results are conditional on the expressions chosen; they do not, however, constitute a prediction about the real Universe.

## Fields and results

The definitions are those of the base PDFs, *Analysis in three parts*, v3, p. 5, and *Calculation in equations*, v3, p. 2. With $x=R_H/\ell_P$, $\tau=t/t_P$, $t_P=\ell_P/c$, $A=\pi x^2$, $V=4\pi R_H^3/3$, and the counts printed in them, for **$x>0$**:

$$
\frac{dR_H}{dt}=c\left(1-\frac{x}{\ln n}\right),\qquad
\frac{dx}{d\tau}=F(x)=1-\frac{x}{\ln n}.
$$

The derivation divides the volume law by $4\pi R_H^2$; it is therefore not valid directly at $x=0$. The formula for $n_1$ is understood on the principal branch, including by limit at $A=0$. For the exact inversion, the physical branch $n_*(A)>1$ is used, unique for each $A>0$, on which $\ln\Gamma(n_*+1)=A$. This branch is unique because $\ln\Gamma(n+1)<0$ for $0<n<1$, while, for $n\geq1$, the function is strictly increasing. The extension of the factorial to non-integer values is mathematics; it does not demonstrate a physical count of states.

The calculations below use 70 internal digits and are rounded. $F'$ is the derivative **of the velocity field** with respect to $x$, on the $\tau$ scale, not the derivative of the auxiliary equation used to find the root.

| Law | Equilibrium $x$ | $A=\pi x^2$ | $n$ | $F'(x)$ | Stability |
|---|---:|---:|---:|---:|---|
| Approximate $n_1$ | 2.583362879643837 | 20.9662472251 | 13.2415932536 | -0.2034155869 | Stable |
| Exact $n_*$ | 0.165787751073324 | 0.0863484912 | 1.1803225529 | +3.9563847270 | Unstable |
| Exact $n_*$ | 2.442757744697504 | 18.7460888219 | 11.5047241273 | -0.1896509809 | Stable |

In the exact branch, the field is negative for $0<x<0.1657877511$, positive between the two points and negative above the larger. The smaller point is thus a separatrix: initial conditions strictly below it reach the boundary $x=0$ in finite time; those strictly above tend to the stable equilibrium. In the deterministic model, the initial condition that starts exactly at the unstable point remains there. For $n_1$, every positive initial condition tends, in forward evolution, to the single equilibrium, and not to zero.

## What happens as $x\to0^+$

Write $b=1-\gamma=0.422784335098\ldots$, with $\gamma$ the Euler constant. The expansion at $n_*=1+\delta$ uses $\psi(2)=b$ and $\psi'(2)=\zeta(2)-1$, obtained from the [special values of the digamma function](https://dlmf.nist.gov/5.4#E14). By inverting the series,

$$
n_*(A)=1+\frac{A}{b}-\frac{\zeta(2)-1}{2b^3}A^2+O(A^3),
$$

$$
\ln n_*(A)=\frac{A}{b}-\frac{\zeta(2)-\gamma}{2b^3}A^2+O(A^3).
$$

Therefore, on substituting $A=\pi x^2$,

$$
F_*(x)=1-\frac{b}{\pi x}-\frac{\zeta(2)-\gamma}{2b}x+O(x^3).
$$

The field tends to $-\infty$. For a trajectory of the lower basin, if $T$ denotes the dimensionless instant of arrival at the boundary,

$$
T-\tau\sim\frac{\pi}{2b}x^2,\qquad
x(\tau)\sim\sqrt{\frac{2b}{\pi}(T-\tau)}.
$$

This relation proves arrival in finite time **as the limit of the positive solution**, not as a physical continuation through the boundary. In the original formula, $n_*\to1$ and $N_{\rm volume}=4\pi x^3/\ln n_*$ is $0/0$ at $x=0$; the printed law is undefined there. Even so, $N_{\rm volume}\sim4b\,x\to0$ and $N_{\rm surface}=4\pi x^2\to0$. One may *additionally define* the law for $V$ by continuous extension of its rate, assigning it the value zero at the origin; keeping $V=0$ after arrival is a possible mathematical continuation. This extension does not follow from the original formula by direct substitution, nor does it remove the singularity of the $x$ field.

In contrast, $n_1=e+A+O(A^2)$, $\ln n_1=1+A/e+O(A^2)$ and

$$
F_1(x)=1-x+\frac{\pi}{e}x^3+O(x^5)\longrightarrow1.
$$

The approximate field therefore points out of the boundary. Also in the volume law, $x=0$ is a degenerate point in the passage to $F_1$: in that passage, a factor $x^2$ was cancelled. By chosen extension, the value $F_1(0)=1$ is assigned to the reduced field.

The difference is born from using Stirling outside the asymptotic regime. Only $n\ln n-n=A$ is solved by $n_1$: as $A\to0^+$, this branch tends to $e$. The exact inversion of the gamma, by contrast, tends to 1. For this reason, the denominator $\ln n$ tends to 1 in the first case and, in the second, to zero proportionally to $x^2$. Take, for example, the approximate equilibrium: the residue $\ln\Gamma(n_1+1)-A$ is approximately 2.21691208, or 10.57% of $A$; at this scale, it is not negligible. At very large areas, the approximation improves relatively, as already discussed in the PDFs.

## Why the global count is exact

**Approximation.** The equilibrium $F_1=0$ is equivalent to the equation $(x-1)e^x=\pi x^2$, and necessarily $x>1$. For $h(x)=(x-1)e^x/(\pi x^2)$,

$$
\frac{d}{dx}\ln h(x)=\frac{x^2-2x+2}{x(x-1)}>0\quad(x>1).
$$

$h$ grows from zero to infinity; there is therefore a single positive root.

**Exact inversion.** For $x>0$, $F_*=0$ is equivalent to

$$
Q(x)=\ln\Gamma(1+e^x)-\pi x^2=0.
$$

Moreover, the sign of $F_*$ is opposite to that of $Q$, since $\ln\Gamma(n+1)$ grows for $n>1$. The auxiliary root $Q(0)=0$ is **not** an equilibrium of $F_*$: at this boundary, the field is undefined.

From the [Euler product for the gamma function](https://dlmf.nist.gov/5.8#E2), for $z=e^x\geq1$,

$$
Q'''(x)=z\left[-\gamma+\sum_{k=1}^{\infty}\left(\frac1k-\frac{k(k-z)}{(k+z)^3}\right)\right].
$$

On compact sets, term-by-term differentiation is permitted: the terms and their derivatives up to third order are uniformly $O(k^{-2})$. Each term of the sum is positive: for $k<z$ this is immediate; for $k\geq z$, $(k+z)^3>k^2(k-z)$. The $k=1$ term is at least 1. Thus, $Q'''(x)\geq(1-\gamma)e^x>0$ for $x\geq0$.

It matters to keep the two parts of each term **combined**: separately, both series diverge. The estimate uses $z\geq1$; for $x<0$, the same positivity is not asserted.

We have $Q(0)=0$, $Q'(0)=1-\gamma>0$, $Q(1)<0$ and $Q(x)\to+\infty$. To establish $Q(1)<0$, it suffices to observe that $3<1+e<4$, that $\ln\Gamma$ is convex and that $\ln\Gamma(3)=\ln2<\ln6=\ln\Gamma(4)<\pi$. There is therefore at least one root in $(0.1)$ and another in $(1,\infty)$. If there were three distinct positive roots, they, together with $Q(0)=0$, would give four zeros; by Rolle's theorem, applied three times, $Q'''=0$ would be required at some point — a contradiction. There are therefore **exactly two positive roots**. The table gives their position and the sign of $F'$.

To reproduce the slopes of the exact law, take any root $x_i>0$:

$$
F_*'(x_i)=\frac{2}{\pi}{e^{x_i}\psi(1+e^{x_i})}-\frac1{x_i}.
$$

## Comparison with Muse

Independently, Muse confirmed the values of the two exact roots, the uniqueness for $n_1$, the singularity at the boundary and arrival in finite time through the lower basin. In its critique of the proof sent to it, it identified no sign error; it did point out two essential conditions: justifying differentiation on compact sets and not separating the series into divergent sums. Both are made explicit above. Muse also stressed that the bound for $Q'''$ holds in the necessary domain, $x\geq0$, not for all real $x$. Before this proof, the count for $n_*$ had been presented only as numerical over the interval examined. Neither Muse's analysis nor the present one identifies the fixed points as physical remnants.

## Suggested text for revision of the dynamics section

> Keeping the volume law and the counts defined here, for positive radii the dimensionless evolution is $dx/d\tau=1-x/\ln n$, with $x=R_H/\ell_P$ and $\tau=t/t_P$. If $n=n_1=A/W_0(A/e)$, there is a single positive fixed point, stable, at $x\simeq2.58336$. If the same form of law is parametrised by the exact inversion $\ln\Gamma(n_*+1)=A$, on the branch $n_*>1$, there are exactly two positive fixed points: $x\simeq0.16579$, unstable, and $x\simeq2.44276$, stable. The first separates the positive initial conditions which, by mathematical extrapolation, reach $x=0$ in finite time from those which tend to the stable point. The original expression is undefined at the boundary and its continuation requires an additional hypothesis. The $n_1$ approximation is not uniformly valid near $A=0$ and, in that region, produces a different dynamics. These results depend on the postulated law and counts, whose validity at the Planck scale has not been established; they do not demonstrate collapse, a remnant, or the evolution of a real physical horizon.
