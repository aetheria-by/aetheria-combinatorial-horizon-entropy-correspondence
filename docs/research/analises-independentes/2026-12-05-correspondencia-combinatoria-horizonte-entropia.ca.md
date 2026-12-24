> **Nota de traducció:** l'original en portuguès és l'autoritat; en cas de divergència, preval el text portuguès.
>
**Idiomes:**

| 🇧🇷<br>**[Português](2026-12-05-correspondencia-combinatoria-horizonte-entropia.md)** | 🇮🇹<br>**[Italiano](2026-12-05-correspondencia-combinatoria-horizonte-entropia.it.md)** | 🇷🇺<br>**[Русский](2026-12-05-correspondencia-combinatoria-horizonte-entropia.ru.md)** | <a href="2026-12-05-correspondencia-combinatoria-horizonte-entropia.sco.md"><img alt="🏴󠁧󠁢󠁳󠁣󠁴󠁿 Scots" src="https://img.shields.io/badge/Scots-0065BF?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCA2MCAzNiI%2BPHJlY3Qgd2lkdGg9IjYwIiBoZWlnaHQ9IjM2IiBmaWxsPSIjMDA2NUJGIi8%2BPHBhdGggZD0iTTAgMCBMNjAgMzYgTTYwIDAgTDAgMzYiIHN0cm9rZT0iI2ZmZiIgc3Ryb2tlLXdpZHRoPSI3Ii8%2BPC9zdmc%2B"></a> | 🇬🇧<br>**[English](2026-12-05-correspondencia-combinatoria-horizonte-entropia.en.md)** | 🇪🇸<br>**[Català](2026-12-05-correspondencia-combinatoria-horizonte-entropia.ca.md)** |
|:---:|:---:|:---:|:---:|:---:|:---:|
# Correspondència Combinatòria entre Horitzó i Entropia: el que la correspondència demostra — i el que encara no demostra

## Anàlisi científica independent

**Preparada el 5 de desembre de 2026**
**Abast:** la correspondència matemàtica entre l'entropia d'àrea de Bekenstein–Hawking i el recompte factorial Ω = Γ(n + 1), i la llei dinàmica postulada que se'n deriva. Aquesta anàlisi no avalua cap altra hipòtesi cosmològica i no pretén determinar l'origen de l'Univers, la natura de la matèria fosca o l'existència d'horitzons amb aquesta dinàmica.

---

## Síntesi

Hi ha una diferència decisiva entre dir que **una funció factorial pot ser calibrada per reproduir una entropia d'àrea** i dir que **l'horitzó és comptat per un factorial i evoluciona segons la llei postulada**. La primera proposició és un resultat matemàtic verificable: amb la inversió adequada, ln Γ(n + 1) reprodueix A = S_BH/k_B amb precisió extrema. La segona continua sent una hipòtesi. No s'ha demostrat que n compti microestats físics, que la llei dx/dτ = 1 − Q descrigui un horitzó real, ni que els equilibris de la llei corresponguin a objectes o èpoques de l'Univers.

Els càlculs disponibles mostren que les inversions de Stirling, la integral dinàmica i la prova de robustesa λ són internament coherents i numèricament correctes en els valors verificats. La reauditoria independent del 5 de desembre de 2026, amb aritmètica de 50 a 80 dígits, va confirmar els nombres centrals de la revisió v4. Aquesta coherència interna, però, no es converteix automàticament en contingut físic: recuperar A amb precisió extrema és conseqüència de la construcció, ja que n es defineix per la inversió d'A. Qualsevol funció monòtona de creixement comparable, calibrada de la mateixa manera, recuperaria A amb precisió semblant.

Fins i tot l'existència d'equilibris estables no equivaldria a una predicció cosmològica. Caldrien una definició operativa de n i dels graus de llibertat comptats, el tractament de la integralitat de n, la identificació correcta de l'horitzó en cada equació, un origen independent del recompte de volum, una llei dinàmica derivada i no només postulada, i la confrontació amb observacions. I, encara que un equilibri matemàtic fos exacte, això no establiria per si sol que l'Univers el travessi, l'assoleixi o l'eviti: els equilibris d'una família d'equacions triada i els equilibris d'un sistema físic són preguntes diferents.

## 1. La primera frontera: calibrar una entropia no és comptar un horitzó

