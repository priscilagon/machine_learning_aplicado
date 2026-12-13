# Ciclo de ML 1 a 6 com a base Iris (versão do estudante)

[![Abrir no Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/priscilagon/machine_learning_aplicado/blob/main/notebooks/ciclo_1_a_6/iris/ciclo_ml_1_a_6_iris_ALUNO.ipynb)

Identificar a **espécie de uma flor de íris** a partir de quatro medidas. O ciclo completo já executa; em cada etapa há uma caixa **SUA VEZ** com exercícios para preencher e uma célula `conferir(...)` que mostra ✔ ou ✘.

| Etapa | O que há | Exercícios |
|:-:|---|---|
| 1 Problema | Canvas, metas (acurácia ≥ 0,93; recall ≥ 0,90 por espécie), baseline | 1.1 baseline · 1.2 tipo de problema |
| 2 Dados | `iris.csv` embutido, dicionário, qualidade, EDA, LGPD | 2.1 duplicadas · 2.2 espécie · 2.3 correlação |
| 3 Pré-processamento | diário, divisão 80/20 estratificada, *pipeline* sem vazamento | 3.1 tamanhos · 3.2 mediana do treino |
| 4 Modelagem | 6 modelos, validação cruzada, busca em grade, regra do desempate, limiar de confiança | 4.1 k-NN k=7 · 4.2 desempate |
| 5 Avaliação | teste uma única vez, matriz de confusão, ROC, importância, erros | 5.1 recall · 5.2 precisão · 5.3 veredito |
| 6 Comunicação | resumo para o gestor, limitações, modelo salvo, flor nova | 6.1 espécie da flor nova · 6.2 limitação |

Cada etapa termina com **perguntas de discussão** (D1.1 a D6.2). Não precisa enviar arquivos: a base está no código. Os resultados ficam na pasta `saida_ciclo_iris/` (ignorada pelo Git).
