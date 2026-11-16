# Questão 12 · Aula 12: Métricas de regressão e validação cruzada

> **Notebook:** [`ML_Aplicado_Iris_Completo_Aulas_1_a_20.ipynb`](../../notebooks/iris/ML_Aplicado_Iris_Completo_Aulas_1_a_20.ipynb) · **Consulte:** Células 12.1 a 12.3; Tabelas 12.1 a 12.5.
> Cada questão vale **10 pontos**.

O notebook calculou MAE = 0,1739, RMSE = 0,2331 e R² = 0,9824 para a regressão da validação, e mostrou cinco linhas do cálculo (erro = real − previsto: −0,161; 0,001; 0,028; −0,274; 0,012). Também repetiu 100 divisões treino/validação do k-NN.

**Dados do notebook (Tabela 12.3: acurácia do k-NN em 100 divisões)**

| Estatística | Valor |
|---|---|
| Média | 0,945 |
| Desvio-padrão | 0,038 |
| Mínimo | 0,833 |
| Máximo | 1,000 |
| Amplitude (máx − mín) | 0,167 |

## Itens

**a)** Com os cinco erros mostrados, calcule o MAE e o RMSE dessas cinco flores. Por que o RMSE é maior que o MAE? *(3 pontos)*

**b)** Interprete R² = 0,982 e explique como ele é calculado a partir das somas de quadrados. *(2 pontos)*

**c)** Na tabela, a acurácia do k-NN variou de 0,833 a 1,000. Quantas flores a mais ou a menos isso representa em 30? Que lição o notebook tira? *(2 pontos)*

**d)** Na validação cruzada de 5 dobras (120 flores), a logística teve acurácia média 0,958 (desvio 0,029) e o k-NN 0,925 (desvio 0,019); na validação única, o k-NN tinha 0,967. O que isso mostra? Quantas flores há em cada dobra? *(3 pontos)*

