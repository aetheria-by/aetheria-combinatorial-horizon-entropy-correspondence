> Traducció al català de [dynamics-boundary-equilibria.md](dynamics-boundary-equilibria.md). L'original en portuguès és l'autoritzat.

# Correspondència combinatòria entre horitzó i entropia: dinàmica, frontera i equilibris

La inversió exacta produeix, en relació amb l'aproximació de Stirling, una diferència estructural: per a la llei examinada i radis positius, hi ha **dos equilibris exactes**, un d'inestable i un altre d'estable; en canvi, la llei aproximada, amb $n_1$, té **un únic equilibri, estable**. El recompte global, demostrat a continuació, no es recolza només en escombrades numèriques. Tots aquests resultats són condicionals a les expressions escollides; no constitueixen, però, cap predicció sobre l'Univers real.

## Camps i resultats

Les definicions són les dels PDF base, *Anàlisi en tres parts*, v3, p. 5, i *Càlcul en equacions*, v3, p. 2. Amb $x=R_H/\ell_P$, $\tau=t/t_P$, $t_P=\ell_P/c$, $A=\pi x^2$, $V=4\pi R_H^3/3$, i els recomptes que hi són impresos, per a **$x>0$**:

$$
\frac{dR_H}{dt}=c\left(1-\frac{x}{\ln n}\right),\qquad
\frac{dx}{d\tau}=F(x)=1-\frac{x}{\ln n}.
$$

La derivació divideix la llei de volum per $4\pi R_H^2$; per tant, no és vàlida directament en $x=0$. La fórmula per a $n_1$ s'entén en la branca principal, fins i tot per límit en $A=0$. Per a la inversió exacta, s'usa la branca física $n_*(A)>1$, única per a cada $A>0$, en la qual $\ln\Gamma(n_*+1)=A$. Aquesta branca és única perquè $\ln\Gamma(n+1)<0$ per a $0<n<1$, mentre que, en $n\geq1$, la funció és estrictament creixent. Matemàtica és l'extensió del factorial a valors no enters; no demostra un recompte físic d'estats.

Els càlculs següents usen 70 dígits interns i són arrodonits. $F'$ és la derivada **del camp de velocitats** en relació amb $x$, en l'escala $\tau$, no la derivada de l'equació auxiliar usada per trobar l'arrel.

| Llei | Equilibri $x$ | $A=\pi x^2$ | $n$ | $F'(x)$ | Estabilitat |
|---|---:|---:|---:|---:|---|
| Aproximada $n_1$ | 2,583362879643837 | 20,9662472251 | 13,2415932536 | -0,2034155869 | Estable |
| Exacta $n_*$ | 0,165787751073324 | 0,0863484912 | 1,1803225529 | +3,9563847270 | Inestable |
| Exacta $n_*$ | 2,442757744697504 | 18,7460888219 | 11,5047241273 | -0,1896509809 | Estable |

En la branca exacta, el camp és negatiu per a $0<x<0,1657877511$, positiu entre els dos punts i negatiu per sobre del més gran. Separatriu és, doncs, el punt menor: les condicions inicials estrictament per sota d'ell arriben a la vora $x=0$ en temps finit; les estrictament per sobre tendeixen a l'equilibri estable. En el model determinista, la condició inicial que comença exactament en el punt inestable hi roman. Per a $n_1$, tota condició inicial positiva tendeix, en l'evolució cap endavant, a l'únic equilibri, i no a zero.

## Què passa quan $x\to0^+$

Escriviu $b=1-\gamma=0,422784335098\ldots$, amb $\gamma$ la constant d'Euler. L'expansió en $n_*=1+\delta$ usa $\psi(2)=b$ i $\psi'(2)=\zeta(2)-1$, obtinguts dels [valors especials de la funció digamma](https://dlmf.nist.gov/5.4#E14). Per la inversió de la sèrie,

