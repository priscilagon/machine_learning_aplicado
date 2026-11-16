# Diário de transformações — exemplo resolvido (Entrega 4)

| # | Etapa | O quê | Por quê | Registros afetados | Onde é aprendido |
|:-:|---|---|---|---|---|
| 1 | Alvo | Inverter o alvo do scikit-learn (0 = maligno) para `maligno` = 1 | Deixar a classe de interesse como positiva | 569 | — |
| 2 | Qualidade | Conferir ausentes e duplicatas | Nenhum encontrado; nada a imputar ou remover | 0 | — |
| 3 | Divisão | `train_test_split(test_size=0,2, stratify=y, random_state=42)` | Teste reservado e proporção de classes mantida | 455 treino · 114 teste (42 malignos no teste) | — |
| 4 | Ausentes | `SimpleImputer(median)` no `Pipeline` | Preparado para dados novos; hoje não altera nada | 0 | só no treino |
| 5 | Escala | `StandardScaler` no `Pipeline` | Escalas muito diferentes; exigido por regressão logística e SVC | 30 colunas | só no treino |
| 6 | Outliers | Mantidos | São medidas reais e frequentes nos casos malignos (cauda direita do raio e da área) | — | — |
| 7 | Codificação | Nenhuma | Todas as features são numéricas | — | — |
| 8 | Variáveis correlacionadas | Mantidas | 21 pares com |r| > 0,9; a regularização da logística e as florestas lidam com isso. Registrado como limitação na interpretação | — | — |

**Regra:** toda transformação que aprende algo (mediana, média, desvio) é ajustada **apenas no treino**, dentro do `Pipeline`; o teste só passa por `transform`.
