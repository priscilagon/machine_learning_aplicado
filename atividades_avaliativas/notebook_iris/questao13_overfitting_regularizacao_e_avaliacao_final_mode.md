# Questão 13 · Aula 13: Overfitting, regularização e avaliação final (modelo da AV2)

> **Notebook:** [`ML_Aplicado_Iris_Completo_Aulas_1_a_20.ipynb`](../../notebooks/iris/ML_Aplicado_Iris_Completo_Aulas_1_a_20.ipynb) · **Consulte:** Células 13.1 a 13.6; Tabelas 13.1 a 13.12.
> Cada questão vale **10 pontos**.

O notebook diagnosticou overfitting numa árvore em problema difícil, demonstrou Ridge e Lasso com 20 colunas de ruído artificiais, comparou modelos por validação cruzada repetida (5 x 3) e abriu o teste uma única vez. Modelos: SVM (busca em grade) 0,972 ± 0,026; Random Forest 0,961 ± 0,033; regressão logística 0,958 ± 0,031 (complexidade 1, a mais simples).

**Dados do notebook (Tabela 13.1, trechos, e Tabela 13.2)**

| Situação | Treino | Validação | Observação |
|---|---|---|---|
| Árvore, profundidade 1 | 0,633 | 0,617 | erra até no treino |
| Árvore, profundidade 6 | 0,890 | 0,725 | gap 0,165 |
| Regressão linear (R², 23 coef.) | 0,984 | 0,941 | ruído incluído |
| Ridge alpha = 10 (R²) | 0,968 | 0,888 | 23 coef. != 0 |
| Lasso alpha = 0,05 (R²) | 0,975 | 0,962 | 9 coef. != 0 |

## Itens

**a)** Diagnostique as profundidades 1 e 6 (underfitting, equilíbrio ou overfitting) e calcule a distância treino − validação de cada uma. *(2 pontos)*

**b)** Por que o Lasso foi melhor que a regressão linear simples e o Ridge (alpha = 10) na demonstração com ruído? Por que isso não significa que o Lasso seja melhor no projeto real? *(3 pontos)*

**c)** A logística (0,958) ficou abaixo do SVM (0,972). Por que o modelo final é mesmo a regressão logística? Aplique a regra "dentro de 1 desvio do melhor". *(3 pontos)*

**d)** No teste, a acurácia foi 0,933 (IC 95% de 0,83 a 1,00). A meta (>= 0,93) foi atingida por qual margem? Por que o teste só pode ser aberto uma vez? *(2 pontos)*