La hipòtesi estadística és Ω = Γ(n + 1) i S_fat/k_B = ln Γ(n + 1). Amb A ≡ A_H/(4ℓ_P²) = πR_H²/ℓ_P² = S_BH/k_B, tres inversions resolen problemes diferents i no es barregen:

| Branca | Definició | El que resol |
|---|---|---|
| n₀ | n ln n = A | Primera aproximació, omet −n en l'expansió de Stirling |
| n₁ | n (ln n − 1) = A | Segona aproximació, reté −n |
| n* | ln Γ(n* + 1) = A | Igualtat exacta, per construcció |

Per a n no enter, la funció gamma és la continuació matemàtica del factorial; d'això no resulta automàticament un nombre d'estats enters. Aquesta ressalva és als mateixos textos v4 i és decisiva per a tot el que segueix: Ω = Γ(n + 1) només és un recompte de microestats quan n és enter.

La verificació numèrica de la calibració, per a l'exemple hipotètic A = 10¹²², amb arrodoniment, va ser reaudita independentment i confirmada:

| Quantitat | Valor de la v4 | Recomputat en la reauditoria |
|---|---|---|
| Dèficit relatiu de n₀ | ~0,363243362% | 0,3632433621770637% |
| n₁ | 3,64562810885 × 10¹¹⁹ | 3,6456281088451679 × 10¹¹⁹ |
| Residu ln Γ(n₁+1) − A | 138,569515902 | 138,56951590199336 |
| n* − n₁ | ≈ −0,50334 | n₁ − n* = 0,5033379392617536 |

El residu de n₁, 138,57 en A = 10¹²², és un relatiu d'1,39 × 10⁻¹²⁰. La diferència relativa entre n* i n₁ és d'aproximadament 1,38 × 10⁻¹²⁰. La precisió numèrica de la parametrització, tanmateix, no proporciona cap derivació independent de n, d'Ω ni dels microestats. La branca n₁ dóna un coeficient logarítmic +½ ln A; la branca n* dóna zero per construcció. Mentre el model transiti entre branques, no es compromet amb cap coeficient — i no guanya ni perd punts en la prova contra les prediccions de la gravetat quàntica, moltes de les quals donen −3/2.

També és important no convertir un ajust de calibració en derivació. L'entropia de Bekenstein–Hawking és l'entrada del càlcul, no la seva sortida: n es tria perquè ln Γ(n + 1) sigui igual a A. El que els càlculs demostren és que la inversió està ben comportada i que les aproximacions de Stirling tenen residus controlats; el que no demostren és que la natura compti estats d'aquesta manera.

## 2. La llei dinàmica: postulada, no derivada

Els recomptes postulats en els documents base són N_surface = 4πR_H²/ℓ_P² = 4πx² i N_volume = 3V_H/(ℓ_P³ ln n) = 4πx³/ln n, amb x = R_H/ℓ_P. Cap d'aquests recomptes no es deriva de graus de llibertat físics, i N_volume no s'ha de substituir per n₁. La llei dinàmica es postula com a dV/dt = cℓ_P²(N_surface − N_volume), d'on dx/dτ = F(x) = 1 − x/ln n, amb τ = t/t_P.

La integració d'aquesta llei va ser verificada. Per a la contracció de x₀ = √(10¹²²/π) = 5,64189583548 × 10⁶⁰ fins a x_f, en la branca n₁:

| x_f | Δτ (v4) | Recomputat |
|---|---|---|
| 10 | 19085,4496 t_P | 19085,449649272169 t_P |
| 10³ | 19041,7050 t_P | 19041,704965706278 t_P |
| 10¹⁰ | entre 18592,6055238035 i 18592,6056045850 t_P | 18592,605524010089 t_P |

El terme dominant és (ln x₀)², no (ln x₀)²/2 — el /2 va ser un error anterior, ja corregit. El temps d'arribada a l'equilibri estable divergeix logarítmicament; aquests són temps d'intervals explícitament triats, no el temps total fins a l'equilibri. L'escala instantània inicial, τ_inst ≈ 275,3011547376 t_P, no és el temps de contracció total ni el d'equilibri.

El mèrit del treball és matemàtic: la quadratura és exacta on s'aplica, la descomposició asimptòtica a grans radis és controlada, i la frontera x → 0 es tracta amb expansions explícites. El seu límit és igualment concret: una llei postulada no reprodueix una dinàmica cosmològica. La llei no es va derivar d'una teoria de la gravetat, d'una termodinàmica d'horitzons o d'un model de microestats; es va imposar sobre els recomptes. Tampoc no prova si els horitzons reals l'obeeixen. La comparació amb temps cosmològics depèn d'hipòtesis externes al càlcul.

