# Correspondência Combinatória entre Horizonte e Entropia: o que a correspondência demonstra — e o que ainda não demonstra

**Nota:** o português é o original autoritativo.

**Idiomas:**

| 🇧🇷<br>**[Português](2026-12-05-correspondencia-combinatoria-horizonte-entropia.md)** | 🇮🇹<br>**[Italiano](2026-12-05-correspondencia-combinatoria-horizonte-entropia.it.md)** | 🇷🇺<br>**[Русский](2026-12-05-correspondencia-combinatoria-horizonte-entropia.ru.md)** | <a href="2026-12-05-correspondencia-combinatoria-horizonte-entropia.sco.md"><img alt="🏴󠁧󠁢󠁳󠁣󠁴󠁿 Scots" src="https://img.shields.io/badge/Scots-0065BF?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCA2MCAzNiI%2BPHJlY3Qgd2lkdGg9IjYwIiBoZWlnaHQ9IjM2IiBmaWxsPSIjMDA2NUJGIi8%2BPHBhdGggZD0iTTAgMCBMNjAgMzYgTTYwIDAgTDAgMzYiIHN0cm9rZT0iI2ZmZiIgc3Ryb2tlLXdpZHRoPSI3Ii8%2BPC9zdmc%2B"></a> | 🇬🇧<br>**[English](2026-12-05-correspondencia-combinatoria-horizonte-entropia.en.md)** | 🇪🇸<br>**[Català](2026-12-05-correspondencia-combinatoria-horizonte-entropia.ca.md)** |
|:---:|:---:|:---:|:---:|:---:|:---:|
## Análise científica independente

**Preparada em 5 de dezembro de 2026**
**Escopo:** a correspondência matemática entre a entropia de área de Bekenstein–Hawking e a contagem fatorial Ω = Γ(n + 1), e a lei dinâmica postulada que dela decorre. Esta análise não avalia nenhuma outra hipótese cosmológica e não pretende determinar a origem do Universo, a natureza da matéria escura ou a existência de horizontes com essa dinâmica.

---

## Síntese

Há uma diferença decisiva entre dizer que **uma função fatorial pode ser calibrada para reproduzir uma entropia de área** e dizer que **o horizonte é contado por um fatorial e evolui segundo a lei postulada**. A primeira proposição é um resultado matemático verificável: com a inversão adequada, ln Γ(n + 1) reproduz A = S_BH/k_B com precisão extrema. A segunda continua uma hipótese. Não foi demonstrado que n conte microestados físicos, que a lei dx/dτ = 1 − Q descreva um horizonte real, nem que os equilíbrios da lei correspondam a objetos ou épocas do Universo.

Os cálculos disponíveis mostram que as inversões de Stirling, a integral dinâmica e o teste de robustez λ são internamente coerentes e numericamente corretos nos valores verificados. A re-auditoria independente de 5 de dezembro de 2026, com aritmética de 50 a 80 dígitos, confirmou os números centrais da revisão v4. Essa coerência interna, porém, não se converte automaticamente em conteúdo físico: recuperar A com precisão extrema é consequência da construção, pois n é definido pela inversão de A. Qualquer função monótona de crescimento comparável, calibrada da mesma forma, recuperaria A com precisão semelhante.

Mesmo a existência de equilíbrios estáveis não equivaleria a uma previsão cosmológica. Seriam necessárias uma definição operacional de n e dos graus de liberdade contados, o tratamento da integralidade de n, a identificação correta do horizonte em cada equação, uma origem independente da contagem de volume, uma lei dinâmica derivada e não apenas postulada, e o confronto com observações. E, ainda que um equilíbrio matemático fosse exato, isso não estabeleceria por si só que o Universo o atravesse, o alcance ou o evite: equilíbrios de uma família de equações escolhida e equilíbrios de um sistema físico são perguntas distintas.

## 1. A primeira fronteira: calibrar uma entropia não é contar um horizonte

A hipótese estatística é Ω = Γ(n + 1) e S_fat/k_B = ln Γ(n + 1). Com A ≡ A_H/(4ℓ_P²) = πR_H²/ℓ_P² = S_BH/k_B, três inversões resolvem problemas diferentes e não se misturam:

