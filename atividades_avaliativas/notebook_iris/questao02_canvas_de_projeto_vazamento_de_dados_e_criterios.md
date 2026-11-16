# Questão 02 · Aula 2: Canvas de projeto, vazamento de dados e critérios de sucesso

> **Notebook:** [`ML_Aplicado_Iris_Completo_Aulas_1_a_20.ipynb`](../../notebooks/iris/ML_Aplicado_Iris_Completo_Aulas_1_a_20.ipynb) · **Consulte:** Células 2.1 a 2.4; Tabelas 2.1 a 2.5.
> Cada questão vale **10 pontos**.

O notebook mostrou que um modelo com duas medidas de sépala obteve acurácia 0,767 em validação cruzada e que, ao incluir a coluna artificial `codigo_etiqueta`, a acurácia subiu para 0,980. As metas do projeto são acurácia >= 0,93, recall >= 0,90 em cada espécie e R² >= 0,90, todas no teste. O teste tem 30 flores (10 por espécie) e o baseline de classificação é 0,333.

**Dados do notebook (Tabela 2.3)**

| Features usadas | Acurácia (validação cruzada) | Funcionaria no campo? |
|---|---|---|
| 2 medidas de sépala (legítimas) | 0,767 | Sim |
| 2 medidas + `codigo_etiqueta` | 0,980 | Não |

## Itens

**a)** Por que o modelo com `codigo_etiqueta` não serve, apesar de ter acurácia maior? Qual pergunta de verificação o notebook sugere? *(3 pontos)*

**b)** Entre as colunas candidatas abaixo, indique quais seriam vazamento neste projeto e justifique: (A) `larg_petala`, (B) `especie_confirmada_pelo_botanico`, (C) `comp_sepala`. *(2 pontos)*

**c)** Com 30 flores no teste, qual é o número máximo de erros permitido para atingir acurácia >= 0,93? E quantos erros por espécie são permitidos para manter recall >= 0,90? *(3 pontos)*

**d)** Reescreva o critério de sucesso "o modelo deve ser bom" de forma mensurável, no formato do Canvas (métrica, baseline, meta, conjunto de avaliação). *(2 pontos)*

