# Correspondência combinatória entre horizonte e entropia: dinâmica, fronteira e equilíbrios

A inversão exata produz, em relação à aproximação de Stirling, uma diferença estrutural: para a lei examinada e raios positivos, há **dois equilíbrios exatos**, um instável e outro estável; já a lei aproximada, com $n_1$, tem **um único equilíbrio, estável**. A contagem global, demonstrada abaixo, não se apoia apenas em varreduras numéricas. Todos estes resultados são condicionais às expressões escolhidas; não constituem, porém, previsão sobre o Universo real.

## Campos e resultados

As definições são as dos PDFs-base, *Análise em três partes*, v3, p. 5, e *Cálculo em equações*, v3, p. 2. Com $x=R_H/\ell_P$, $\tau=t/t_P$, $t_P=\ell_P/c$, $A=\pi x^2$, $V=4\pi R_H^3/3$, e as contagens neles impressas, para **$x>0$**:

$$
\frac{dR_H}{dt}=c\left(1-\frac{x}{\ln n}\right),\qquad
\frac{dx}{d\tau}=F(x)=1-\frac{x}{\ln n}.
$$

A derivação divide a lei de volume por $4\pi R_H^2$; portanto, não é válida diretamente em $x=0$. A fórmula para $n_1$ é entendida no ramo principal, inclusive por limite em $A=0$. Para a inversão exata, usa-se o ramo físico $n_*(A)>1$, único para cada $A>0$, no qual $\ln\Gamma(n_*+1)=A$. Esse ramo é único porque $\ln\Gamma(n+1)<0$ para $0<n<1$, enquanto, em $n\geq1$, a função é estritamente crescente. Matemática é a extensão do fatorial a valores não inteiros; ela não demonstra uma contagem física de estados.

Os cálculos abaixo usam 70 dígitos internos e são arredondados. $F'$ é a derivada **do campo de velocidades** em relação a $x$, na escala $\tau$, não a derivada da equação auxiliar usada para encontrar a raiz.

| Lei | Equilíbrio $x$ | $A=\pi x^2$ | $n$ | $F'(x)$ | Estabilidade |
|---|---:|---:|---:|---:|---|
| Aproximada $n_1$ | 2,583362879643837 | 20,9662472251 | 13,2415932536 | -0,2034155869 | Estável |
| Exata $n_*$ | 0,165787751073324 | 0,0863484912 | 1,1803225529 | +3,9563847270 | Instável |
| Exata $n_*$ | 2,442757744697504 | 18,7460888219 | 11,5047241273 | -0,1896509809 | Estável |

No ramo exato, o campo é negativo para $0<x<0,1657877511$, positivo entre os dois pontos e negativo acima do maior. Separatriz é, assim, o ponto menor: as condições iniciais estritamente abaixo dele alcançam a borda $x=0$ em tempo finito; as estritamente acima tendem ao equilíbrio estável. No modelo determinístico, a condição inicial que começa exatamente no ponto instável permanece nele. Para $n_1$, toda condição inicial positiva tende, na evolução para a frente, ao único equilíbrio, e não a zero.

## O que ocorre quando $x\to0^+$

Escreva $b=1-\gamma=0,422784335098\ldots$, com $\gamma$ a constante de Euler. A expansão em $n_*=1+\delta$ usa $\psi(2)=b$ e $\psi'(2)=\zeta(2)-1$, obtidos dos [valores especiais da função digama](https://dlmf.nist.gov/5.4#E14). Pela inversão da série,

$$
n_*(A)=1+\frac{A}{b}-\frac{\zeta(2)-1}{2b^3}A^2+O(A^3),
$$

$$
\ln n_*(A)=\frac{A}{b}-\frac{\zeta(2)-\gamma}{2b^3}A^2+O(A^3).
$$

Portanto, ao substituir $A=\pi x^2$,

$$
F_*(x)=1-\frac{b}{\pi x}-\frac{\zeta(2)-\gamma}{2b}x+O(x^3).
$$

O campo tende a $-\infty$. Para uma trajetória da bacia inferior, se $T$ denota o instante adimensional de chegada à borda,

$$
T-\tau\sim\frac{\pi}{2b}x^2,\qquad
x(\tau)\sim\sqrt{\frac{2b}{\pi}(T-\tau)}.
$$

Essa relação prova a chegada em tempo finito **como limite da solução positiva**, não como continuação física através da borda. Na fórmula original, $n_*\to1$ e $N_{\rm volume}=4\pi x^3/\ln n_*$ é $0/0$ em $x=0$; indefinida, ali, está a lei impressa. Ainda assim, $N_{\rm volume}\sim4b\,x\to0$ e $N_{\rm surface}=4\pi x^2\to0$. Pode-se *definir adicionalmente* a lei para $V$ por extensão contínua de sua taxa, atribuindo-lhe valor zero na origem; manter $V=0$ após a chegada é uma continuação matemática possível. Essa extensão não decorre da fórmula original por substituição direta, nem ela remove a singularidade do campo de $x$.

Em contraste, $n_1=e+A+O(A^2)$, $\ln n_1=1+A/e+O(A^2)$ e

$$
F_1(x)=1-x+\frac{\pi}{e}x^3+O(x^5)\longrightarrow1.
$$

Para fora da borda aponta, pois, o campo aproximado. Também na lei de volume, $x=0$ é ponto degenerado na passagem para $F_1$: nessa passagem, um fator $x^2$ foi cancelado. Por extensão escolhida, atribui-se ao campo reduzido o valor $F_1(0)=1$.

