# Aula 11 — “Qual métrica?”: calcular a mão e escolher

**Tipo:** formativa · **Formato:** duplas (parte A), individual (parte B) e equipe (entrega) · **Valor:** 10 pontos

## Parte A — Calcular à mão (duplas)
Para cada matriz (dados fictícios; **positivo** = a classe de interesse), calcule **acurácia, precisão, recall e F1**. Qual métrica parece boa e qual esconde um problema? Qual priorizar e por quê?

| Cenário | Total | VP | FP | FN | VN |
|---|--:|--:|--:|--:|--:|
| A: triagem de doença (60 doentes) | 1.000 | 54 | 90 | 6 | 850 |
| B: filtro de spam (200 spams) | 1.000 | 150 | 5 | 50 | 795 |
| C: detecção de fraude (50 fraudes) | 10.000 | 30 | 70 | 20 | 9.880 |

Fórmulas: Acurácia = (VP + VN) ÷ total · Precisão = VP ÷ (VP + FP) · Recall = VP ÷ (VP + FN) · F1 = 2PR ÷ (P + R).

## Parte B — Cinco cenários: escolha a métrica
Escreva **uma frase** ligada ao custo do erro.

| Nº | Cenário | Métrica | Justificativa |
|:-:|---|---|---|
| 1 | Triagem de uma doença rara em exames de rotina | | |
| 2 | Filtro de spam de uma caixa de e-mail corporativa | | |
| 3 | Detecção de fraude: 0,5% de 10.000 transações | | |
| 4 | Controle de qualidade: peças defeituosas ou boas, 50% de cada, custos iguais | | |
| 5 | Prever o preço de imóveis em reais | | |

## Parte C — Entrega da equipe (notebook 04)
Para os modelos do projeto: `confusion_matrix` e `classification_report`; as métricas do baseline; uma **ficha de justificativa** (critério de sucesso da Fase 1, métrica prioritária, valor obtido, decisão, limitações — cite o critério, a métrica, o valor e uma limitação).

| Critério | O que se espera | Pontos |
|---|---|:--:|
| Cálculo das métricas | Acurácia, precisão, recall e F1 corretos, com o baseline | 3 |
| Matriz e relatório | `confusion_matrix` e `classification_report` dos modelos do projeto | 2 |
| Métrica e Fase 1 | Métrica prioritária ligada ao critério de sucesso | 3 |
| Cinco cenários | Métrica e justificativa escrita em cada cenário | 2 |
