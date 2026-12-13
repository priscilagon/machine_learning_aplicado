# Gabarito · Questão 11 · Aula 11: Métricas de classificação: matriz de confusão, AUC e custo

> Enunciado: [`atividades_avaliativas/notebook_iris/questao11_metricas_de_classificacao_matriz_de_confusao_auc.md`](../../../atividades_avaliativas/notebook_iris/questao11_metricas_de_classificacao_matriz_de_confusao_auc.md).
> Aceite redações equivalentes e respostas corretas com raciocínio diferente do indicado. Em questões de cálculo, dê pontuação parcial a desenvolvimento correto com erro de arredondamento.

A matriz de confusão da regressão logística na validação (30 flores) é mostrada abaixo. No exercício de custo, o notebook usou valores **hipotéticos**: um falso negativo (virginica não encontrada) custa 5 e um falso positivo custa 1.

**Dados do notebook (Tabela 11.1)**

| Classe real | Previsto: setosa | Previsto: versicolor | Previsto: virginica |
|---|---|---|---|
| setosa | 10 | 0 | 0 |
| versicolor | 0 | 9 | 1 |
| virginica | 0 | 1 | 9 |

## Itens e respostas esperadas

**a)** Para a classe versicolor, determine VP, FN, FP e VN e calcule precisão, recall e F1. *(3 pontos)*

> **Resposta esperada**
> 
> - VP = 9; FN = 1 (versicolor prevista como virginica); FP = 1 (virginica prevista como versicolor); VN = 30 − 9 − 1 − 1 = **19**.
> - Precisão = 9/(9+1) = **0,900**; recall = 9/(9+1) = **0,900**; F1 = **0,900**.

**b)** Calcule a acurácia global e explique a diferença entre média macro e média ponderada. *(2 pontos)*

> **Resposta esperada**
> 
> - Acurácia = (10 + 9 + 9) / 30 = 28/30 = **0,933**.
> - **Macro**: média simples entre as espécies (cada uma pesa igual). **Ponderada**: pesa pelo número de flores de cada espécie. Aqui são iguais porque as classes são balanceadas (10 flores cada).

**c)** A AUC macro (OvR) foi 0,993 para o k-NN e 0,950 para a árvore. O que a AUC mede? Por que ela não depende de um limiar? *(2 pontos)*

> **Resposta esperada**
> 
> - A AUC mede o quanto o modelo **ordena** os casos (positivos com probabilidade maior que negativos): 1 = ordenação perfeita; 0,5 = acaso.
> - Ela resume o desempenho em **todos** os limiares possíveis.

**d)** Com custo 5 por FN e 1 por FP, calcule o custo total nos limiares 0,50 (2 FN e 1 FP) e 0,70 (6 FN e 0 FP). Qual é o limiar teórico FP/(FP + FN)? *(3 pontos)*

> **Resposta esperada**
> 
> - 0,50: 2 × 5 + 1 × 1 = **11**. 0,70: 6 × 5 + 0 = **30**. O limiar 0,50 é muito melhor que o 0,70.
> - Limiar teórico (probabilidades perfeitas): custo FP / (custo FP + custo FN) = 1/(1 + 5) = **0,167**.
> - O notebook escolheu 0,25 por validação cruzada (desempate pelo mais próximo do teórico): aplicado à validação, deu custo 4 contra 6 do limiar 0,50 (Tabela 11.7).

**Total: 10 pontos.**
