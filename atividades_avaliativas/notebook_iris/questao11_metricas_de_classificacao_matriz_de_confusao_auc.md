# Questão 11 · Aula 11: Métricas de classificação: matriz de confusão, AUC e custo

> **Notebook:** [`ML_Aplicado_Iris_Completo_Aulas_1_a_20.ipynb`](../../notebooks/iris/ML_Aplicado_Iris_Completo_Aulas_1_a_20.ipynb) · **Consulte:** Células 11.1 a 11.4; Tabelas 11.1 a 11.7.
> Cada questão vale **10 pontos**.

A matriz de confusão da regressão logística na validação (30 flores) é mostrada abaixo. No exercício de custo, o notebook usou valores **hipotéticos**: um falso negativo (virginica não encontrada) custa 5 e um falso positivo custa 1.

**Dados do notebook (Tabela 11.1)**

| Classe real | Previsto: setosa | Previsto: versicolor | Previsto: virginica |
|---|---|---|---|
| setosa | 10 | 0 | 0 |
| versicolor | 0 | 9 | 1 |
| virginica | 0 | 1 | 9 |

## Itens

**a)** Para a classe versicolor, determine VP, FN, FP e VN e calcule precisão, recall e F1. *(3 pontos)*

**b)** Calcule a acurácia global e explique a diferença entre média macro e média ponderada. *(2 pontos)*

**c)** A AUC macro (OvR) foi 0,993 para o k-NN e 0,950 para a árvore. O que a AUC mede? Por que ela não depende de um limiar? *(2 pontos)*

**d)** Com custo 5 por FN e 1 por FP, calcule o custo total nos limiares 0,50 (2 FN e 1 FP) e 0,70 (6 FN e 0 FP). Qual é o limiar teórico FP/(FP + FN)? *(3 pontos)*

