**Idiomas:**

| 🇧🇷<br>**[Português](README.md)** | 🇮🇹<br>**[Italiano](README.it.md)** | 🇷🇺<br>**[Русский](README.ru.md)** | <a href="README.sco.md"><img alt="🏴󠁧󠁢󠁳󠁣󠁴󠁿 Scots" src="https://img.shields.io/badge/Scots-0065BF?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCA2MCAzNiI%2BPHJlY3Qgd2lkdGg9IjYwIiBoZWlnaHQ9IjM2IiBmaWxsPSIjMDA2NUJGIi8%2BPHBhdGggZD0iTTAgMCBMNjAgMzYgTTYwIDAgTDAgMzYiIHN0cm9rZT0iI2ZmZiIgc3Ryb2tlLXdpZHRoPSI3Ii8%2BPC9zdmc%2B"></a> | 🇬🇧<br>**[English](README.en.md)** | 🇪🇸<br>**[Català](README.ca.md)** |
|:---:|:---:|:---:|:---:|:---:|:---:|

# Correspondência combinatória entre horizonte e entropia

**Aetheria · investigação matemática exploratória**

Examina este projeto uma correspondência matemática entre a entropia de área de Bekenstein–Hawking e a função gama; estuda, além disso, uma lei hipotética para a evolução do raio de um horizonte. “Correspondência” designa aqui uma parametrização matemática, não uma teoria cosmológica confirmada nem uma derivação física de microestados.

## Conteúdo principal

Três inversões da relação de área comparam-se nos documentos, entre elas a calibração aproximada por Lambert $W$ e a definição exata por $\ln\Gamma(n_*+1)=A$. Em seguida, analisam-se contagens postuladas de superfície e volume, os equilíbrios da equação dinâmica reduzida, a integração temporal e uma família de teste parametrizada por $\lambda$. Nas fontes editáveis encontram-se as provas e os cálculos completos.

| Material | Fonte editável | PDF |
|---|---|---|
| Correspondência combinatória, texto, 2026-12-14 | — | [PDF](docs/current/correspondencia-combinatoria-2026-12-14-texto.pt.pdf) |
| Correspondência combinatória, só cálculo, 2026-12-14 | — | [PDF](docs/current/correspondencia-combinatoria-2026-12-14-calculo.pt.pdf) |
| Cálculos em equações, revisão 4 | [Markdown](docs/current/calculations-v4.md) | [PDF](docs/current/calculations-v4.pdf) |
| Análise em três partes, revisão 4 | [Markdown](docs/current/analysis-v4.md) | [PDF](docs/current/analysis-v4.pdf) |
| Nota sobre dinâmica, fronteira e equilíbrios | [Markdown](notes/dynamics-boundary-equilibria.md) | — |
| Checagens numéricas selecionadas | [Script Python](src/equilibrium_checks.py) | — |

## Arquivo histórico

O [índice do arquivo histórico](docs/history/README.md) reúne as 22 versões enviadas e a [reconstrução separada da primeira formulação](docs/history/primeira-formulacao-reconstrucao-historica.pdf), cuja data original estabelecida não foi — 23 arquivos ao todo: 1 reconstrução + 11 sem número de revisão declarado + 2 v2 + 1 v3 + 6 v4 + 2 v5. Esta é a ordem: primeiro, a reconstrução; depois, os documentos sem número declarado, ordenados apenas pelo carimbo de geração dos PDFs de origem, como conveniência de arquivo, não como data confirmada de revisão; por fim, as revisões numeradas v2, v3, v4 e v5. “PDF de origem #” aponta a posição na lista de 22 arquivos recebidos, não um número de versão. As edições históricas preservam o conteúdo matemático das fontes, mas os documentos atuais não substituem. A revisão 4, de 3 de dezembro de 2026, é histórica; a versão atual é a de 14 de dezembro de 2026. O texto técnico está em português. Alguns valores numéricos o script reproduz; às demonstrações analíticas não substitui, nem valida uma interpretação física.

## Versão atual

A versão atual é a de **14 de dezembro de 2026**, com texto e só cálculo, nos cinco idiomas. É ela a referência principal. A revisão 4, de 3 de dezembro de 2026, e os PDFs v5, de 25 de novembro de 2026, ficam como histórico; não use nenhum deles como referência principal.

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