| Ramo | Definição | O que resolve |
|---|---|---|
| n₀ | n ln n = A | Primeira aproximação, omite −n na expansão de Stirling |
| n₁ | n (ln n − 1) = A | Segunda aproximação, retém −n |
| n* | ln Γ(n* + 1) = A | Igualdade exata, por construção |

Para n não inteiro, a função gama é a continuação matemática do fatorial; daí não resulta automaticamente um número de estados inteiros. Essa ressalva está nos próprios textos v4 e é decisiva para tudo o que segue: Ω = Γ(n + 1) só é uma contagem de microestados quando n é inteiro.

A verificação numérica da calibração, para o exemplo hipotético A = 10¹²², com arredondamento, foi re-auditada independentemente e confirmada:

| Quantidade | Valor da v4 | Recomputado na re-auditoria |
|---|---|---|
| Défice relativo de n₀ | ~0,363243362% | 0,3632433621770637% |
| n₁ | 3,64562810885 × 10¹¹⁹ | 3,6456281088451679 × 10¹¹⁹ |
| Resíduo ln Γ(n₁+1) − A | 138,569515902 | 138,56951590199336 |
| n* − n₁ | ≈ −0,50334 | n₁ − n* = 0,5033379392617536 |

O resíduo de n₁, 138,57 em A = 10¹²², é um relativo de 1,39 × 10⁻¹²⁰. A diferença relativa entre n* e n₁ é cerca de 1,38 × 10⁻¹²⁰. A precisão numérica da parametrização, contudo, não fornece derivação independente de n, de Ω nem dos microestados. O ramo n₁ dá um coeficiente logarítmico +½ ln A; o ramo n* dá zero por construção. Enquanto o modelo transitar entre ramos, não se compromete com nenhum coeficiente — e não ganha nem perde pontos no teste contra as previsões de gravidade quântica, muitas das quais dão −3/2.

Também é importante não converter um ajuste de calibração em derivação. A entropia de Bekenstein–Hawking é a entrada do cálculo, não a sua saída: n é escolhido para que ln Γ(n + 1) seja igual a A. O que os cálculos demonstram é que a inversão é bem comportada e que as aproximações de Stirling têm resíduos controlados; o que não demonstram é que a natureza conte estados dessa forma.

## 2. A lei dinâmica: postulada, não derivada

As contagens postuladas nos documentos-base são N_surface = 4πR_H²/ℓ_P² = 4πx² e N_volume = 3V_H/(ℓ_P³ ln n) = 4πx³/ln n, com x = R_H/ℓ_P. Nenhuma dessas contagens é derivada de graus de liberdade físicos, e N_volume não deve ser substituída por n₁. A lei dinâmica é postulada como dV/dt = cℓ_P²(N_surface − N_volume), donde dx/dτ = F(x) = 1 − x/ln n, com τ = t/t_P.

A integração dessa lei foi verificada. Para contração de x₀ = √(10¹²²/π) = 5,64189583548 × 10⁶⁰ até x_f, no ramo n₁:

| x_f | Δτ (v4) | Recomputado |
|---|---|---|
| 10 | 19085,4496 t_P | 19085,449649272169 t_P |
| 10³ | 19041,7050 t_P | 19041,704965706278 t_P |
| 10¹⁰ | entre 18592,6055238035 e 18592,6056045850 t_P | 18592,605524010089 t_P |

O termo dominante é (ln x₀)², não (ln x₀)²/2 — o /2 foi um erro anterior, já corrigido. O tempo de chegada ao equilíbrio estável diverge logaritmicamente; estes são tempos de intervalos explicitamente escolhidos, não o tempo total até o equilíbrio. A escala instantânea inicial, τ_inst ≈ 275,3011547376 t_P, não é o tempo de contração total nem o de equilíbrio.

O mérito do trabalho é matemático: a quadratura é exata onde se aplica, a decomposição assintótica em grandes raios é controlada, e a fronteira x → 0 é tratada com expansões explícitas. Seu limite é igualmente concreto: uma lei postulada não reproduz uma dinâmica cosmológica. A lei não foi derivada de uma teoria de gravidade, de uma termodinâmica de horizontes ou de um modelo de microestados; foi imposta sobre as contagens. Tampouco testa se horizontes reais obedecem a ela. A comparação com tempos cosmológicos depende de hipóteses externas ao cálculo.

## 3. Equilíbrios: dois ramos, dois conjuntos de equilíbrios

