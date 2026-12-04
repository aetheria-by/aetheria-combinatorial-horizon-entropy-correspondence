# Correspondência combinatória entre horizonte e entropia: cálculo em equações, revisão 4

**Derivação matemática completa:** fórmulas, valores, provas de unicidade e estabilidade, quadraturas de tempo e teste $\lambda$.

## Mapa de equações e resultados

Para $x=R_H/\ell_P>0$, $\tau=t/t_P$ e $A=\pi x^2$:

$$
n_0=\frac{A}{W_0(A)},\qquad n_1=\frac{A}{W_0(A/e)},\qquad
\ln\Gamma(n_*+1)=A,\quad n_*>1.
$$

$$
\frac{dx}{d\tau}=1-\frac{x}{\ln n},\qquad
\frac{dx}{d\tau}=1-\lambda\frac{x}{\ln n_*}\quad(\lambda>0).
$$

A primeira é a lei original; a segunda, uma família de teste, não uma dinâmica física derivada. No ramo $n_1$, o equilíbrio positivo é estável: $x\simeq2,5833628796$. Para $n_*$ e $\lambda=1$, há dois equilíbrios: um instável, $x_-\simeq0,1657877511$, e estável, $x_+\simeq2,4427577447$. Na família exata, a coalescência ocorre em $x_c\simeq0,5556882037$ e $\lambda_c\simeq1,4859360074$. O corpo a seguir apresenta, sem omitir hipóteses, as contas de entropia e termodinâmica, as quadraturas, as provas globais, a fronteira e os testes numéricos.

## Parte 1. Área, entropia e inversões

### Definições e hipóteses

Sejam $c$ a velocidade da luz, $G_N$ a constante gravitacional, $\hbar$ a constante de Planck reduzida e $k_B$ a constante de Boltzmann. A letra $G_N$ distingue a constante gravitacional da função auxiliar $G(u)$ introduzida mais adiante. Com $R_H>0$:

$$
\ell_P^2=\frac{\hbar G_N}{c^3},\quad t_P=\frac{\ell_P}{c},\quad A_H=4\pi R_H^2,\quad A\equiv\frac{A_H}{4\ell_P^2}=\pi\frac{R_H^2}{\ell_P^2}=\frac{S_{BH}}{k_B}.
$$

Como hipótese estatística, toma-se $\Omega=\Gamma(n+1)$ e $S_{fat}/k_B=\ln\Omega=\ln\Gamma(n+1)$; não se trata de uma regra de contagem derivada. Se $n$ não for inteiro, a função gama é a continuação matemática do fatorial, não um número de estados inteiros que se tenha automaticamente. Problemas distintos resolvem $n_0$, $n_1$ e $n_*$ abaixo. Principal ramo real de Lambert é $W_0$, com $W_0(z)e^{W_0(z)}=z$.

