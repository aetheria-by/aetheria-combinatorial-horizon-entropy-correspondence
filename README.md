# Combinatorial Horizon-Entropy Correspondence

**Aetheria · investigação matemática exploratória**

Este projeto examina uma correspondência matemática entre a entropia de área de Bekenstein–Hawking e a função gama, além de estudar uma lei hipotética para a evolução do raio de um horizonte. “Correspondência” descreve aqui uma parametrização matemática, não uma teoria cosmológica confirmada nem uma derivação física de microestados.

## Conteúdo principal

Os documentos comparam três inversões da relação de área, incluindo a calibração aproximada por Lambert $W$ e a definição exata por $\ln\Gamma(n_*+1)=A$. Em seguida, analisam contagens postuladas de superfície e volume, os equilíbrios da equação dinâmica reduzida, a integração temporal e uma família de teste parametrizada por $\lambda$. As provas e os cálculos completos estão nas fontes editáveis.

| Material | Fonte editável | PDF |
|---|---|---|
| Cálculos em equações, revisão 4 | [Markdown](docs/current/calculations-v4.md) | [PDF](docs/current/calculations-v4.pdf) |
| Análise em três partes, revisão 4 | [Markdown](docs/current/analysis-v4.md) | [PDF](docs/current/analysis-v4.pdf) |
| Nota sobre dinâmica, fronteira e equilíbrios | [Markdown](notes/dynamics-boundary-equilibria.md) | — |
| Checagens numéricas selecionadas | [Script Python](src/equilibrium_checks.py) | — |

## Arquivo histórico

O [índice do arquivo histórico](docs/history/README.md) reúne as 22 versões enviadas e a [reconstrução separada da primeira formulação](docs/history/primeira-formulacao-reconstrucao-historica.pdf), cuja data original não foi estabelecida — 23 arquivos ao todo: 1 reconstrução + 11 sem número de revisão declarado + 2 v2 + 1 v3 + 6 v4 + 2 v5. A ordem é: reconstrução primeiro, depois os sem número declarado, ordenados apenas pelo carimbo de geração dos PDFs de origem, como conveniência de arquivo e não como data confirmada de revisão, e depois as revisões numeradas v2, v3, v4 e v5. “PDF de origem #” aponta a posição na lista de 22 arquivos recebidos, não é um número de versão. As edições históricas preservam o conteúdo matemático das fontes e não substituem os documentos atuais.

Os documentos principais foram revisados em 3 de dezembro de 2026. O texto técnico está em português. O script reproduz alguns valores numéricos, não substitui as demonstrações analíticas e não valida uma interpretação física.

## Versão atual

Os arquivos principais são a **revisão 4, de 3 de dezembro de 2026**. São mais completos que os PDFs v5 de 25 de novembro de 2026 — não use a v5 como referência principal.

## Estrutura do repositório

```
.
├── README.md
├── requirements.txt
├── docs/
│   ├── current/
│   │   ├── calculations-v4.md
│   │   ├── calculations-v4.pdf
│   │   ├── analysis-v4.md
│   │   └── analysis-v4.pdf
│   └── history/
│       ├── README.md
│       ├── primeira-formulacao-reconstrucao-historica.pdf
│       └── [22 PDFs reformulados]
├── notes/
│   └── dynamics-boundary-equilibria.md
└── src/
    └── equilibrium_checks.py
```

- `docs/current/` — os documentos principais, revisão 4, em Markdown editável e em PDF. Comece por aqui.
- `docs/history/` — arquivo histórico, 23 arquivos ao todo. Índice em `docs/history/README.md`. Não substitui a série atual; para a interpretação vigente, consulte os limites de interpretação neste README.
- `notes/dynamics-boundary-equilibria.md` — nota sobre dinâmica, fronteira e equilíbrios: dois equilíbrios exatos contra um único equilíbrio aproximado, com contagem global demonstrada.
- `src/equilibrium_checks.py` — checagens numéricas selecionadas. Reproduz raízes, inclinações e um coeficiente de fronteira.
- `requirements.txt` — dependência do script: `mpmath`.

## Como reproduzir as checagens numéricas

```bash
pip install -r requirements.txt
python src/equilibrium_checks.py
```

O script usa 70 dígitos internos e reproduz valores numéricos selecionados. Não é uma simulação física, não substitui as demonstrações analíticas e não valida uma interpretação física.

## Limites de interpretação

- **Contagem de estados:** $\Omega=\Gamma(n+1)$ é uma hipótese escolhida para calibrar a entropia. Para $n$ não inteiro, $\Gamma$ é uma continuação matemática do fatorial, não uma contagem automaticamente derivada de microestados.
- **Velocidade do horizonte:** $|dR_H/dt|$ é a taxa de mudança de um raio geométrico de horizonte. Mesmo quando excede $c$, não deve ser interpretada automaticamente como velocidade local de matéria ou de um observador.
- **Escalas de tempo:** o valor de aproximadamente $275{,}3\,t_P$ é uma escala **instantânea** calculada a partir da taxa inicial no exemplo $A_0=10^{122}$. É distinto da integração estimada em aproximadamente $1{,}86\times10^4\,t_P$ para o intervalo escolhido entre $x_0$ e $x_f=10^{10}$. Esse intervalo não é o tempo total até o equilíbrio estável, que diverge no modelo; se interpretado como história cósmica física, a escala integrada continua incompatível com a evolução cosmológica observada.
- **Energia e termodinâmica de horizonte:** $E_H=c^4R_H/(2G)$ pode coincidir com a energia de Misner–Sharp em contextos FRW apropriados, por exemplo na esfera do horizonte aparente, mas isso não torna a expressão uma energia universal para qualquer horizonte. A temperatura e a relação de primeira lei usadas para Schwarzschild e para de Sitter são diferentes. Qualquer pressão ou termo de trabalho deve ser tratado como formal até que horizonte, energia, entropia, temperatura, volume e termos de trabalho sejam definidos de modo mutuamente consistente. Veja [Cai e Kim](https://arxiv.org/abs/hep-th/0501055) para a formulação termodinâmica no horizonte aparente FRW.
- **Segunda lei generalizada:** a queda de $S_{fat}$ em uma trajetória da lei postulada é uma tensão do modelo. Não demonstra, por si só, violação da segunda lei generalizada, pois o balanço total de entropia, incluindo matéria e horizonte, não foi estabelecido.
- **Parâmetro $\lambda$:** o limiar e a coalescência de equilíbrios são resultados matemáticos da família de equações assumida. $\lambda$ não é uma incerteza física medida, e o teste não demonstra uma transição cosmológica real.

Os resultados são condicionais às definições e leis postuladas. Não se afirma que a hipótese foi comprovada, que os equilíbrios sejam remanescentes físicos ou que o modelo descreva a evolução do Universo real.

## Referências de apoio

As fontes matemáticas e as convenções de horizonte são discutidas nos documentos, com referências ao [NIST Digital Library of Mathematical Functions](https://dlmf.nist.gov/5.11), às notas de [Jacobson sobre termodinâmica de buracos negros](https://www.physics.umd.edu/grt/taj/776b/lectures.pdf), ao estudo de [Myung sobre termodinâmica de Schwarzschild–de Sitter](https://arxiv.org/abs/0712.3315) e ao artigo de [Cai e Kim sobre o horizonte aparente FRW](https://arxiv.org/abs/hep-th/0501055). Essas fontes apoiam identidades e convenções, não validam a lei dinâmica proposta neste projeto.

