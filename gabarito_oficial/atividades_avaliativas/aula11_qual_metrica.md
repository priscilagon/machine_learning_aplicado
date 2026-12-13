# Gabarito — Aula 11

## Métricas calculadas

| Cenário | Acurácia | Precisão | Recall | F1 |
|---|:-:|:-:|:-:|:-:|
| A: triagem de doença | 0,904 | 0,375 | 0,900 | 0,529 |
| B: filtro de spam | 0,945 | 0,968 | 0,750 | 0,845 |
| C: detecção de fraude | 0,991 | 0,300 | 0,600 | 0,400 |

Em C a acurácia é 0,991 e o recall só 0,600: **a acurácia engana**.

## Qual métrica priorizar

| Cenário | Prioridade | Justificativa de referência |
|---|---|---|
| A: triagem | Recall (0,900) | Perder um doente custa mais; a precisão baixa (0,375) gera exames de confirmação |
| B: spam | Precisão (0,968) | Marcar e-mail legítimo como spam custa mais; recall 0,750 é aceitável |
| C: fraude | Recall e F1 (0,600 e 0,400) | Fraude é rara e cara; avaliar o custo da revisão dos 70 alarmes falsos |

## Cinco cenários

| Nº | Métrica | Justificativa de referência |
|:-:|---|---|
| 1 | Recall | Perder um doente custa mais que um exame extra |
| 2 | Precisão | Mover um e-mail legítimo para o spam custa mais que ver um spam |
| 3 | Recall e F1 | Fraude é rara; acurácia engana; os dois erros têm custo |
| 4 | Acurácia | Classes equilibradas e custos iguais (F1 também serve) |
| 5 | MAE ou RMSE | Alvo numérico: não há matriz de confusão (R² também é aceito aqui) |

No cenário 5 é **regressão**: as métricas de classificação não se aplicam.

## Ficha de justificativa (exemplo preenchido, Breast Cancer)

| Campo | Exemplo |
|---|---|
| Critério de sucesso (Fase 1) | Achar ao menos 95% dos tumores malignos |
| Métrica prioritária | Recall da classe maligno |
| Valor obtido | Logística com limiar 0,5: recall 0,929 (3 malignos perdidos) |
| Decisão | Reduzir o limiar para 0,3: recall 0,976 e precisão 0,976 |
| Limitações | 114 exemplos de teste; base única; uso didático, não é diagnóstico |

## Rubrica (10 pontos)
Cálculo das métricas **3** · matriz e relatório **2** · métrica e Fase 1 **3** · cinco cenários **2**. A justificativa deve ligar a métrica ao **custo do erro**.