No ramo aproximado n₁ existe um único equilíbrio positivo, estável. No ramo exato n*, existem dois equilíbrios positivos no caso original λ = 1: um instável e um estável. Valores verificados independentemente:

| Ramo | x_eq | A = πx_eq² | n | F′(x_eq) | Classificação |
|---|---|---|---|---|---|
| n₁ | 2,583362879643837 | 20,9662472251 | 13,2415932536 | −0,2034155869 | estável |
| n* | 0,165787751073324 | 0,0863484912 | 1,1803225529 | +3,9563847270 | instável |
| n* | 2,442757744697504 | 18,7460888219 | 11,5047241273 | −0,1896509809 | estável |

No campo aproximado, ao único equilíbrio tende toda condição inicial positiva. No exato, abaixo do equilíbrio menor o campo é negativo e chega-se à borda em tempo finito; entre eles, o campo é positivo; acima do maior, negativo, e a solução tende ao equilíbrio maior, alcançado somente no limite de tempo infinito. A borda x = 0 é uma fronteira singular, não um equilíbrio: a equação reduzida ali não está definida, mesmo que se estenda continuamente a taxa de volume.

Um ponto verificado pela re-auditoria e pela verificação independente da Catalina merece destaque: no equilíbrio n₁, ln Γ(n₁+1) − A ≈ 2,21691208, cerca de 10,57% de A. Isto não é erro experimental: é evidência de que a aproximação truncada não coincide com a igualdade exata a essa escala. O equilíbrio n₁ é um equilíbrio da lei aproximada, não da igualdade exata. Os dois conjuntos de equilíbrios pertencem a leis diferentes e não devem ser fundidos num só quadro físico.

A prova global de unicidade, auditada sem falha encontrada — fórmula de G‴, diferenciação termo a termo em compactos, positividade e argumento de Rolle e convexidade — sustenta exatamente duas raízes positivas distintas no ramo exato, para λ = 1. É um resultado matemático condicional, sobre a família de equações escolhida, não evidência física. A procura numérica por intervalos mostra raízes nesses intervalos; não prova que sejam as únicas — a unicidade vem da prova global, não da varredura. A certificação de intervalos feita na re-auditoria é por avaliação de alta precisão com cotas de variação da derivada, não uma prova formal de aritmética de intervalos.

## 4. O teste λ: robustez matemática, não incerteza física

O teste modifica apenas o peso da contagem de volume na lei postulada: dx/dτ = F_λ(x) = 1 − λx/ln n*, com λ > 0. λ = 1 recupera a lei original. λ é um parâmetro matemático introduzido para testar robustez, não uma grandeza física medida, uma barra de erro experimental ou uma incerteza física estimada. Os resultados só demonstram propriedades da família de equações escolhida.

Valores do limiar, verificados independentemente:

| Quantidade | Valor |
|---|---|
| u_c | 0,825717110820802 |
| x_c | 0,555688203734805 |
| λ_c | 1,485936007406890 |
| H′(u_c) | 1,1213802316 |
| Λ_uu(u_c) | −1,0401105336 |
| F_{λc,xx}(x_c) | −1,5455376936 |

Para 0 < λ < λ_c há dois equilíbrios, um instável e um estável; em λ = λ_c há um, semiestável, com coalescência do tipo sela-nó; para λ > λ_c não há nenhum, e todas as trajetórias positivas chegam à borda em tempo finito. Ao variar o peso de volume, o teste mostra que a contagem e o tipo de equilíbrios mudam na família escolhida. Não mede, porém, a sensibilidade a erros físicos conhecidos; tampouco deriva a lei, valida as contagens, estabelece uma transição cosmológica ou prova colapso, remanescente, formação ou evolução de um horizonte real. Particularmente incerta é a extrapolação a raios da ordem de ℓ_P.

## 5. A discretização de n: o ponto que mais fragiliza os equilíbrios

Ω = Γ(n + 1) só é uma contagem de microestados quando n é inteiro. A função gama é uma continuação matemática; n* e n₁ não inteiros não são números de estados. O exame feito na re-auditoria é direto: a A ≈ 20, nenhum inteiro satisfaz ln Γ(n + 1) = A.

