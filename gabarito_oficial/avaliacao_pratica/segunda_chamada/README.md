# Gabarito — Segunda chamada da avaliação prática (base Wine)

**Uso exclusivo do professor.** Aplicar em segunda chamada ou reposição. Solução de referência em [`solucao.py`](solucao.py) (formato de células `# %%`, abre no VS Code, Spyder ou Jupyter via jupytext).

## Valores de referência (base Wine, `random_state=42`)

Divisão estratificada 80/20: **142** amostras de treino e **36** de teste. Classes: 59 / 71 / 48. Sem ausentes.

Validação cruzada, 5 folds estratificados, acurácia no treino (média ± desvio):

| Modelo | Acurácia |
|---|---|
| Baseline (classe majoritária) | 0,401 ± 0,010 |
| k-NN (k = 5) | 0,951 ± 0,035 |
| Random Forest (200 árvores) | 0,979 ± 0,028 |
| SVM (RBF, C = 1) | 0,986 ± 0,017 |
| Regressão logística | 0,979 ± 0,028 |

No teste, o SVM chega a acurácia **0,972** (35 acertos em 36; um vinho da classe 2 previsto como classe 1). Variáveis mais importantes por permutação: `proline`, `flavanoids`, `od280/od315_of_diluted_wines`.

Os valores podem variar um pouco com a versão do scikit-learn. Resultados de outros modelos e outras divisões são aceitos desde que o procedimento esteja correto.

## Erros comuns

- `StandardScaler().fit_transform(X)` antes da divisão (vazamento).
- Escolher o modelo olhando o desempenho no teste.
- Comparar modelos sem baseline ou sem validação cruzada.
- Justificativa sem números ("o SVM é melhor").
- Observação de "alta acurácia" sem lembrar que o teste tem só 36 amostras (cada erro pesa ≈ 2,8 pontos percentuais).