$$
n_*(A)=1+\frac{A}{b}-\frac{\zeta(2)-1}{2b^3}A^2+O(A^3),
$$

$$
\ln n_*(A)=\frac{A}{b}-\frac{\zeta(2)-\gamma}{2b^3}A^2+O(A^3).
$$

Per tant, en substituir $A=\pi x^2$,

$$
F_*(x)=1-\frac{b}{\pi x}-\frac{\zeta(2)-\gamma}{2b}x+O(x^3).
$$

El camp tendeix a $-\infty$. Per a una trajectòria de la conca inferior, si $T$ denota l'instant adimensional d'arribada a la vora,

$$
T-\tau\sim\frac{\pi}{2b}x^2,\qquad
x(\tau)\sim\sqrt{\frac{2b}{\pi}(T-\tau)}.
$$

Aquesta relació prova l'arribada en temps finit **com a límit de la solució positiva**, no com a continuació física a través de la vora. En la fórmula original, $n_*\to1$ i $N_{\rm volume}=4\pi x^3/\ln n_*$ és $0/0$ en $x=0$; indefinida, allà, és la llei impresa. Tot i així, $N_{\rm volume}\sim4b\,x\to0$ i $N_{\rm surface}=4\pi x^2\to0$. Es pot *definir addicionalment* la llei per a $V$ per extensió contínua de la seva taxa, atribuint-li el valor zero a l'origen; mantenir $V=0$ després de l'arribada és una continuació matemàtica possible. Aquesta extensió no es deriva de la fórmula original per substitució directa, ni elimina la singularitat del camp de $x$.

En contrast, $n_1=e+A+O(A^2)$, $\ln n_1=1+A/e+O(A^2)$ i

$$
F_1(x)=1-x+\frac{\pi}{e}x^3+O(x^5)\longrightarrow1.
$$

Cap a fora de la vora apunta, doncs, el camp aproximat. També en la llei de volum, $x=0$ és punt degenerat en el pas cap a $F_1$: en aquest pas, un factor $x^2$ va ser cancel·lat. Per extensió escollida, s'atribueix al camp reduït el valor $F_1(0)=1$.

De l'ús de Stirling fora del règim asimptòtic neix la diferència. Només $n\ln n-n=A$ resol $n_1$: quan $A\to0^+$, aquesta branca tendeix a $e$. En canvi, la inversió exacta de la gamma tendeix a 1. Per això, el denominador $\ln n$ tendeix a 1 en el primer cas i, en el segon, a zero proporcionalment a $x^2$. Preneu, per exemple, l'equilibri aproximat: el residu $\ln\Gamma(n_1+1)-A$ és aproximadament 2,21691208, o el 10,57% de $A$; en aquesta escala, menyspreable no és. En àrees molt grans, l'aproximació millora relativament, com ja s'ha discutit als PDF.

## Per què el recompte global és exacte

**Aproximació.** L'equilibri $F_1=0$ equival a l'equació $(x-1)e^x=\pi x^2$, i necessàriament $x>1$. Per a $h(x)=(x-1)e^x/(\pi x^2)$,

$$
\frac{d}{dx}\ln h(x)=\frac{x^2-2x+2}{x(x-1)}>0\quad(x>1).
$$

De zero a infinit creix $h$; hi ha, per tant, una única arrel positiva.

**Inversió exacta.** Per a $x>0$, $F_*=0$ equival a

$$
Q(x)=\ln\Gamma(1+e^x)-\pi x^2=0.
$$

A més, el signe de $F_*$ és oposat al de $Q$, ja que $\ln\Gamma(n+1)$ creix per a $n>1$. L'arrel auxiliar $Q(0)=0$ **no** és equilibri de $F_*$: en aquesta vora, el camp està indefinit.