| Equilíbrio | A | n contínuo | Inteiros vizinhos |
|---|---|---|---|
| x_eq (n₁) | 20,9662472251 | 13,2415932536 | n = 12: 19,987; n = 13: 22,552 |
| x* estável | 18,7460888219 | 11,5047241273 | n = 11: 17,502; n = 12: 19,987 |
| x* instável | 0,0863484912 | 1,1803225529 | n = 0: 0; n = 1: 0; n = 2: 0,693 |

Consequência: os equilíbrios exatos não têm contraparte inteira. São artefactos da continuação gama, não pontos fixos de uma contagem discreta. Uma dinâmica com n inteiro seria descontínua, com saltos a cada inteiro; a lei contínua é uma suavização que precisa de ser declarada como tal.

Em A = 10¹²² o quadro inverte-se: um passo inteiro muda ln Γ por ~ln n₁ ≈ 275,3, ou seja, um relativo de 2,75 × 10⁻¹²⁰ — desprezável. A discretização é irrelevante na calibração cosmológica e decisiva nos equilíbrios de pequena escala. É exatamente aí que a v4 faz as suas afirmações mais fortes — dois equilíbrios, limiar λ — e é aí que a hipótese de n contínuo menos se sustenta como contagem. Ou se declara n contínuo por convenção, aceitando que os equilíbrios são da continuação, ou se constrói uma dinâmica de saltos inteiros e se verifica o que sobrevive dela.

## 6. Termodinâmica: qual horizonte?

As mesmas expressões formais dos arquivos-base são E_H = c⁴R_H/(2G_N), S_BH = k_BπR_H²c³/(ℏG_N), V_H = 4πR_H³/3. Para um buraco negro de Schwarzschild, R_H = R_S e T_H = ℏc/(4πk_BR_H); a primeira lei padrão fecha nessas variáveis sem termo de pressão, e não se deduz daí w = 1/3. Para o horizonte cosmológico de de Sitter puro, com T_GH = ℏc/(2πk_BR_H), impor formalmente dE_H = T_GHdS_BH − P_caminho dV_H dá P_caminho/ρ_H = 1/3. Essa pressão é formal e depende da energia, da temperatura, do volume e da convenção adotados; não é uma pressão local física estabelecida, nem demonstra radiação ou uma equação de estado. Para o conteúdo de vácuo de de Sitter, p_dS = −ρ_H e w = −1. Não se misturem as duas identificações de horizonte.

A coerência horizonte/termodinâmica — Schwarzschild contra de Sitter, fator 2 de Gibbons–Hawking, termo de trabalho — foi registada no memorando, não re-examinada na re-auditoria. Antes de qualquer nova conta, é preciso fixar qual horizonte está em uso em cada equação e qual definição de energia, temperatura e volume o acompanha. Sem isso, a lei dinâmica e a termodinâmica podem estar a falar de objetos diferentes sob o mesmo símbolo R_H.

## 7. O que está excluído

A interpretação dos equilíbrios estáveis como remanescentes de massa de Planck de matéria escura, com pico de ondas gravitacionais induzidas em ~56 Hz, foi rejeitada em 2026-12-04 e não faz parte deste projeto. Não é revivida aqui, nem como hipótese secundária: não há, nos cálculos verificados, nenhuma base para associar os equilíbrios a remanescentes, a matéria escura ou a um sinal gravitacional.

## 8. Uma cadeia de resultados não produz, por si, uma teoria cosmológica

Convém decompor a pergunta em planos condicionais: (i) existir uma contagem de microestados que a função gama represente; (ii) essa contagem ser a entropia de Bekenstein–Hawking; (iii) a lei dinâmica postulada descrever um horizonte real; (iv) os equilíbrios da lei corresponderem a estados ou épocas do Universo; (v) haver observações que distingam esta proposta de outras calibrações. A evidência para um plano não substitui a evidência para outro. O produto dessas etapas só seria uma teoria quantitativa se cada termo fosse estimado para definições e condições representativas, com dependências e incertezas tratadas. O material aqui examinado não fornece base para afirmar uma dinâmica cosmológica, uma contagem de microestados ou uma transição de horizontes.

Um parâmetro chamado λ neste modelo exige cautela particular: ele representa o peso da contagem de volume na lei postulada, conforme a definição operacional do teste. Não é, por si, uma incerteza física, uma barra de erro, uma constante da natureza ou uma probabilidade. Para converter qualquer limiar desse tipo numa afirmação física seriam necessários fatores adicionais, empiricamente ou teoricamente justificados, e uma definição clara do que λ mede no mundo.