Para $n\to\infty$, a [expansão de Stirling](https://dlmf.nist.gov/5.11.E1) dá

$$
\ln\Gamma(n+1)=n\ln n-n+\tfrac12\ln(2\pi n)+\frac1{12n}-\frac1{360n^3}+\cdots.
$$

### Três inversões, três significados

**Primeira aproximação, omissão de $-n$.** Resolver $n\ln n=A$ por $y=\ln n$ dá $ye^y=A$, portanto

$$
n_0=\frac{A}{W_0(A)},\qquad \ln n_0=W_0(A),\qquad
\ln\Gamma(n_0+1)\simeq A-n_0+\tfrac12\ln(2\pi n_0).
$$

Dominante é o déficit relativo $[A-\ln\Gamma(n_0+1)]/A\simeq1/W_0(A)$. Ademais, valem $dn_0/dA=1/(1+\ln n_0)$ e $d(S_{fat}/k_B)/dA=\psi(n_0+1)/(1+\ln n_0)\sim W_0(A)/(1+W_0(A))$.

**Segunda aproximação, retenção de $-n$.** Resolver $n(\ln n-1)=A$, pondo $y=\ln n-1$, dá $ye^y=A/e$. Assim,

$$
n_1=\frac{A}{W_0(A/e)},\qquad \ln n_1=1+W_0(A/e),\qquad \frac{dn_1}{dA}=\frac{1}{\ln n_1}.
$$

Por continuidade se define o limite $n_1(0)=e$; na substituição direta, a fórmula com $A/W_0(A/e)$ resulta em $0/0$. Como $\psi=d\ln\Gamma/dn$,

$$
\frac{d(S_{fat}/k_B)}{dA}=\frac{\psi(n_1+1)}{\ln n_1}
=1+\frac{1}{2n_1\ln n_1}-\frac{1}{12n_1^2\ln n_1}+\cdots.
$$
No mesmo ramo, $\ln\Gamma(n_1+1)-A=\tfrac12\ln(2\pi n_1)+1/(12n_1)+\cdots$ não é zero. O antigo valor $0,99636761$ misturava o coeficiente $W/(1+W)$ do ramo $n_0$ com $W_0(A/e)$ do ramo $n_1$; não é o coeficiente derivado de $n_1$.

**Igualdade exata.** Escolhemos $n_*(A)>1$ como a única solução de

$$
\ln\Gamma(n_*+1)=A,\qquad A>0.
$$

Única é a solução: para $n\geq1$, cresce estritamente $\ln\Gamma(n+1)$, pois $\psi(n+1)\geq\psi(2)=1-\gamma>0$. Já para $0<n<1$, negativo é seu logaritmo, pela estrita convexidade de $\ln\Gamma$ entre $\Gamma(1)=\Gamma(2)=1$. Quando $A\downarrow0$, o ramo exato satisfaz $n_*\to1$. Sua derivada satisfaz $dn_*/dA=1/\psi(n_*+1)$; por construção, $d(S_{fat}/k_B)/dA=1$.

Em $A$ enorme, uma correção de primeira ordem ao redor de $n_1$ é

$$
n_*\simeq n_1-\frac{\tfrac12\ln(2\pi n_1)}{\ln n_1}.
$$

Estimativa é a fórmula corrigida; somente a definição pela gama zera exatamente o resíduo.

### Verificação numérica da calibração

Para o exemplo hipotético $A=10^{122}$, com arredondamento:

| Quantidade | Valor | Interpretação |
|---|---:|---|
| $W_0(A)$ | $275,297528909158$ | ramo $n_0$ |
| $n_0$ | $3,63243362177\times10^{119}$ | omite $-n$ |
| $\ln\Gamma(n_0+1)$ | $9,96367566\times10^{121}$ | déficit relativo $\simeq0,363243362\%$ |
| $W_0(A/e)$ | $274,301154737577$ | ramo $n_1$ |
| $n_1$ | $3,64562810885\times10^{119}$ | retém $-n$ |
| $\ln\Gamma(n_1+1)-A$ | $138,569515902$ | resíduo relativo $1,385695159\times10^{-120}$ |
| $n_*-n_1$ | $\simeq-0,50333794$ | correção de primeira ordem |
| primeiro corretivo de $d(S_{fat}/k_B)/dA$ | $4,981838\times10^{-123}$ | no ramo $n_1$ |

Cerca de $1,38\times10^{-120}$ é a diferença relativa entre $n_*$ e $n_1$. Derivação independente de $n$, de $\Omega$ ou dos microestados, a precisão numérica da parametrização não fornece.

## Parte 2. Termodinâmica, qual horizonte?

Dos arquivos-base, as expressões formais são

$$
E_H=\frac{c^4R_H}{2G_N},\quad S_{BH}=\frac{k_B\pi R_H^2c^3}{\hbar G_N},\quad V_H=\frac{4\pi R_H^3}{3},\quad dE_H=\frac{c^4}{2G_N}dR_H.
$$

**Schwarzschild.** Para um buraco negro neutro e não rotativo, $R_H=R_S$ e $T_H=\hbar c/(4\pi k_B R_H)$. Daí $T_HdS_{BH}=c^4dR_H/(2G_N)=dE_H$ e $E_H-T_HS_{BH}=E_H/2$, não zero. Sem o termo de pressão da versão antiga, fecha a primeira lei padrão nessas variáveis. Daí não se deduz $w=1/3$. Ver [notas de Jacobson sobre termodinâmica de buracos negros](https://www.physics.umd.edu/grt/taj/776b/lectures.pdf).

**de Sitter.** Para o horizonte cosmológico de de Sitter puro, adota-se $T_{GH}=\hbar c/(2\pi k_BR_H)$, com a normalização correspondente. Então $T_{GH}dS_{BH}=2dE_H$. Se, adicionalmente, se impõe a convenção formal $dE_H=T_{GH}dS_{BH}-P_{caminho}dV_H$ ao longo da família parametrizada por $R_H$,

$$
P_{caminho}=\frac{c^4}{8\pi G_NR_H^2},\qquad
\rho_H=\frac{E_H}{V_H}=\frac{3c^4}{8\pi G_NR_H^2},\qquad
\frac{P_{caminho}}{\rho_H}=\frac13.
$$

Essa pressão é formal e depende da energia, da temperatura, do volume e da convenção adotados; não é uma pressão local física estabelecida, nem demonstra radiação ou uma equação de estado. Para o conteúdo de vácuo de de Sitter, $p_{dS}=-\rho_H$ e $w=-1$, entendendo-se $\rho_H$ como densidade de energia. Sutilezas de normalização e energia há em horizontes cosmológicos; veja a discussão de [Myung](https://arxiv.org/abs/0712.3315). As duas identificações de horizonte não devem ser misturadas.

## Parte 3. Contagens e evolução temporal

### Das contagens à equação reduzida

As expressões postuladas nos documentos-base são

$$
N_{surface}=\frac{4\pi R_H^2}{\ell_P^2}=4\pi x^2,\qquad
N_{volume}=\frac{3V_H}{\ell_P^3\ln n}=\frac{4\pi x^3}{\ln n},\qquad x=\frac{R_H}{\ell_P}.
$$

Consequentemente, $N_{volume}/N_{surface}=x/\ln n$. Para $n=n_1$ e $A=10^{122}$,

$$
\frac{N_{volume}}{N_{surface}}=\frac{\sqrt{A/\pi}}{1+W_0(A/e)}\simeq2,0493542\times10^{58}.
$$

Em grandes raios, $N_{volume}\sim R_H^3/\ln R_H$, enquanto $N_{surface}\sim R_H^2$. Nenhuma dessas contagens é derivada de graus de liberdade físicos; tampouco se deve substituir $N_{volume}$ por $n_1$.

Agora, **somente como hipótese dinâmica**, seja $V=V_H$ e

$$
\frac{dV}{dt}=c\ell_P^2(N_{surface}-N_{volume}),\qquad \tau=\frac{t}{t_P}.
$$

Como $dV_H/dt=4\pi R_H^2dR_H/dt$, para $x>0$ obtemos

$$
\frac{dR_H}{dt}=c\left(1-\frac{x}{\ln n}\right),\qquad
\frac{dx}{d\tau}=F(x)=1-\frac{x}{\ln n}.
$$

Na borda $R_H=0$, válido não é o cancelamento de $R_H^2$. No exemplo de raio grande, o sinal é negativo; não o é em todos os raios positivos. Para cada ramo, a derivada de entropia satisfaz

$$
\frac{dS_{fat}}{dt}=k_B\frac{d(S_{fat}/k_B)}{dA}\frac{2\pi R_H}{\ell_P^2}\frac{dR_H}{dt}.
$$

No ramo $n_1$ o coeficiente é $\psi(n_1+1)/\ln n_1>0$; no exato é 1. Assim, o sinal acompanha o de $dR_H/dt$, mas isso não demonstra uma lei universal para a entropia total ou para o Universo.

### Equilíbrios de $n_1$ e $n_*$ na lei original

Defina $L_1(x)=1+W_0(\pi x^2/e)$ e $L_*(x)=\ln n_*(\pi x^2)$. Os campos são $F_1=1-x/L_1$ e $F_*=1-x/L_*$. Valores obtidos numericamente, com $F'$ derivada do campo em relação a $x$ na escala $\tau$:

| Ramo | $x_{eq}$ | $A=\pi x_{eq}^2$ | $n$ | $F'(x_{eq})$ | Classificação |
|---|---:|---:|---:|---:|---|
| $n_1$ | 2,583362879643837 | 20,9662472251 | 13,2415932536 | -0,2034155869 | estável |
| $n_*$ | 0,165787751073324 | 0,0863484912 | 1,1803225529 | +3,9563847270 | instável |
| $n_*$ | 2,442757744697504 | 18,7460888219 | 11,5047241273 | -0,1896509809 | estável |

No campo aproximado, ao único equilíbrio tende toda condição inicial positiva. No exato, abaixo do equilíbrio menor vale $F_*<0$, entre eles $F_*>0$ e acima do maior $F_*<0$. A condição exatamente no equilíbrio menor permanece nele segundo a equação determinística; abaixo dele, a solução chega à borda em tempo finito; acima, tende ao maior, alcançado somente no limite de tempo infinito. Adiante vem a prova global, sem depender de varredura.

### Tempo integrado, não apenas uma taxa local

Em qualquer intervalo que não atravesse um zero do campo e no qual $F$ não muda de sinal, a solução obedece à quadratura exata

$$
\tau-\tau_0=\int_{x_0}^{x}\frac{ds}{F(s)},\qquad t-t_0=t_P(\tau-\tau_0).
$$

Na contração de $x_0$ até $x_f$, se $x_0>x_f$ e $s>L(s)$ em todo o intervalo, assim se escreve a quadratura:

$$
\Delta\tau=\int_{x_f}^{x_0}\frac{L(s)}{s-L(s)}\,ds.
$$

Com $L=L_1$ ou $L=L_*$, obtêm-se, respectivamente, as integrais exatas da dinâmica aproximada ou da exata. No ramo exato, $L_*$ é definido implicitamente pela gama; não se deve substituí-lo por $L_1$ sem assinalar a aproximação. Finita é a integral até qualquer $x_f$ acima do equilíbrio estável; quando $x_f\downarrow x_s$, diverge logaritmicamente, pois $F(x)\sim F'(x_s)(x-x_s)$. Portanto, o tempo até o próprio equilíbrio é infinito; assintoticamente, a distância diminui como $Ce^{F'(x_s)\tau}$.

Na região inferior do ramo exato, para $0<x_0<x_u$,

$$
T-\tau_0=\int_0^{x_0}\frac{L_*(s)}{s-L_*(s)}\,ds<\infty.
$$

Imprópria é essa integral até zero, mas convergente pela expansão de fronteira abaixo. Para $x_{\rm inicial}=0,1$, condição inicial deste exemplo, dá o cálculo numérico independente $T-\tau_0\simeq0,07237702457675$ em unidades de $t_P$. Esse exemplo extrapola matematicamente o postulado; não é um tempo físico validado.

A escala **instantânea** inicial, diferente do tempo integrado, é

$$
\tau_{inst}=\frac{x_0}{|F(x_0)|}=\frac{x_0L(x_0)}{x_0-L(x_0)}\simeq L(x_0),
$$

quando $x_0\gg L(x_0)$. Para $A_0=10^{122}$ e $n_1$, $x_0=5,64189583548\times10^{60}$ e $\tau_{inst}\simeq275,3011547376$, isto é, $t_{inst}\simeq275,3011547376\,t_P$. Não é o tempo total de contração, tampouco o tempo até o equilíbrio.

### Integração assintótica controlada em raios grandes

No ramo $n_1$, tome-se $u=W_0(\pi x^2/e)>0$; daí $L_1=1+u$ e

$$
d\ln x=\frac12\left(1+\frac1u\right)du,\qquad
J(u)=\frac{u^2}{4}+u+\frac12\ln u,\qquad dJ=\frac{L_1}{x}dx.
$$

Sem converter igualdade em aproximação, decompõe-se a integral exata em

$$
\Delta\tau=J(u_0)-J(u_f)+\int_{x_f}^{x_0}\frac{L_1(s)^2}{s-L_1(s)}\,ds.
$$

Se $L_1(s)/s\le\varepsilon<1$ em todo o intervalo, a última parcela é positiva e limitada superiormente por $\frac{\varepsilon}{1-\varepsilon}[J(u_0)-J(u_f)]$. Como $d(L_1/x)/dx<0$ para $x>0$, pode-se tomar $\varepsilon=L_1(x_f)/x_f$.

Exemplo concreto: $A_0=10^{122}$, $x_f=10^{10}$. Então $u_0=274,301154737577$, $u_f=42,448148451095$, $J(u_0)=19087,3891406335$, $J(u_f)=494,7836168300$ e

$$
18592,6055238035\le\Delta\tau\le18592,6056045850.
$$

Aqui, $\varepsilon\simeq4,344814845\times10^{-9}$, e a correção é inferior a $0,000080782$. Esse é o tempo de um intervalo explicitamente escolhido, não o tempo total até o equilíbrio, que diverge. Também para $n_*$ a aproximação em grandes raios descreve o termo dominante, pois $L_*-L_1\to0$ quando $A\to\infty$; para cálculo exato ou raios pequenos, use-se a quadratura de $L_*$.

## Fronteira $x\to0^+$

Sejam $b=1-\gamma=0,422784335098467\ldots$ e $a=\zeta(2)-1$. Usando $\psi(2)=b$ e $\psi'(2)=a$, a partir dos [valores da digama](https://dlmf.nist.gov/5.4.E14) e suas relações de recorrência, $\ln\Gamma(2+\delta)=b\delta+\frac a2\delta^2+O(\delta^3)$. Invertendo,

$$
n_*=1+\frac{A}{b}-\frac{a}{2b^3}A^2+O(A^3),\qquad
\ln n_*=\frac{A}{b}-\frac{\zeta(2)-\gamma}{2b^3}A^2+O(A^3).
$$

Com $A=\pi x^2$, para a lei original $\lambda=1$,

$$
F_*(x)=1-\frac{b}{\pi x}-\frac{\zeta(2)-\gamma}{2b}x+O(x^3)\longrightarrow-\infty.
$$

Para uma solução na bacia inferior que chega à borda no instante $T$,

$$
T-\tau\sim\frac{\pi x^2}{2b},\qquad x(\tau)\sim\sqrt{\frac{2b}{\pi}(T-\tau)}.
$$

A chegada em tempo finito ocorre apenas como limite de soluções com $x>0$. Em $x=0$, $0/0$ ocorre na expressão original de $N_{volume}$; no limite, porém, $N_{volume}\sim4bx\to0$ e $N_{surface}=4\pi x^2\to0$. **Escolher** estender continuamente a taxa de volume, atribuindo-lhe valor zero em $V=0$ e mantendo $V=0$ após a chegada, é possível. Isso é uma regra adicional para a variável $V$: não é uma substituição válida na fórmula original, não remove a singularidade de $F_*$ nem faz de $x=0$ um equilíbrio do campo reduzido, que ali não está definido. Tampouco estabelece qualquer continuação física.
Em contraste, $n_1=e+A+O(A^2)$, $\ln n_1=1+A/e+O(A^2)$ e

$$
F_1(x)=1-x+\frac{\pi}{e}x^3+O(x^5)\longrightarrow1.
$$

A extensão escolhida $F_1(0)=1$ aponta para fora; ela também não segue diretamente do cancelamento do fator $x^2$ na lei de volume. Surge a diferença porque $n_1$ resolve $n\ln n-n=A$ fora da região assintótica, e dá $n_1\to e$ em vez de $n_*\to1$. No próprio equilíbrio aproximado, $\ln\Gamma(n_1+1)-A\simeq2,21691208$, cerca de $10,57\%$ de $A$.

## Provas globais de equilíbrio e teste de robustez matemática $\lambda$

### Unicidade no ramo aproximado

Para $F_1=0$, $x=\ln n_1$ e $n_1=e^x$. A equação $n_1(\ln n_1-1)=\pi x^2$ torna-se

$$
(x-1)e^x=\pi x^2,\qquad x>1,\qquad h(x)=\frac{(x-1)e^x}{\pi x^2}.
$$

Para $x>1$,

$$
\frac{d}{dx}\ln h(x)=\frac{x^2-2x+2}{x(x-1)}>0.
$$

Como $h(1^+)=0$ e $h(\infty)=\infty$, há exatamente uma raiz. Antes dela, $+$ é o sinal do campo; depois, $-$. Estabilidade fica assim estabelecida, bem como a convergência de todas as condições iniciais positivas.

### Introdução controlada de $\lambda$

Apenas o peso da contagem de volume modifica o teste na lei postulada:

$$
\frac{dV}{dt}=c\ell_P^2(N_{surface}-\lambda N_{volume}),\qquad
\frac{dx}{d\tau}=F_\lambda(x)=1-\lambda\frac{x}{\ln n_*},\qquad
\ln\Gamma(n_*+1)=\pi x^2,\quad\lambda>0,\;x>0.
$$

Aqui, $V=V_H=4\pi\ell_P^3x^3/3\propto x^3$. A lei original recupera-se com $\lambda=1$. **Parâmetro matemático introduzido para testar robustez é $\lambda$**, não uma grandeza física medida, uma barra de erro experimental ou uma incerteza física estimada. Os resultados demonstram somente propriedades da família de equações escolhida.

### Construção da função dos equilíbrios

Sejam

$$
u=\ln n_*>0,\qquad G(u)=\ln\Gamma(1+e^u),\qquad
x(u)=\sqrt{\frac{G(u)}{\pi}},\qquad
\Lambda(u)=\frac{u}{x(u)}=\frac{\sqrt\pi\,u}{\sqrt{G(u)}}.
$$

Para $u\geq0$, $G'(u)=e^u\psi(1+e^u)>0$ e $G(0)=0$; portanto, $G(u)>0$ para $u>0$, e de zero a infinito cresce estritamente $x(u)$. No domínio positivo vale a equivalência entre equilíbrio positivo e $\lambda=\Lambda(u)$. Em $u=0$, $0/0$ é a expressão original de $\Lambda$, embora seu limite seja $0$; por continuidade definimos $\Lambda(0)=0$. Extensão da função auxiliar é essa definição: em equilíbrio da dinâmica, $x=0$ não se transforma.

### Prova de $G'''(u)>0$ no domínio necessário

Para $z=e^u\geq1$, o [produto de Euler para a gama](https://dlmf.nist.gov/5.8.E2), diferenciado, fornece

$$
G'''(u)=z\left[-\gamma+\sum_{k=1}^{\infty}\left(\frac1k-\frac{k(k-z)}{(k+z)^3}\right)\right].
$$

Combinadas devem permanecer as parcelas entre parênteses: separadas, divergem as duas séries. Em compactos de $u\geq0$, uniformemente $O(k^{-2})$ são os termos combinados e suas derivadas necessárias; justifica-se assim a diferenciação termo a termo. Positiva é cada parcela combinada: para $k<z$, negativa é a segunda fração; para $k\geq z$, $(k+z)^3>k^2(k-z)$. Para $z\geq1$, pelo menos 1 vale a parcela $k=1$. Logo

$$
G'''(u)\geq(1-\gamma)e^u=b e^u>0,\qquad u\geq0.
$$
A cota se demonstra somente no domínio necessário; para todo $u$ real, não.

### Convexidade estrita, limites e máximo único

Defina $H(u)=uG'(u)-2G(u)$. Por diferenciação,

$$
H(0)=0,\quad H'(0)=-b<0,\quad H''(u)=uG'''(u)>0\;(u>0),\quad H''(0)=0,\quad
\Lambda'(u)=-\frac{\sqrt{\pi}H(u)}{2G(u)^{3/2}}.
$$

Estritamente convexa em $u>0$ é, portanto, $H$; inicialmente negativa, pois $H'(0)=-b<0$. Uma função estritamente convexa não pode ter três zeros distintos: no zero intermediário, a desigualdade estrita em relação à corda que une os zeros extremos seria incompatível com valor zero. Como $H(0)=0$, no máximo um zero positivo há. Pela expansão de Stirling, $G(u)=e^u(u-1)+O(u)$, $G'(u)\sim ue^u$ e $H(u)\sim u^2e^u\to+\infty$. Logo, negativa está $H$ logo à direita da origem, positiva para $u$ suficientemente grande; por continuidade, ao menos um zero positivo existe. Conclui-se, portanto, que há um único zero positivo, $u_c$. Como $\Lambda'(u)=-\sqrt{\pi}H/(2G^{3/2})$, até $u_c$ cresce estritamente $\Lambda$ e, depois, decresce.

As duas extremidades não são omitidas:

$$
G(u)=bu+O(u^2),\quad \Lambda(u)\sim\sqrt{\frac{\pi}{b}}\sqrt u\to0\quad(u\downarrow0),
$$

$$
G(u)\sim e^u(u-1),\quad \Lambda(u)\sim\sqrt{\pi u}\,e^{-u/2}\to0\quad(u\to\infty).
$$

Global é, pois, o máximo único. A condição crítica $H(u_c)=0$ e as definições dão

$$
\begin{aligned}
u_c&=0,8257171108208020, & x_c&=0,5556882037348046,\\
n_c&=e^{u_c}=2,283517713584405, & \lambda_c&=1,4859360074068902.
\end{aligned}
$$

Para não confundir variáveis, defina-se a composição $\mathcal{L}(x)=\Lambda(u(x))$. No ponto crítico, $dx/du=x_c/u_c=1/\lambda_c$; pela regra da cadeia, obtém-se

$$
\Lambda_{uu}(u_c)\simeq-1,0401105336\ne0,\qquad
\mathcal{L}_{xx}(x_c)=\lambda_c^2\Lambda_{uu}(u_c)\simeq-2,2965701097,
$$

$$
F_{\lambda_c,xx}(x_c)=\frac{\mathcal{L}_{xx}(x_c)}{\lambda_c}=\lambda_c\Lambda_{uu}(u_c)\simeq-1,5455376936.
$$

Diferente é o valor da segunda derivada em $u$ de $F_{\lambda_c}(x(u))$: $\Lambda_{uu}(u_c)/\lambda_c\simeq-0,6999699371$. Também $H'(u_c)\simeq1,1213802316>0$. Quadrático e não degenerado é o máximo.

### Contagem, estabilidade e bacias

De $F_\lambda=1-\lambda/\Lambda(u)$ e do crescimento de $x(u)$, seguem:

| Parâmetro | Equilíbrios positivos | Sinal e evolução |
|---|---:|---|
| $0<\lambda<\lambda_c$ | dois, $x_-<x_+$ | $F<0$ abaixo de $x_-$, $F>0$ entre eles, $F<0$ acima de $x_+$; $x_-$ instável, $x_+$ estável |
| $\lambda=\lambda_c$ | um, $x_c$ | $F<0$ dos dois lados; semiestável, atrai pela direita e repele pela esquerda |
| $\lambda>\lambda_c$ | nenhum | $F<0$ em todo $x>0$; todas as trajetórias positivas chegam à borda em tempo finito |

Nos pontos simples, $F_\lambda'(x_i)=\mathcal{L}'(x_i)/\lambda$: positiva na raiz menor, negativa na maior. Se a condição inicial for exatamente uma raiz positiva, nela permanece a solução. Em tempo finito ocorre a chegada à borda: para $0<\lambda<\lambda_c$, quando $0<x_{\rm inicial}<x_-$; para $\lambda=\lambda_c$, quando $0<x_{\rm inicial}<x_c$; e para $\lambda>\lambda_c$, para qualquer $x_{\rm inicial}>0$ finito. Nos dois casos abaixo do limiar, se a condição inicial estiver entre as raízes instável e estável, a solução cresce até $x_+$; se estiver acima da raiz estável, decresce em direção a $x_+$. No limiar, a solução iniciada em $x_c$ permanece parada, e as iniciadas acima tendem a $x_c$ em tempo infinito. O caso de referência, $\lambda=1<\lambda_c$, apresenta exatamente as duas raízes da tabela anterior.

Para verificar as inclinações, em um equilíbrio com $u=\ln n_*$

$$
F_\lambda'(x)= -\frac1x+\frac{2}{\pi x}{u e^u\psi(1+e^u)}.
$$

Em $\lambda=1$, $u=x$, e isso se reduz a $2\pi/[e^x\psi(1+e^x)]-1/x$. Para $\lambda=0,5$, as raízes são $x_-\simeq0,0703415202$ e $x_+\simeq8,4584518276$; para $\lambda=1,4$, $x_-\simeq0,3434213206$ e $x_+\simeq0,9390632675$. Os exemplos conferem a classificação, mas não substituem a prova global.

Perto do limiar inferior em $\lambda$, $x_-\sim b\lambda/\pi$ quando $\lambda\to0^+$ e $x_+\to\infty$. Exatamente em $\lambda=0$, fora do domínio desse teste, $F_0\equiv1$ para $x>0$ e não há equilíbrio. Perto do limiar superior pela esquerda,

$$
x_\pm=x_c\pm\sqrt{\frac{2(\lambda_c-\lambda)}{|\mathcal{L}_{xx}(x_c)|}}+o\!\left(\sqrt{\lambda_c-\lambda}\right),
$$

com coeficiente $\sqrt{2/|\mathcal{L}_{xx}(x_c)|}\simeq0,9332008889$. A coalescência é, portanto, do tipo sela-nó na família matemática.

### Fronteira e tempo com $\lambda=0$

Como $V=V_H=4\pi\ell_P^3x^3/3$, a fronteira $V=0$ corresponde a $x=0$. A expansão correta para a família é

$$
F_\lambda(x)=1-\frac{\lambda b}{\pi x}-\lambda\frac{\zeta(2)-\gamma}{2b}x+O(x^3),\qquad x\downarrow0.
$$

Em particular,

$$
F_\lambda(x)=-\frac{\lambda(1-\gamma)}{\pi x}+1+o(1/x)\longrightarrow-\infty.
$$

Assim, $x=0$ é uma fronteira singular, não um equilíbrio: ali é indefinida a equação reduzida $dx/d\tau=1-\lambda x/\ln n_*$, ainda que a taxa de volume se estenda continuamente.

Logo, para as trajetórias que alcançam a borda,

$$
T-\tau\sim\frac{\pi x^2}{2\lambda b},\qquad
x(\tau)\sim\sqrt{\frac{2\lambda b}{\pi}(T-\tau)}.
$$

No trecho de contração, a quadratura é $\Delta\tau=\int_{x_f}^{x_{\rm inicial}} L_*(s)/[\lambda s-L_*(s)]\,ds$, se $\lambda s>L_*(s)$ no intervalo. Nos casos indicados, finita é sua versão imprópria em $x_f=0$. Para $\lambda=1$ e $x_{\rm inicial}=0,1$, o resultado é $T/t_P\simeq0,07237702458$.

<div style="break-before: page;"></div>

### O que o teste não prova

O limiar mostra que, ao variar o peso de volume, a contagem e o tipo de equilíbrios **mudam na família escolhida**. Porém, o teste não mede a sensibilidade a erros físicos conhecidos, não deriva a lei, não valida as contagens, não estabelece uma transição cosmológica nem prova colapso, remanescente, formação ou evolução de um horizonte real. Particularmente incerta é a extrapolação a raios de ordem de $\ell_P$. Para uma proposta física, são necessárias definições operacionais de $n$ e dos graus de liberdade, tratamento da integralidade, identificação correta do horizonte, origem independente de $N_{volume}$, lei dinâmica e termo de trabalho, além de confronto com observações e domínio de validade.

## Conferências e fontes

*Análise em três partes, revisada v3* e *Cálculo em equações, revisado v3* são os documentos-base. Incorporada e ampliada com o teste $\lambda$ e a integração temporal acima foi a nota analítica de dinâmica v4. Muse conferiu os valores críticos e a quadratura numérica e criticou a redação proposta: apontou a distinção entre derivadas em $u$ e em $x$, a convexidade estrita, os limites nas duas pontas e a distinção entre extensão e equilíbrio na borda. A presente versão incorpora essas correções e deixa explícita a regra da cadeia. Os valores são arredondados; as igualdades exatas e as aproximações estão identificadas.

Fontes das identidades especiais: [NIST DLMF, Stirling](https://dlmf.nist.gov/5.11), [produto de Euler](https://dlmf.nist.gov/5.8.E2) e [digama](https://dlmf.nist.gov/5.4.E14). Para as convenções de horizonte, [Jacobson, Introductory Lectures on Black Hole Thermodynamics](https://www.physics.umd.edu/grt/taj/776b/lectures.pdf) e [Myung, Thermodynamics of Schwarzschild-de Sitter black hole](https://arxiv.org/abs/0712.3315). Essas fontes fundamentam identidades e convenções, não validam o modelo dinâmico postulado.