Do uso de Stirling fora do regime assintótico nasce a diferença. Apenas $n\ln n-n=A$ resolve $n_1$: quando $A\to0^+$, esse ramo tende a $e$. Já a inversão exata da gama tende a 1. Por isso, o denominador $\ln n$ tende a 1 no primeiro caso e, no segundo, a zero proporcionalmente a $x^2$. Tome-se, por exemplo, o equilíbrio aproximado: o resíduo $\ln\Gamma(n_1+1)-A$ é aproximadamente 2,21691208, ou 10,57% de $A$; nessa escala, desprezível não é. Em áreas muito grandes, a aproximação melhora relativamente, como já discutido nos PDFs.

## Por que a contagem global é exata

**Aproximação.** O equilíbrio $F_1=0$ equivale à equação $(x-1)e^x=\pi x^2$, e necessariamente $x>1$. Para $h(x)=(x-1)e^x/(\pi x^2)$,

$$
\frac{d}{dx}\ln h(x)=\frac{x^2-2x+2}{x(x-1)}>0\quad(x>1).
$$

De zero a infinito cresce $h$; existe, portanto, uma única raiz positiva.

**Inversão exata.** Para $x>0$, $F_*=0$ equivale a

$$
Q(x)=\ln\Gamma(1+e^x)-\pi x^2=0.
$$

Além disso, o sinal de $F_*$ é oposto ao de $Q$, pois $\ln\Gamma(n+1)$ cresce para $n>1$. A raiz auxiliar $Q(0)=0$ **não** é equilíbrio de $F_*$: nessa borda, o campo está indefinido.

A partir do [produto de Euler para a função gama](https://dlmf.nist.gov/5.8#E2), para $z=e^x\geq1$,

$$
Q'''(x)=z\left[-\gamma+\sum_{k=1}^{\infty}\left(\frac1k-\frac{k(k-z)}{(k+z)^3}\right)\right].
$$

Em compactos, a diferenciação termo a termo é permitida: os termos e suas derivadas até a terceira ordem são uniformemente $O(k^{-2})$. Cada parcela da soma é positiva: para $k<z$ isso é imediato; para $k\geq z$, $(k+z)^3>k^2(k-z)$. A parcela $k=1$ é no mínimo 1. Assim, $Q'''(x)\geq(1-\gamma)e^x>0$ em $x\geq0$.

Importa manter **combinadas** as duas parcelas de cada termo: separadamente, ambas as séries divergem. A estimativa usa $z\geq1$; para $x<0$, a mesma positividade não se afirma.

Temos $Q(0)=0$, $Q'(0)=1-\gamma>0$, $Q(1)<0$ e $Q(x)\to+\infty$. Para estabelecer $Q(1)<0$, basta observar que $3<1+e<4$, que $\ln\Gamma$ é convexa e que $\ln\Gamma(3)=\ln2<\ln6=\ln\Gamma(4)<\pi$. Há, portanto, pelo menos uma raiz em $(0,1)$ e outra em $(1,\infty)$. Se houvesse três raízes positivas distintas, elas, junto com $Q(0)=0$, dariam quatro zeros; pelo teorema de Rolle, aplicado três vezes, $Q'''=0$ seria exigido em algum ponto — contradição. Existem, pois, **exatamente duas raízes positivas**. A tabela dá sua posição e o sinal de $F'$.

Para reproduzir as inclinações da lei exata, tome-se qualquer raiz $x_i>0$:

$$
F_*'(x_i)=\frac{2}{\pi}{e^{x_i}\psi(1+e^{x_i})}-\frac1{x_i}.
$$

## Comparação com Muse

De forma independente, Muse confirmou os valores das duas raízes exatas, a unicidade para $n_1$, a singularidade na fronteira e a chegada em tempo finito pela bacia inferior. Na crítica à prova que lhe foi enviada, não identificou erro de sinal; apontou, sim, duas condições essenciais: justificar a diferenciação em compactos e não separar a série em somas divergentes. Ambas estão explicitadas acima. Muse ressaltou ainda que a cota para $Q'''$ vale no domínio necessário, $x\geq0$, não para todo $x$ real. Antes dessa prova, havia sido apresentada apenas como numérica no intervalo examinado a contagem para $n_*$. Nem a análise de Muse nem a presente identificam os pontos fixos como remanescentes físicos.

## Texto sugerido para revisão da seção dinâmica

> Mantendo a lei de volume e as contagens aqui definidas, para raios positivos a evolução adimensional é $dx/d\tau=1-x/\ln n$, com $x=R_H/\ell_P$ e $\tau=t/t_P$. Se $n=n_1=A/W_0(A/e)$, há um único ponto fixo positivo, estável, em $x\simeq2,58336$. Se a mesma forma de lei for parametrizada pela inversão exata $\ln\Gamma(n_*+1)=A$, no ramo $n_*>1$, há exatamente dois pontos fixos positivos: $x\simeq0,16579$, instável, e $x\simeq2,44276$, estável. O primeiro separa as condições iniciais positivas que, por extrapolação matemática, chegam a $x=0$ em tempo finito daquelas que tendem ao ponto estável. A expressão original é indefinida na borda e sua continuação exige hipótese adicional. A aproximação $n_1$ não é válida uniformemente perto de $A=0$ e, nessa região, produz uma dinâmica diferente. Estes resultados dependem da lei e das contagens postuladas, cuja validade na escala de Planck não foi estabelecida; não demonstram colapso, remanescente ou evolução de um horizonte físico real.
