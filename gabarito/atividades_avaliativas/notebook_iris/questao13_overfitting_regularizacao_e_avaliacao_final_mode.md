# Gabarito · Questão 13 · Aula 13: Overfitting, regularização e avaliação final (modelo da AV2)

> Enunciado: [`atividades_avaliativas/notebook_iris/questao13_overfitting_regularizacao_e_avaliacao_final_mode.md`](../../../atividades_avaliativas/notebook_iris/questao13_overfitting_regularizacao_e_avaliacao_final_mode.md).
> Aceite redações equivalentes e respostas corretas com raciocínio diferente do indicado. Em questões de cálculo, dê pontuação parcial a desenvolvimento correto com erro de arredondamento.

O notebook diagnosticou overfitting numa árvore em problema difícil, demonstrou Ridge e Lasso com 20 colunas de ruído artificiais, comparou modelos por validação cruzada repetida (5 x 3) e abriu o teste uma única vez. Modelos: SVM (busca em grade) 0,972 ± 0,026; Random Forest 0,961 ± 0,033; regressão logística 0,958 ± 0,031 (complexidade 1, a mais simples).

**Dados do notebook (Tabela 13.1, trechos, e Tabela 13.2)**

| Situação | Treino | Validação | Observação |
|---|---|---|---|
| Árvore, profundidade 1 | 0,633 | 0,617 | erra até no treino |
| Árvore, profundidade 6 | 0,890 | 0,725 | gap 0,165 |
| Regressão linear (R², 23 coef.) | 0,984 | 0,941 | ruído incluído |
| Ridge alpha = 10 (R²) | 0,968 | 0,888 | 23 coef. != 0 |
| Lasso alpha = 0,05 (R²) | 0,975 | 0,962 | 9 coef. != 0 |

## Itens e respostas esperadas

**a)** Diagnostique as profundidades 1 e 6 (underfitting, equilíbrio ou overfitting) e calcule a distância treino − validação de cada uma. *(2 pontos)*

> **Resposta esperada**
> 
> - Profundidade 1: distância 0,633 − 0,617 = 0,016 (o notebook mostra 0,017 por arredondamento); **underfitting**: o modelo é simples demais e erra até no treino.
> - Profundidade 6: 0,890 − 0,725 = **0,165**; **overfitting**: acerta o treino e perde na validação.

**b)** Por que o Lasso foi melhor que a regressão linear simples e o Ridge (alpha = 10) na demonstração com ruído? Por que isso não significa que o Lasso seja melhor no projeto real? *(3 pontos)*

> **Resposta esperada**
> 
> - O Lasso **zera** coeficientes (de 23 para 9 diferentes de zero), eliminando as colunas de ruído; o Ridge só **encolhe**, e com alpha = 10 encolheu até os coeficientes úteis, piorando a validação (0,888).
> - No projeto real há poucas colunas e todas úteis: a regularização quase não ajuda (R² 0,970 do Lasso contra 0,977 da linear). O alpha deve ser **escolhido por validação**.

**c)** A logística (0,958) ficou abaixo do SVM (0,972). Por que o modelo final é mesmo a regressão logística? Aplique a regra "dentro de 1 desvio do melhor". *(3 pontos)*

> **Resposta esperada**
> 
> - Limite = 0,972 − 0,026 = **0,946**. A logística (0,958) está acima do limite: é estatisticamente equivalente.
> - Entre os equivalentes, escolhe-se o **mais simples e explicável** (complexidade 1): menos risco de overfitting e mais fácil de explicar e manter.

**d)** No teste, a acurácia foi 0,933 (IC 95% de 0,83 a 1,00). A meta (>= 0,93) foi atingida por qual margem? Por que o teste só pode ser aberto uma vez? *(2 pontos)*

> **Resposta esperada**
> 
> - Margem mínima: com **1 acerto a menos** (27/30) a acurácia seria 0,900, abaixo da meta. O IC largo mostra que a base de teste é pequena.
> - Se o teste orientasse novas escolhas, ele viraria validação e a nota deixaria de ser honesta.

**Total: 10 pontos.**