- `docs/current/` — a versão atual, de 14 de dezembro de 2026, em PDF com texto e só cálculo, nos cinco idiomas; também os documentos da revisão 4, históricos, em Markdown editável e em PDF. Comece pela versão de 2026-12-14.
- `docs/history/` — arquivo histórico, 23 arquivos ao todo. O índice está em `docs/history/README.md`. Este arquivo não substitui a série atual; para a interpretação vigente, consulte os limites de interpretação neste README.
- `notes/dynamics-boundary-equilibria.md` — nota sobre dinâmica, fronteira e equilíbrios: há dois equilíbrios exatos, contra um único equilíbrio aproximado; a contagem global está demonstrada.
- `src/equilibrium_checks.py` — checagens numéricas selecionadas. O script reproduz raízes, inclinações e um coeficiente de fronteira.
- `requirements.txt` — dependência do script: `mpmath`.

## Como reproduzir as checagens numéricas

```bash
pip install -r requirements.txt
python src/equilibrium_checks.py
```

O script trabalha com 70 dígitos internos e reproduz valores numéricos selecionados. Simulação física não é; às demonstrações analíticas não substitui, nem valida uma interpretação física.

## Limites de interpretação

- **Contagem de estados:** Para calibrar a entropia, adotou-se a hipótese $\Omega=\Gamma(n+1)$. Se $n$ não é inteiro, $\Gamma$ é uma continuação matemática do fatorial, não uma contagem automaticamente derivada de microestados.
- **Velocidade do horizonte:** $|dR_H/dt|$ é a taxa de mudança de um raio geométrico de horizonte. Ainda que exceda $c$, não deve ser automaticamente interpretada como velocidade local de matéria ou de um observador.
- **Escalas de tempo:** **Instantânea** é a escala de aproximadamente $275{,}3\,t_P$, calculada a partir da taxa inicial no exemplo $A_0=10^{122}$. Dela difere a integração estimada em aproximadamente $1{,}86\times10^4\,t_P$ para o intervalo escolhido entre $x_0$ e $x_f=10$. Esse intervalo não é o tempo total até o equilíbrio estável, que diverge no modelo; se interpretada como história cósmica física, a escala integrada continua incompatível com a evolução cosmológica observada.
- **Energia e termodinâmica de horizonte:** Em contextos FRW apropriados, por exemplo na esfera do horizonte aparente, $E_H=c^4R_H/(2G)$ pode coincidir com a energia de Misner–Sharp; isso, porém, não torna a expressão uma energia universal para qualquer horizonte. Diferentes são a temperatura e a relação de primeira lei usadas para Schwarzschild e para de Sitter. Qualquer pressão ou termo de trabalho deve ser tratado como formal até que horizonte, energia, entropia, temperatura, volume e termos de trabalho sejam definidos de modo mutuamente consistente. Veja [Cai e Kim](https://arxiv.org/abs/hep-th/0501055) para a formulação termodinâmica no horizonte aparente FRW.
- **Segunda lei generalizada:** A queda de $S_{fat}$ em uma trajetória da lei postulada é uma tensão do modelo. Não demonstra, por si só, violação da segunda lei generalizada, pois não foi estabelecido o balanço total de entropia, incluindo matéria e horizonte.
- **Parâmetro $\lambda$:** O limiar e a coalescência de equilíbrios são resultados matemáticos da família de equações assumida. $\lambda$ não é uma incerteza física medida, e o teste não demonstra uma transição cosmológica real.

Condicionados às definições e leis postuladas estão os resultados. Não se afirma que a hipótese tenha sido comprovada, que os equilíbrios sejam remanescentes físicos ou que o modelo descreva a evolução do Universo real.

## Referências de apoio

Nos documentos discutem-se as fontes matemáticas e as convenções de horizonte, com referências ao [NIST Digital Library of Mathematical Functions](https://dlmf.nist.gov/5.11), às notas de [Jacobson sobre termodinâmica de buracos negros](https://www.physics.umd.edu/grt/taj/776b/lectures.pdf), ao estudo de [Myung sobre termodinâmica de Schwarzschild–de Sitter](https://arxiv.org/abs/0712.3315) e ao artigo de [Cai e Kim sobre o horizonte aparente FRW](https://arxiv.org/abs/hep-th/0501055). Essas fontes apoiam as identidades e convenções; não validam, porém, a lei dinâmica proposta neste projeto.
