# Rubrica do projeto final (10 entregas × 10 pontos)

A nota do projeto é a **média das 10 entregas** (cada uma de 0 a 10). Na Aula 20 há ainda a **participação individual** (autoavaliação e avaliação entre pares). Os níveis de desempenho (100%, 75%, 50%, 25%, 0%) são aplicados a cada critério.

| Nº | Entrega | Onde ficam | Fase |
|---|---|---|---|
| 1 | Problema e Canvas de Projeto de ML | `docs/01_canvas_projeto_ml.md` | Definição do problema |
| 2 | Dados, licença, dicionário e LGPD | `docs/02_dicionario_de_dados.md`, `docs/05_lgpd_e_etica.md` | Coleta de dados |
| 3 | Análise exploratória dos dados | `notebooks/01_exploracao.ipynb` | Exploração |
| 4 | Pré-processamento e pipeline sem vazamento | `notebooks/02_preprocessamento.ipynb`, `docs/03_diario_de_transformacoes.md` | Preparação dos dados |
| 5 | Baseline e comparação de modelos | `notebooks/03_modelagem.ipynb`, `docs/04_tabela_de_experimentos.csv` | Modelagem |
| 6 | Avaliação com validação cruzada e métricas | `notebooks/04_avaliacao.ipynb` | Avaliação |
| 7 | Overfitting e ajuste de hiperparâmetros | `notebooks/04_avaliacao.ipynb` | Avaliação |
| 8 | Interpretação, análise de erros e limitações | `notebooks/04_avaliacao.ipynb`, `reports/relatorio.md` | Interpretação |
| 9 | Agrupamento com K-Means e PCA | `notebooks/05_nao_supervisionado.ipynb` | Aprendizado não supervisionado |
| 10 | Reprodutibilidade, relatório e apresentação | `README.md`, `reports/`, `docs/06_checklist_reprodutibilidade.md` | Comunicação |

## Entrega 1 — Problema e Canvas de Projeto de ML

**O que fazer:** Escolha um problema real (preferencialmente ligado à sua região ou área de interesse) que possa ser resolvido com Machine Learning. Preencha o Canvas de Projeto de ML: pergunta de negócio, tipo de problema (classificação, regressão ou agrupamento), variável-alvo, usuários e decisões afetadas, critério de sucesso mensurável, baseline e riscos.

**Entregável:** Canvas de Projeto de ML (1 página) e parágrafo de justificativa.

| Critério | Pontos |
|---|:--:|
| Problema real, relevante e bem delimitado | 2 |
| Tradução correta para um problema de ML (tipo e variável-alvo) | 2 |
| Critério de sucesso mensurável (métrica, valor, conjunto) | 2 |
| Baseline definido | 2 |
| Riscos e impactos identificados | 2 |
| **Total** | **10** |

## Entrega 2 — Dados, licença, dicionário e LGPD

**O que fazer:** Descreva a base de dados escolhida: fonte, data de coleta, licença, número de linhas e colunas. Construa o dicionário de dados (nome, descrição, tipo, unidade e valores possíveis de cada variável) e analise os aspectos de LGPD: existência de dados pessoais ou sensíveis, finalidade e medidas de proteção.

**Entregável:** Seção “Dados” do relatório e dicionário de dados em tabela.

| Critério | Pontos |
|---|:--:|
| Fonte, licença e características da base documentadas | 3 |
| Dicionário de dados completo e correto | 3 |
| Análise de dados pessoais/sensíveis e da LGPD | 3 |
| Clareza e organização | 1 |
| **Total** | **10** |

## Entrega 3 — Análise exploratória dos dados

**O que fazer:** Realize a análise exploratória: estatísticas descritivas, distribuição das variáveis, valores faltantes, outliers, correlações e, em problemas de classificação, a distribuição das classes. Apresente ao menos quatro gráficos e escreva as conclusões que impactam a modelagem.

**Entregável:** Notebook (seção de EDA) e resumo com pelo menos quatro gráficos interpretados.

| Critério | Pontos |
|---|:--:|
| Estatísticas descritivas e inspeção de qualidade dos dados | 3 |
| Gráficos adequados, legíveis e com título e eixos | 3 |
| Interpretação e conclusões ligadas à modelagem | 3 |
| Organização do código | 1 |
| **Total** | **10** |

## Entrega 4 — Pré-processamento e pipeline sem vazamento

**O que fazer:** Implemente o pré-processamento: tratamento de faltantes e outliers (com justificativa), codificação de categorias e escala. Faça a divisão treino/teste (com `random_state` e, se for o caso, `stratify`) antes de qualquer ajuste e organize as transformações em um `Pipeline` com `ColumnTransformer`. Registre as decisões em um diário de transformações.

**Entregável:** Código do pipeline, diário de transformações e explicação de como o vazamento foi evitado.

