# Questão 17 · Aula 17: Redução de dimensionalidade: PCA e t-SNE

> **Notebook:** [`ML_Aplicado_Iris_Completo_Aulas_1_a_20.ipynb`](../../notebooks/iris/ML_Aplicado_Iris_Completo_Aulas_1_a_20.ipynb) · **Consulte:** Células 17.1 a 17.4; Tabelas 17.1 a 17.5.
> Cada questão vale **10 pontos**.

O PCA foi aplicado às 4 medidas padronizadas. A tabela mostra a variância e as cargas (loadings). Ao usar 1, 2, 3 e 4 componentes como entrada da regressão logística, a acurácia em validação cruzada foi 0,917; 0,917; 0,958 e 0,958. A confiabilidade da vizinhança (trustworthiness) do t-SNE foi 0,981; 0,990 e 0,987 para perplexity 5, 20 e 40.

**Dados do notebook (Tabela 17.1)**

| Componente | Variância (%) | Acumulada (%) | Carga comp_sepala | Carga larg_sepala | Carga comp_petala | Carga larg_petala |
|---|---|---|---|---|---|---|
| PC1 | 72,77 | 72,77 | 0,522 | −0,263 | 0,581 | 0,566 |
| PC2 | 23,03 | 95,80 | 0,372 | 0,926 | 0,021 | 0,065 |
| PC3 | 3,68 | 99,48 | — | — | — | — |
| PC4 | 0,52 | 100,00 | — | — | — | — |

## Itens

**a)** Quantos componentes são necessários para manter pelo menos 99% da variância? O que se perde ao resumir as 4 medidas em 2 componentes? *(2 pontos)*

**b)** Interprete PC1 e PC2 a partir das cargas. *(3 pontos)*

**c)** Cite três cuidados ao usar o t-SNE. Escolher a perplexity 20 só porque a trustworthiness foi maior é suficiente? *(2 pontos)*

**d)** Na tabela da "maldição da dimensionalidade", a razão (maior − menor)/menor das distâncias cai de 289,739 (2 dimensões) para 0,158 (1.000 dimensões). O que isso significa para métodos baseados em distância? *(3 pontos)*

