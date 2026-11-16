# Questão 10 · Aula 10: SVM, kernels, parâmetro C e prova prática

> **Notebook:** [`ML_Aplicado_Iris_Completo_Aulas_1_a_20.ipynb`](../../notebooks/iris/ML_Aplicado_Iris_Completo_Aulas_1_a_20.ipynb) · **Consulte:** Células 10.1 a 10.3; Tabelas 10.1 a 10.4.
> Cada questão vale **10 pontos**.

Em dados artificiais em formato de luas (Célula 10.1), o SVM linear teve acurácia de validação 0,856 e o RBF 0,933. Nas íris, a varredura de kernel e C está resumida abaixo. Na prova prática simulada com a base Wine (178 vinhos), o baseline teve 0,389 e o modelo escolhido, a regressão logística, teve 0,972 no teste.

**Dados do notebook (Tabela 10.2, trechos)**

| Kernel | C | Acurácia treino | Acurácia validação | Vetores de suporte |
|---|---|---|---|---|
| poly | 0,1 | 0,833 | 0,800 | 66 |
| poly | 10 | 0,989 | 0,967 | 20 |
| poly | 100 | 0,989 | 0,967 | 12 |
| linear | 100 | 0,989 | 0,900 | 10 |

## Itens

**a)** O que o parâmetro C controla? Use o número de vetores de suporte e as acurácias das linhas `poly` para ilustrar. *(2 pontos)*

**b)** Por que o kernel RBF superou o linear nos dados em formato de lua? Por que esses dados não provam que o RBF é melhor para as íris? *(2 pontos)*

**c)** Por que o notebook diz que as diferenças entre kernels na validação das íris "não são conclusivas"? O que usar no lugar de uma única validação? *(3 pontos)*

**d)** Liste, na ordem, os passos do fluxo da prova prática simulada (Wine) e explique por que o resultado 0,972 no teste é confiável. *(3 pontos)*

