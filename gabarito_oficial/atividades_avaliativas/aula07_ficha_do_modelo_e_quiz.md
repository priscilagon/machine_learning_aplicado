# Gabarito — Aula 7

## Quiz formativo

| Questão | Resposta | Por quê |
|---|:-:|---|
| Q1 | **B** | A reta passa de 1 e fica abaixo de 0 |
| Q2 | **D** | Sigmoide: entre 0 e 1 |
| Q3 | **C** | 0,43 < 0,5, então classe 0 |
| Q4 | **C** | `exp(coef)` multiplica as chances |
| Q5 | **A** | Acurácia sozinha engana em classes raras |

## Exemplo de ficha preenchida (Breast Cancer)

| Campo | Conteúdo de referência |
|---|---|
| Objetivo | Prever se um exame indica tumor maligno (1) ou benigno (0) |
| Dados | 569 exames, 30 features; 455 de treino e 114 de teste (UCI, via scikit-learn) |
| Pré-processamento | `StandardScaler` ajustado só no treino, dentro de um `Pipeline` |
| Parâmetros | `LogisticRegression(max_iter=1000)`, limiar 0,5, `random_state=42` |
| Métrica | Acurácia 0,965 (baseline 0,632); 39 de 42 malignos encontrados |
| Limitações | 3 malignos perdidos; base única; uso didático, não substitui diagnóstico |

**Pontuação formativa sugerida:** 6 campos (6) · baseline (2) · limitações honestas (2).

## Cálculos e saídas da aula

| Item | Resultado |
|---|---|
| Previsão da reta (1, 10 e 12 horas) | −0,13 · 1,13 · 1,41: fora de 0 a 1 |
| Regressão logística, horas de estudo | b₁ = 1,302 · b₀ = −7,159 · razão de chances 3,67 · p = 0,5 em 5,5 h |
| Probabilidades 3, 5, 6 e 8 horas | 0,037 · 0,343 · 0,657 · 0,963 |
| Matriz de confusão (limiar 0,5) | VN 71 · FP 1 · FN 3 · VP 39 · acurácia 0,965 |
| Baseline (sempre benigno) | Acurácia 0,632 |
| Limiares 0,3 / 0,5 / 0,7 | Acurácia 0,982 / 0,965 / 0,965 · marcados 42 / 40 / 38 |
| Classes raras (baseline, sem peso, *balanced*) | Recall 0 / 0,417 / 0,75 · acurácia 0,952 / 0,968 / 0,808 |
