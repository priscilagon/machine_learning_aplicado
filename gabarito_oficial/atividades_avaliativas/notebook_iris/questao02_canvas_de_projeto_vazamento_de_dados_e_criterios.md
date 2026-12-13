# Gabarito · Questão 02 · Aula 2: Canvas de projeto, vazamento de dados e critérios de sucesso

> Enunciado: [`atividades_avaliativas/notebook_iris/questao02_canvas_de_projeto_vazamento_de_dados_e_criterios.md`](../../../atividades_avaliativas/notebook_iris/questao02_canvas_de_projeto_vazamento_de_dados_e_criterios.md).
> Aceite redações equivalentes e respostas corretas com raciocínio diferente do indicado. Em questões de cálculo, dê pontuação parcial a desenvolvimento correto com erro de arredondamento.

O notebook mostrou que um modelo com duas medidas de sépala obteve acurácia 0,767 em validação cruzada e que, ao incluir a coluna artificial `codigo_etiqueta`, a acurácia subiu para 0,980. As metas do projeto são acurácia >= 0,93, recall >= 0,90 em cada espécie e R² >= 0,90, todas no teste. O teste tem 30 flores (10 por espécie) e o baseline de classificação é 0,333.

**Dados do notebook (Tabela 2.3)**

| Features usadas | Acurácia (validação cruzada) | Funcionaria no campo? |
|---|---|---|
| 2 medidas de sépala (legítimas) | 0,767 | Sim |
| 2 medidas + `codigo_etiqueta` | 0,980 | Não |

## Itens e respostas esperadas

**a)** Por que o modelo com `codigo_etiqueta` não serve, apesar de ter acurácia maior? Qual pergunta de verificação o notebook sugere? *(3 pontos)*

> **Resposta esperada**
> 
> - O código da etiqueta só existe **depois** da identificação da espécie: é informação do futuro (**vazamento de dados**).
> - O ganho de 0,767 para 0,980 (+21,3 pontos percentuais) é "bom demais para ser verdade".
> - Pergunta de verificação: **"essa informação existe no momento da previsão?"**

**b)** Entre as colunas candidatas abaixo, indique quais seriam vazamento neste projeto e justifique: (A) `larg_petala`, (B) `especie_confirmada_pelo_botanico`, (C) `comp_sepala`. *(2 pontos)*

> **Resposta esperada**
> 
> - (B) é vazamento: a espécie confirmada pelo botânico é o próprio alvo (ou depende dele) e só existe depois da identificação.
> - (A) e (C) são medidas feitas em campo antes da identificação; são legítimas.

**c)** Com 30 flores no teste, qual é o número máximo de erros permitido para atingir acurácia >= 0,93? E quantos erros por espécie são permitidos para manter recall >= 0,90? *(3 pontos)*

> **Resposta esperada**
> 
> - Acurácia: 0,93 × 30 = 27,9, logo são necessários **28 acertos** (28/30 = 0,933): no máximo **2 erros**.
> - Recall >= 0,90 com 10 flores por espécie: 9/10 = 0,90, logo no máximo **1 erro por espécie**.
> - Cada erro vale 1/30 = 3,3 pontos percentuais de acurácia.

**d)** Reescreva o critério de sucesso "o modelo deve ser bom" de forma mensurável, no formato do Canvas (métrica, baseline, meta, conjunto de avaliação). *(2 pontos)*

> **Resposta esperada**
> 
> - Exemplo: "No **teste** (30 flores), a acurácia deve ser >= 0,93 (baseline: 0,333, prever sempre a mesma espécie) e o menor recall por espécie >= 0,90."
> Aceitar redação equivalente que contenha métrica, baseline, meta numérica e conjunto de avaliação.

**Total: 10 pontos.**