## 3. Equilibris: dues branques, dos conjunts d'equilibris

En la branca aproximada n₁ existeix un únic equilibri positiu, estable. En la branca exacta n*, existeixen dos equilibris positius en el cas original λ = 1: un d'inestable i un d'estable. Valors verificats independentment:

| Branca | x_eq | A = πx_eq² | n | F′(x_eq) | Classificació |
|---|---|---|---|---|---|
| n₁ | 2,583362879643837 | 20,9662472251 | 13,2415932536 | −0,2034155869 | estable |
| n* | 0,165787751073324 | 0,0863484912 | 1,1803225529 | +3,9563847270 | inestable |
| n* | 2,442757744697504 | 18,7460888219 | 11,5047241273 | −0,1896509809 | estable |

En el camp aproximat, tota condició inicial positiva tendeix a l'únic equilibri. En l'exacte, per sota de l'equilibri menor el camp és negatiu i s'arriba a la vora en temps finit; entre ells, el camp és positiu; per sobre del major, negatiu, i la solució tendeix a l'equilibri major, assolit només en el límit de temps infinit. La vora x = 0 és una frontera singular, no un equilibri: l'equació reduïda no hi està definida, encara que s'estengui contínuament la taxa de volum.

Un punt verificat per la reauditoria i per la verificació independent de la Catalina mereix ser destacat: en l'equilibri n₁, ln Γ(n₁+1) − A ≈ 2,21691208, aproximadament el 10,57% d'A. Això no és un error experimental: és evidència que l'aproximació truncada no coincideix amb la igualtat exacta a aquesta escala. L'equilibri n₁ és un equilibri de la llei aproximada, no de la igualtat exacta. Els dos conjunts d'equilibris pertanyen a lleis diferents i no s'han de fondre en un sol quadre físic.

La prova global d'unicitat, auditada sense que s'hi trobés cap error — fórmula de G‴, diferenciació terme a terme en compactes, positivitat i argument de Rolle i convexitat — sosté exactament dues arrels positives diferents en la branca exacta, per a λ = 1. És un resultat matemàtic condicional, sobre la família d'equacions triada, no evidència física. La cerca numèrica per intervals mostra arrels en aquests intervals; no prova que siguin les úniques — la unicitat ve de la prova global, no de l'escombratge. La certificació d'intervals feta en la reauditoria és per avaluació d'alta precisió amb cotes de variació de la derivada, no una prova formal d'aritmètica d'intervals.

## 4. La prova λ: robustesa matemàtica, no incertesa física

La prova modifica només el pes del recompte de volum en la llei postulada: dx/dτ = F_λ(x) = 1 − λx/ln n*, amb λ > 0. λ = 1 recupera la llei original. λ és un paràmetre matemàtic introduït per provar la robustesa, no una magnitud física mesurada, una barra d'error experimental o una incertesa física estimada. Els resultats només demostren propietats de la família d'equacions triada.

Valors del llindar, verificats independentment:

| Quantitat | Valor |
|---|---|
| u_c | 0,825717110820802 |
| x_c | 0,555688203734805 |
| λ_c | 1,485936007406890 |
| H′(u_c) | 1,1213802316 |
| Λ_uu(u_c) | −1,0401105336 |
| F_{λc,xx}(x_c) | −1,5455376936 |

Per a 0 < λ < λ_c hi ha dos equilibris, un d'inestable i un d'estable; en λ = λ_c n'hi ha un, semiestable, amb coalescència del tipus sella-node; per a λ > λ_c no n'hi ha cap, i totes les trajectòries positives arriben a la vora en temps finit. En variar el pes de volum, la prova mostra que el recompte i el tipus d'equilibris canvien en la família triada. No mesura, però, la sensibilitat a errors físics coneguts; tampoc no deriva la llei, valida els recomptes, estableix una transició cosmològica o prova el col·lapse, el romanent, la formació o l'evolució d'un horitzó real. Particularment incerta és l'extrapolació a radis de l'ordre de ℓ_P.

## 5. La discretització de n: el punt que més fragilitza els equilibris

Ω = Γ(n + 1) només és un recompte de microestats quan n és enter. La funció gamma és una continuació matemàtica; n* i n₁ no enters no són nombres d'estats. L'examen fet en la reauditoria és directe: a A ≈ 20, cap enter no satisfà ln Γ(n + 1) = A.

