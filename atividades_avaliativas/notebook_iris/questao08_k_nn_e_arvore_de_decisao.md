# Questão 08 · Aula 8: k-NN e árvore de decisão

> **Notebook:** [`ML_Aplicado_Iris_Completo_Aulas_1_a_20.ipynb`](../../notebooks/iris/ML_Aplicado_Iris_Completo_Aulas_1_a_20.ipynb) · **Consulte:** Células 8.1 a 8.3; Tabelas 8.1 a 8.5.
> Cada questão vale **10 pontos**.

No k-NN, o notebook varreu valores de k e escolheu o maior k entre os empatados. Na árvore escolhida (profundidade 4), as regras foram: `comp_petala <= 2,45` → setosa; senão, `larg_petala > 1,65` → virginica; senão, `comp_petala <= 5,00` → versicolor; senão, `comp_sepala <= 6,15` → versicolor, e virginica caso contrário.

**Dados do notebook (Tabela 8.1)**

| k | Acurácia treino | Acurácia validação |
|---|---|---|
| 1 | 1,000 | 0,900 |
| 15 | 0,967 | 0,967 |
| 25 | 0,922 | 0,900 |

## Itens

**a)** Por que k = 1 tem acurácia 1,000 no treino e só 0,900 na validação? Por que o k-NN exige padronizar as medidas e a árvore não? *(3 pontos)*

**b)** Na raiz, as 90 flores de treino têm 30 de cada espécie. Calcule o Gini da raiz. A primeira divisão isola 30 setosas (nó esquerdo) e deixa 60 flores (30 versicolor e 30 virginica) à direita. Calcule o Gini dos filhos e o Gini ponderado. *(3 pontos)*

**c)** Classifique, pelas regras da árvore: (X) comp_petala 4,0; larg_petala 1,3; comp_sepala 5,6. (Y) comp_petala 5,2; larg_petala 1,5; comp_sepala 6,5. (Z) comp_petala 5,0; larg_petala 1,9; comp_sepala 6,0. *(2 pontos)*

**d)** As importâncias da árvore foram: comp_petala 0,516; larg_petala 0,468; comp_sepala 0,017; larg_sepala 0,000. O que isso diz sobre o uso das medidas? *(2 pontos)*