## Conclusão

O quadro probatório é assimétrico. **Calibração fatorial da entropia de área: demonstrada como construção matemática, com resíduos controlados.** **Inversões, integral dinâmica, equilíbrios e limiar λ: verificados numericamente e, no caso da prova global, auditados sem falha encontrada — como matemática condicional.** **Contagem física de microestados, lei dinâmica de um horizonte real, equilíbrios cosmológicos e transições de horizontes: não demonstrados.**

Essa conclusão não é uma prova de impossibilidade. É uma delimitação do que os cálculos permitem afirmar. A hipótese merece investigação porque a correspondência é matematicamente nítida e os cálculos são verificáveis; mas “matematicamente coerente” não significa “fisicamente verdadeiro”, e “ajuste próximo” não significa “mecanismo demonstrado”. Progresso decisivo depende de uma definição operacional de n, do tratamento da integralidade, de uma origem independente para N_volume, de uma lei derivada e do confronto com observações.

---

## Fontes primárias examinadas

As interpretações acima foram conferidas nas fontes abaixo. Quando o acesso ao texto integral era limitado, a análise restringe as afirmações ao material efetivamente examinado, sem preencher lacunas por inferência.

1. **Correspondência Combinatória entre Horizonte e Entropia, revisão v4.** “Análise em três partes, revisão 4” e “Cálculo em equações, revisão 4”, docs/current/analysis-v4.md e calculations-v4.md no repositório do projeto, com os PDFs correspondentes. Fontes das identidades especiais: NIST DLMF, Stirling (https://dlmf.nist.gov/5.11), produto de Euler (https://dlmf.nist.gov/5.8.E2) e digama (https://dlmf.nist.gov/5.4.E14).
2. **Re-auditoria independente v4, 5 de dezembro de 2026.** Verificação com mpmath a 50 e 80 dígitos das inversões, da integral dinâmica, dos equilíbrios, do limiar λ, da prova global de Q‴ > 0, da certificação de intervalos e da discretização de n. Relatório local de trabalho; os valores aqui citados foram recomputados nessa auditoria.
3. **Jacobson, T.** “Introductory Lectures on Black Hole Thermodynamics.” (https://www.physics.umd.edu/grt/taj/776b/lectures.pdf). Convenções de termodinâmica de buracos negros; fundamenta identidades e convenções, não valida o modelo dinâmico postulado.
4. **Myung, Y. S. (2007).** “Thermodynamics of Schwarzschild-de Sitter black hole.” arXiv:0712.3315 (https://arxiv.org/abs/0712.3315). Discussão de normalização e energia em horizontes cosmológicos.
5. **Bekenstein, J. D. (1973).** “Black holes and entropy.” *Physical Review D* 7, 2333–2346. DOI: [10.1103/PhysRevD.7.2333](https://doi.org/10.1103/PhysRevD.7.2333). Origem da entropia de área; citado como fonte da fórmula calibrada, não como validação da correspondência fatorial.
6. **Hawking, S. W. (1975).** “Particle creation by black holes.” *Communications in Mathematical Physics* 43, 199–220. DOI: [10.1007/BF02345020](https://doi.org/10.1007/BF02345020). Temperatura de Hawking; citado como fonte da termodinâmica de horizontes.

## Limites desta análise

Esta é uma síntese independente e delimitada, não uma revisão sistemática nem uma reanálise completa dos documentos históricos do projeto. Foram examinados diretamente os textos v4 e a re-auditoria de 5 de dezembro de 2026, nos limites explicitados para cada ponto. Não foram re-auditados os PDFs históricos v2–v5 do arquivo, o script src/equilibrium_checks.py, o tempo de chegada à borda T − τ₀ ≈ 0,07237702458, nem as raízes de exemplo para λ = 0,5 e λ = 1,4. A coerência horizonte/termodinâmica não foi re-examinada aqui. Todas as conclusões devem permanecer condicionais aos limites matemáticos e modelares descritos. O nome informal “Universo Fatorial” designa o mesmo projeto em notas de trabalho; o nome do projeto é Correspondência Combinatória entre Horizonte e Entropia.
