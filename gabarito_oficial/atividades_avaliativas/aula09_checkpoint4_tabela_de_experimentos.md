# Gabarito — Aula 9

## Cálculos e conceitos

| Item | Resposta |
|---|---|
| Maioria de 25 modelos, 60% cada, erros independentes | **0,846** (101 modelos: 0,979) |
| Fração de exemplos distintos num *bootstrap* de 455 | 1 − (1 − 1/455)^455 = **0,6325** (≈ 63,2%) |
| Fora da amostra (*out-of-bag*), em média | ≈ 36,8% |
| Variáveis sorteadas por divisão (30 variáveis, `"sqrt"`) | √30 ≈ 5,5: **5 variáveis** |
| Soma das `feature_importances_` | 1 |
| Hiperparâmetros principais | `n_estimators`, `max_depth`, `min_samples_leaf` |

## Resultados de referência (Breast Cancer, 114 de teste, `random_state=42`)

| Item | Resposta |
|---|---|
| Árvore única: treino e teste | 1,000 e 0,930 (recall 0,905) |
| Random Forest 200 árvores: treino e teste | 1,000 e 0,965 (VN 72, FP 0, FN 4, VP 38) |
| Maior importância na floresta | `worst perimeter`: 0,148 |
| Maior importância na árvore única | `worst perimeter`: 0,727 |
| Diabetes: R² de teste da floresta e da árvore | 0,440 e 0,061 |
| *Out-of-bag* da floresta | 0,954 |

## Rubrica (10 pontos)
Modelos comparáveis **3** · tabela **2** · importância das variáveis **3** · cuidados e suspeitas **2**.

Sinais de acerto no parágrafo: cita valores de importância e os liga ao problema; lembra que importância **não é causa**; menciona variáveis correlacionadas que dividem a importância, ou o risco de vazamento. Sinal de problema: escolher `max_depth`/`n_estimators` olhando o teste.
