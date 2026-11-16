# Questão 15 · Aula 15: Escolha de k e interpretação dos clusters

> **Notebook:** [`ML_Aplicado_Iris_Completo_Aulas_1_a_20.ipynb`](../../notebooks/iris/ML_Aplicado_Iris_Completo_Aulas_1_a_20.ipynb) · **Consulte:** Células 15.1 a 15.3; Tabelas 15.1 a 15.4.
> Cada questão vale **10 pontos**.

O notebook comparou k de 2 a 8 e depois descreveu os grupos para k = 3. Abaixo, os critérios para k = 2, 3 e 4 e a tabela de contingência entre grupos e espécies.

**Dados do notebook (Tabelas 15.1 e 15.3)**

| k | Inércia | Silhueta | Davies-Bouldin | Grupo → espécies |
|---|---|---|---|---|
| 2 | 223,732 | 0,580 | 0,598 | — |
| 3 | 140,966 | 0,459 | 0,835 | G1: 50 setosa \| G2: 39 versicolor, 14 virginica \| G3: 11 versicolor, 36 virginica |
| 4 | 114,618 | 0,385 | 0,873 | — |

## Itens

**a)** Qual k a silhueta aponta como o melhor? Por que o notebook escolheu k = 3? Qual a lição? *(3 pontos)*

**b)** Calcule a pureza do agrupamento com k = 3, rotulando cada grupo pela espécie majoritária. *(2 pontos)*

**c)** A inércia de k = 2 para k = 3 caiu quanto? E de 3 para 4? Por que a inércia sozinha não serve para escolher k? *(2 pontos)*

**d)** Sem padronizar, o ARI foi 0,730 e a silhueta 0,553; com padronização, 0,620 e 0,459. Explique por que padronizar piorou e qual cuidado geral decorre disso. *(3 pontos)*

