# Questão 09 · Aula 9: Random Forest

> **Notebook:** [`ML_Aplicado_Iris_Completo_Aulas_1_a_20.ipynb`](../../notebooks/iris/ML_Aplicado_Iris_Completo_Aulas_1_a_20.ipynb) · **Consulte:** Células 9.1 a 9.3; Tabelas 9.1 a 9.6.
> Cada questão vale **10 pontos**.

A floresta escolhida tem 200 árvores e `min_samples_leaf` = 8 (acurácia OOB 0,978; validação 0,933). Árvores individuais treinadas em 100 amostras bootstrap tiveram acurácia média de validação 0,911, pior 0,767 e melhor 0,967. Na regressão do comprimento da pétala, a floresta teve R² 0,983 e a regressão linear 0,982.

**Dados do notebook (Tabela 9.5: importância média e desvio entre árvores)**

| Medida | Importância média | Desvio entre árvores |
|---|---|---|
| larg_petala | 0,440 | 0,356 |
| comp_petala | 0,419 | 0,355 |
| comp_sepala | 0,136 | 0,233 |
| larg_sepala | 0,006 | 0,021 |

## Itens

**a)** Explique, em suas palavras, como a floresta é construída (duas fontes de aleatoriedade) e por que ela é mais estável que uma árvore sozinha. Use as acurácias do enunciado. *(3 pontos)*

**b)** O que é a acurácia OOB e por que ela é útil? Qual fração aproximada das amostras fica fora de cada bootstrap? *(3 pontos)*

**c)** Na regressão, a floresta (R² 0,983) mal supera a regressão linear (0,982). Qual modelo você escolheria e por quê? Qual limitação da floresta de regressão o notebook menciona? *(2 pontos)*

**d)** A importância de `larg_petala` (0,440) tem desvio de 0,356 entre as árvores. O que esse desvio alto indica? *(2 pontos)*

