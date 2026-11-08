# Aula 9 — Checkpoint 4: tabela de experimentos com Random Forest

**Tipo:** formativa — Checkpoint 4 · **Formato:** equipe · **Valor:** 10 pontos

Entregue, na pasta ou repositório da equipe: o notebook, a tabela de experimentos e **um parágrafo**.

1. Treine uma **Random Forest** (`n_estimators`, `max_depth`, `min_samples_leaf`) com a **mesma divisão e semente** dos modelos anteriores. Registre **ao menos dois modelos** na tabela ([`04_tabela_de_experimentos.csv`](../projeto_integrador/docs/04_tabela_de_experimentos.csv)): parâmetros, semente, métrica e observação por linha.
2. Mostre a **importância das variáveis** (`feature_importances_`) e relacione os valores ao problema.
3. No parágrafo, aponte **cuidados e suspeitas**: correlação entre variáveis, vazamento, limites.

## Cálculos individuais
1. Se 25 modelos erram independentemente e cada um acerta 60% das vezes, qual a acurácia da votação por maioria? (Use `scipy.stats.binom`.) E com 101 modelos?
2. Que fração dos exemplos distintos entra, em média, num *bootstrap* de 455 exemplos? E quantos ficam fora (*out-of-bag*)?
3. Com 30 variáveis e `max_features="sqrt"`, quantas variáveis são sorteadas por divisão?
4. Quanto soma `feature_importances_`?

## Rubrica (10 pontos)

| Critério | O que se espera | Pontos |
|---|---|:--:|
| Modelos comparáveis | Ao menos 2 modelos, mesma divisão e semente fixa | 3 |
| Tabela de experimentos | Parâmetros, semente, métrica e observação por linha | 2 |
| Importância das variáveis | Valores citados e relacionados ao problema | 3 |
| Cuidados e suspeitas | Correlação, vazamento ou limites apontados | 2 |