| Equilibri | A | n continu | Enters veïns |
|---|---|---|---|
| x_eq (n₁) | 20,9662472251 | 13,2415932536 | n = 12: 19,987; n = 13: 22,552 |
| x* estable | 18,7460888219 | 11,5047241273 | n = 11: 17,502; n = 12: 19,987 |
| x* inestable | 0,0863484912 | 1,1803225529 | n = 0: 0; n = 1: 0; n = 2: 0,693 |

Conseqüència: els equilibris exactes no tenen contrapartida entera. Són artefactes de la continuació gamma, no punts fixos d'un recompte discret. Una dinàmica amb n enter seria discontínua, amb salts a cada enter; la llei contínua és un suavitzat que cal declarar com a tal.

En A = 10¹²² el quadre s'inverteix: un pas enter canvia ln Γ en ~ln n₁ ≈ 275,3, és a dir, un relatiu de 2,75 × 10⁻¹²⁰ — negligible. La discretització és irrellevant en la calibració cosmològica i decisiva en els equilibris de petita escala. És exactament aquí on la v4 fa les seves afirmacions més fortes — dos equilibris, llindar λ — i és aquí on la hipòtesi de n continu menys se sosté com a recompte. O bé es declara n continu per convenció, acceptant que els equilibris són de la continuació, o bé es construeix una dinàmica de salts enters i es verifica què en sobreviu.

## 6. Termodinàmica: quin horitzó?

Les mateixes expressions formals dels arxius base són E_H = c⁴R_H/(2G_N), S_BH = k_BπR_H²c³/(ℏG_N), V_H = 4πR_H³/3. Per a un forat negre de Schwarzschild, R_H = R_S i T_H = ℏc/(4πk_BR_H); la primera llei estàndard es tanca en aquestes variables sense terme de pressió, i no se'n dedueix w = 1/3. Per a l'horitzó cosmològic de de Sitter pur, amb T_GH = ℏc/(2πk_BR_H), imposar formalment dE_H = T_GHdS_BH − P_caminho dV_H dóna P_caminho/ρ_H = 1/3. Aquesta pressió és formal i depèn de l'energia, la temperatura, el volum i la convenció adoptats; no és una pressió local física establerta, ni demostra radiació o una equació d'estat. Per al contingut de buit de de Sitter, p_dS = −ρ_H i w = −1. No s'han de barrejar les dues identificacions d'horitzó.

La coherència horitzó/termodinàmica — Schwarzschild contra de Sitter, factor 2 de Gibbons–Hawking, terme de treball — va quedar registrada en el memoràndum, no reexaminada en la reauditoria. Abans de qualsevol compte nou, cal fixar quin horitzó s'utilitza en cada equació i quina definició d'energia, temperatura i volum l'acompanya. Sense això, la llei dinàmica i la termodinàmica poden estar parlant d'objectes diferents sota el mateix símbol R_H.

## 7. El que està exclòs

La interpretació dels equilibris estables com a romanents de massa de Planck de matèria fosca, amb pic d'ones gravitatòries induïdes a ~56 Hz, va ser rebutjada el 2026-12-04 i no forma part d'aquest projecte. No es reviu aquí, ni com a hipòtesi secundària: no hi ha, en els càlculs verificats, cap base per associar els equilibris a romanents, a matèria fosca o a un senyal gravitatori.

## 8. Una cadena de resultats no produeix, per si, una teoria cosmològica

Convé descompondre la pregunta en plans condicionals: (i) existir un recompte de microestats que la funció gamma representi; (ii) que aquest recompte sigui l'entropia de Bekenstein–Hawking; (iii) que la llei dinàmica postulada descrigui un horitzó real; (iv) que els equilibris de la llei corresponguin a estats o èpoques de l'Univers; (v) que hi hagi observacions que distingeixin aquesta proposta d'altres calibracions. L'evidència per a un pla no substitueix l'evidència per a un altre. El producte d'aquestes etapes només seria una teoria quantitativa si cada terme fos estimat per a definicions i condicions representatives, amb dependències i incerteses tractades. El material examinat aquí no proporciona cap base per afirmar una dinàmica cosmològica, un recompte de microestats o una transició d'horitzons.

