# Gabarito — Aula 6

## Interpretação do modelo

| Pergunta | Resposta esperada |
|---|---|
| 1. Coeficiente 0,6 | Cada hora a mais de estudo está associada a 0,6 ponto a mais na nota, em média (**associação, não causa**) |
| 2. Nota para 4 horas | ŷ = 2,2 + 0,6 × 4 = **4,6** |
| 3. Melhor que o baseline? | Sim: MAE 0,64 < 0,80 e RMSE 0,69 < 1,10; R² 0,60 contra 0 |
| 4. Limitação | Poucos dados (5), só uma variável; extrapolar além de 1 a 5 horas é arriscado; não prova causa |

**Critério:** usar números, unidade e linguagem cuidadosa (associação, não causa).

## Cálculos da aula

| Item | Resposta |
|---|---|
| Enquete 1 a 5 | F, V, F, V, V (o `fit` usa só o treino; árvores não exigem escala) |
| Reta dos 5 pontos | ŷ = 2,2 + 0,6x (b₁ = 6 ÷ 10; b₀ = 4 − 0,6 × 3) |
| MAE, RMSE e R² dos 5 pontos | 0,64 · 0,69 · 0,60 (soma dos resíduos² = 2,4; soma total = 6) |
| Baseline dos 5 pontos | Média = 4: MAE 0,80 · RMSE 1,10 · R² 0 |
| Diabetes, regressão linear | MAE 42,79 · RMSE 53,85 · R² 0,453 |
| Diabetes, baseline da média | MAE 64,01 · RMSE 73,22 · R² −0,012 |

## Desafio (Diabetes)

| Modelo | MAE | RMSE | R² |
|---|:-:|:-:|:-:|
| Todas as 10 variáveis | 42,79 | 53,85 | 0,453 |
| Sem `bmi` | 45,10 | 57,34 | 0,379 |
| Sem `s5` | 44,45 | 55,29 | 0,423 |
| Sem `sex` | 44,27 | 54,65 | 0,436 |
| Sem `age` | 42,69 | 53,55 | 0,459 |
| Só `bmi` | 52,26 | 63,73 | 0,233 |

Remover `bmi` piora mais; remover `age` quase não muda (até melhora um pouco).

## Rubrica da prática (10 pontos)
Baseline **3** · primeiro modelo **3** · tabela de experimentos **2** · interpretação **2**.
