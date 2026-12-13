# Gabarito final do ciclo de ML 1 a 6 (Iris)

| Arquivo | Para quê |
|---|---|
| [`ciclo_ml_1_a_6_iris_GABARITO.ipynb`](ciclo_ml_1_a_6_iris_GABARITO.ipynb) | Notebook completo **executado**: exercícios "SUA VEZ" resolvidos, respostas das perguntas de discussão com os números reais e o **quadro de conferência** |
| [`ciclo_ml_1_a_6_iris_GABARITO.py`](ciclo_ml_1_a_6_iris_GABARITO.py) | Mesmo conteúdo em Python (blocos `# %%`): `python ciclo_ml_1_a_6_iris_GABARITO.py` |

Versão do estudante: [`notebooks/ciclo_1_a_6/iris/`](../../../notebooks/ciclo_1_a_6/iris/README.md).

## Resultados de referência (semente 42, scikit-learn 1.9)

| Item | Valor |
|---|---|
| Base | 150 flores; 3 linhas duplicadas (mantidas); 0 ausentes; 4 candidatos a outlier em `larg_sepala` |
| Divisão | 120 treino e 30 teste, estratificada |
| Validação cruzada (5 dobras) | SVM 0,967 ± 0,017 (melhor); regressão logística 0,958 ± 0,026 (**escolhida** pela regra do desempate) |
| Limiar de confiança | 0,60 |
| Teste (aberto uma vez) | acurácia 0,933 (28 de 30), IC 95% de 0,79 a 0,98; recall: setosa 1,00, versicolor 0,90, virginica 0,90 |

A meta (acurácia ≥ 0,93 e recall ≥ 0,90 por espécie) é cumprida por **margem mínima**: uma flor a menos já a faria falhar. O quadro de conferência aceita 1 flor de diferença no teste e 0,02 na validação cruzada.

Pontuação sugerida (100 pontos) no final do notebook: etapa 1 = 10, 2 = 15, 3 = 15, 4 = 25, 5 = 25, 6 = 10.