| Critério | Pontos |
|---|:--:|
| Tratamento de faltantes e outliers justificado | 2 |
| Codificação e escala adequadas aos tipos de variáveis | 2 |
| Divisão treino/teste correta e reprodutível | 2 |
| Pipeline sem vazamento de dados (fit apenas no treino) | 3 |
| Diário de transformações | 1 |
| **Total** | **10** |

## Entrega 5 — Baseline e comparação de modelos

**O que fazer:** Treine um baseline (por exemplo, `DummyClassifier` ou `DummyRegressor`) e pelo menos dois modelos estudados no curso (por exemplo, regressão linear/logística, k-NN, árvore, Random Forest, SVM). Registre uma tabela de experimentos com modelo, hiperparâmetros, métricas e observações.

**Entregável:** Tabela de experimentos e código de treino.

| Critério | Pontos |
|---|:--:|
| Baseline implementado e interpretado | 2 |
| Dois ou mais modelos adequados ao problema | 3 |
| Tabela de experimentos completa | 3 |
| Comparação justa (mesmos dados e métricas) | 2 |
| **Total** | **10** |

## Entrega 6 — Avaliação com validação cruzada e métricas

**O que fazer:** Avalie os modelos com validação cruzada (indicando média e desvio) e, ao final, no conjunto de teste. Use as métricas coerentes com o critério de sucesso do Canvas. Em classificação, apresente matriz de confusão, precisão, recall e F1; em regressão, MAE, RMSE e R². Justifique a escolha do modelo final.

**Entregável:** Seção “Resultados” com tabelas e gráficos, e justificativa do modelo escolhido.

| Critério | Pontos |
|---|:--:|
| Validação cruzada correta, com média e desvio | 3 |
| Métricas adequadas ao problema e ao critério de sucesso | 3 |
| Matriz de confusão ou análise de resíduos | 2 |
| Escolha fundamentada do modelo final | 2 |
| **Total** | **10** |

## Entrega 7 — Overfitting e ajuste de hiperparâmetros

**O que fazer:** Diagnostique overfitting ou underfitting comparando o desempenho de treino e validação do modelo escolhido. Realize um ajuste de hiperparâmetros com `GridSearchCV` ou `RandomizedSearchCV` e compare antes e depois, informando quantos ajustes foram realizados.

**Entregável:** Código da busca, tabela antes/depois e diagnóstico escrito.

| Critério | Pontos |
|---|:--:|
| Diagnóstico de overfitting/underfitting com evidências | 3 |
| Busca de hiperparâmetros bem configurada (grade, cv, métrica) | 3 |
| Comparação antes e depois | 2 |
| Conclusão e uso correto do conjunto de teste | 2 |
| **Total** | **10** |

## Entrega 8 — Interpretação, análise de erros e limitações

**O que fazer:** Interprete o modelo final: importância das variáveis (coeficientes, importância da árvore/floresta ou importância por permutação). Analise pelo menos cinco erros do modelo e levante hipóteses sobre suas causas. Discuta limitações, riscos de viés e grupos que poderiam ser prejudicados.

**Entregável:** Seção “Interpretação e limitações” com gráfico de importância e tabela de erros analisados.

| Critério | Pontos |
|---|:--:|
| Interpretação das variáveis mais importantes | 3 |
| Análise de erros com hipóteses | 3 |
| Discussão de viés, limitações e impacto | 3 |
| Linguagem acessível | 1 |
| **Total** | **10** |

## Entrega 9 — Agrupamento com K-Means e PCA

**O que fazer:** Aplique o K-Means (com dados padronizados) a variáveis do seu projeto. Escolha k por cotovelo e silhueta, reduza a dimensionalidade com PCA para visualizar os grupos, descreva o perfil de cada cluster, dê um nome (sem estereótipos) e proponha uma aplicação prática para cada grupo.

**Entregável:** Gráficos de cotovelo, silhueta e PCA; tabela de perfis dos clusters; texto de aplicação.

| Critério | Pontos |
|---|:--:|
| Escolha de k justificada (cotovelo e silhueta) | 3 |
| Visualização com PCA e variância explicada | 2 |
| Perfis descritos com estatísticas por cluster | 3 |
| Nomes responsáveis e aplicações plausíveis | 2 |
| **Total** | **10** |

## Entrega 10 — Reprodutibilidade, relatório e apresentação

**O que fazer:** Publique o projeto em um repositório no GitHub com README (problema, dados, instruções de execução, resultados), `requirements.txt`, notebook executável do início ao fim e sementes fixas. Elabore um relatório curto e prepare uma apresentação de 10 minutos para público não técnico, com conclusões, limitações e próximos passos.

**Entregável:** Link do repositório, relatório (PDF ou DOCX) e slides da apresentação.

| Critério | Pontos |
|---|:--:|
| Repositório organizado, README completo e commits coerentes | 3 |
| Reprodutibilidade (requirements, sementes, execução do início ao fim) | 3 |
| Relatório claro, correto e bem estruturado | 2 |
| Apresentação clara, no tempo e para público não técnico | 2 |
| **Total** | **10** |