Un paràmetre anomenat λ en aquest model exigeix una cautela particular: representa el pes del recompte de volum en la llei postulada, segons la definició operativa de la prova. No és, per si, una incertesa física, una barra d'error, una constant de la natura o una probabilitat. Per convertir qualsevol llindar d'aquest tipus en una afirmació física caldrien factors addicionals, empíricament o teòricament justificats, i una definició clara del que λ mesura en el món.

## Conclusió

El quadre probatori és asimètric. **Calibració factorial de l'entropia d'àrea: demostrada com a construcció matemàtica, amb residus controlats.** **Inversions, integral dinàmica, equilibris i llindar λ: verificats numèricament i, en el cas de la prova global, auditats sense que s'hi trobés cap error — com a matemàtica condicional.** **Recompte físic de microestats, llei dinàmica d'un horitzó real, equilibris cosmològics i transicions d'horitzons: no demostrats.**

Aquesta conclusió no és una prova d'impossibilitat. És una delimitació del que els càlculs permeten afirmar. La hipòtesi mereix investigació perquè la correspondència és matemàticament nítida i els càlculs són verificables; però «matemàticament coherent» no significa «físicament veritable», i «ajust proper» no significa «mecanisme demostrat». El progrés decisiu depèn d'una definició operativa de n, del tractament de la integralitat, d'un origen independent per a N_volume, d'una llei derivada i de la confrontació amb observacions.

---

## Fonts primàries examinades

Les interpretacions anteriors van ser contrastades amb les fonts següents. Quan l'accés al text íntegre era limitat, l'anàlisi restringeix les afirmacions al material efectivament examinat, sense omplir llacunes per inferència.

1. **Correspondència Combinatòria entre Horitzó i Entropia, revisió v4.** «Análise em três partes, revisão 4» i «Cálculo em equações, revisão 4», docs/current/analysis-v4.md i calculations-v4.md al repositori del projecte, amb els PDF corresponents. Fonts de les identitats especials: NIST DLMF, Stirling (https://dlmf.nist.gov/5.11), producte d'Euler (https://dlmf.nist.gov/5.8.E2) i digamma (https://dlmf.nist.gov/5.4.E14).
2. **Reauditoria independent v4, 5 de desembre de 2026.** Verificació amb mpmath a 50 i 80 dígits de les inversions, de la integral dinàmica, dels equilibris, del llindar λ, de la prova global de Q‴ > 0, de la certificació d'intervals i de la discretització de n. Informe local de treball; els valors citats aquí van ser recomputats en aquesta auditoria.
3. **Jacobson, T.** “Introductory Lectures on Black Hole Thermodynamics.” (https://www.physics.umd.edu/grt/taj/776b/lectures.pdf). Convencions de termodinàmica de forats negres; fonamenta identitats i convencions, no valida el model dinàmic postulat.
4. **Myung, Y. S. (2007).** “Thermodynamics of Schwarzschild-de Sitter black hole.” arXiv:0712.3315 (https://arxiv.org/abs/0712.3315). Discussió de normalització i energia en horitzons cosmològics.
5. **Bekenstein, J. D. (1973).** “Black holes and entropy.” *Physical Review D* 7, 2333–2346. DOI: [10.1103/PhysRevD.7.2333](https://doi.org/10.1103/PhysRevD.7.2333). Origen de l'entropia d'àrea; citat com a font de la fórmula calibrada, no com a validació de la correspondència factorial.
6. **Hawking, S. W. (1975).** “Particle creation by black holes.” *Communications in Mathematical Physics* 43, 199–220. DOI: [10.1007/BF02345020](https://doi.org/10.1007/BF02345020). Temperatura de Hawking; citat com a font de la termodinàmica d'horitzons.

## Límits d'aquesta anàlisi

Aquesta és una síntesi independent i delimitada, no una revisió sistemàtica ni una reanàlisi completa dels documents històrics del projecte. Es van examinar directament els textos v4 i la reauditoria del 5 de desembre de 2026, dins els límits explicitats per a cada punt. No van ser reaudits els PDF històrics v2–v5 de l'arxiu, l'script src/equilibrium_checks.py, el temps d'arribada a la vora T − τ₀ ≈ 0,07237702458, ni les arrels d'exemple per a λ = 0,5 i λ = 1,4. La coherència horitzó/termodinàmica no va ser reexaminada aquí. Totes les conclusions han de romandre condicionals als límits matemàtics i modelístics descrits. El nom informal «Universo Fatorial» designa el mateix projecte en notes de treball; el nom del projecte és Correspondència Combinatòria entre Horitzó i Entropia.
