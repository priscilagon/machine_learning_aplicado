# Aula 6 — Interprete o modelo pronto (regressão linear)

**Tipo:** formativa · **Formato:** individual, até 3 linhas por pergunta · **Valor:** 10 pontos (prática da equipe) · use **unidades** e **números**

## Atividade individual

Um modelo foi ajustado com 5 estudantes: **nota = 2,2 + 0,6 × horas de estudo**.
Métricas no teste: MAE = 0,64 · RMSE = 0,69 · R² = 0,60. Baseline (prever sempre a média): MAE = 0,80 · RMSE = 1,10 · R² = 0.

1. O que significa o coeficiente 0,6?
2. Qual a nota prevista para 4 horas de estudo?
3. O modelo é melhor que o baseline? Por quê?
4. Cite uma limitação.

## Desafio (opcional): remover uma variável e comparar
Com o conjunto *Diabetes* do scikit-learn e `LinearRegression`, calcule MAE, RMSE e R² no teste (mesma divisão, `random_state=42`) para: todas as 10 variáveis; sem `bmi`; sem `s5`; sem `sex`; sem `age`; só `bmi`. Qual remoção piora mais? Qual quase não muda?

## Prática da equipe (entrega no notebook 03)

| Critério | O que se espera | Pontos |
|---|---|:--:|
| Baseline | `DummyRegressor` ou `DummyClassifier` treinado e interpretado | 3 |
| Primeiro modelo | `LinearRegression` (ou baseline) com `fit`, `predict` e métricas corretas | 3 |
| Tabela de experimentos | Modelo, parâmetros, semente e métrica registrados | 2 |
| Interpretação | Coeficientes e métricas explicados com cuidado | 2 |