A partir del [producte d'Euler per a la funció gamma](https://dlmf.nist.gov/5.8#E2), per a $z=e^x\geq1$,

$$
Q'''(x)=z\left[-\gamma+\sum_{k=1}^{\infty}\left(\frac1k-\frac{k(k-z)}{(k+z)^3}\right)\right].
$$

En compactes, la diferenciació terme a terme és permesa: els termes i les seves derivades fins a la tercera ordre són uniformement $O(k^{-2})$. Cada parcel·la de la suma és positiva: per a $k<z$ això és immediat; per a $k\geq z$, $(k+z)^3>k^2(k-z)$. La parcel·la $k=1$ és com a mínim 1. Així, $Q'''(x)\geq(1-\gamma)e^x>0$ en $x\geq0$.

Cal mantenir **combinades** les dues parcel·les de cada terme: per separat, ambdues sèries divergeixen. L'estimació usa $z\geq1$; per a $x<0$, la mateixa positivitat no s'afirma.

Tenim $Q(0)=0$, $Q'(0)=1-\gamma>0$, $Q(1)<0$ i $Q(x)\to+\infty$. Per establir $Q(1)<0$, n'hi ha prou amb observar que $3<1+e<4$, que $\ln\Gamma$ és convexa i que $\ln\Gamma(3)=\ln2<\ln6=\ln\Gamma(4)<\pi$. Hi ha, per tant, almenys una arrel en $(0,1)$ i una altra en $(1,\infty)$. Si hi hagués tres arrels positives distintes, elles, juntament amb $Q(0)=0$, donarien quatre zeros; pel teorema de Rolle, aplicat tres vegades, $Q'''=0$ seria exigit en algun punt — contradicció. Hi ha, doncs, **exactament dues arrels positives**. La taula dóna la seva posició i el signe de $F'$.

Per reproduir les inclinacions de la llei exacta, preneu qualsevol arrel $x_i>0$:

$$
F_*'(x_i)=\frac{2}{\pi}{e^{x_i}\psi(1+e^{x_i})}-\frac1{x_i}.
$$

## Comparació amb Muse

De forma independent, Muse va confirmar els valors de les dues arrels exactes, la unicitat per a $n_1$, la singularitat a la frontera i l'arribada en temps finit per la conca inferior. En la crítica a la prova que li va ser enviada, no va identificar cap error de signe; va assenyalar, sí, dues condicions essencials: justificar la diferenciació en compactes i no separar la sèrie en sumes divergents. Ambdues estan explicitades a dalt. Muse va ressaltar encara que la cota per a $Q'''$ val en el domini necessari, $x\geq0$, no per a tot $x$ real. Abans d'aquesta prova, el recompte per a $n_*$ només s'havia presentat com a numèric en l'interval examinat. Ni l'anàlisi de Muse ni la present identifiquen els punts fixos com a romanents físics.

## Text suggerit per a la revisió de la secció dinàmica

> Mantenint la llei de volum i els recomptes aquí definits, per a radis positius l'evolució adimensional és $dx/d\tau=1-x/\ln n$, amb $x=R_H/\ell_P$ i $\tau=t/t_P$. Si $n=n_1=A/W_0(A/e)$, hi ha un únic punt fix positiu, estable, en $x\simeq2,58336$. Si la mateixa forma de llei es parametritza per la inversió exacta $\ln\Gamma(n_*+1)=A$, en la branca $n_*>1$, hi ha exactament dos punts fixos positius: $x\simeq0,16579$, inestable, i $x\simeq2,44276$, estable. El primer separa les condicions inicials positives que, per extrapolació matemàtica, arriben a $x=0$ en temps finit d'aquelles que tendeixen al punt estable. L'expressió original és indefinida a la vora i la seva continuació exigeix una hipòtesi addicional. L'aproximació $n_1$ no és vàlida uniformement prop de $A=0$ i, en aquesta regió, produeix una dinàmica diferent. Aquests resultats depenen de la llei i dels recomptes postulats, la validesa dels quals a l'escala de Planck no s'ha establert; no demostren col·lapse, romanent o evolució d'un horitzó físic real.
