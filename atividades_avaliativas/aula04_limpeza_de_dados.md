# Aula 4 — Mini-desafio individual de limpeza de dados

**Tipo:** formativa · **Formato:** individual · **Valor:** 10 pontos

## Parte A — Encontre os problemas desta tabela (fictícia)

Cadastro de estudantes. Escala da nota: 0 a 10. Quantos problemas você encontra?

| id | idade | turno | nota |
|:-:|:-:|---|:-:|
| 1 | 17 | Noturno | 8,5 |
| 2 | -5 | Noturno | 7,0 |
| 3 | 19 | *(vazio)* | 9,0 |
| 4 | 18 | noturno | 150 |
| 5 | 17 | Noturno | *(vazio)* |
| 6 | 220 | Matutino | 6,5 |
| 7 | 18 | Matutino | 7,5 |
| 1 | 17 | Noturno | 8,5 |

Preencha, para cada problema: **onde**, **problema**, **impacto no modelo** e **decisão** (corrigir, imputar, remover ou manter) com justificativa. Exemplo: *nota · valor 150 · fora da escala de 0 a 10 · tornar ausente e imputar*.

## Parte B — Cálculos
1. Para a série 12, 14, 15, 15, 16, 17, 18, 19, 20, 95, calcule Q1, Q3, IQR e os limites pela regra de 1,5 × IQR. O 95 é candidato a outlier?
2. Calcule o *z-score* do 95 (média 24,1 e desvio 23,74). Ele ultrapassa 3?
3. Compare média e mediana da série.
4. Quantas linhas da tabela da parte A sobram com `dropna()`? Qual a perda percentual?
5. Qual a moda do turno e a mediana da nota **após a limpeza**?
6. No Wine (178 amostras), quantas amostras de treino e de teste com `test_size=0,2`?

## Parte C — Entrega individual: notebook tratado
Aplique o diagnóstico ao **conjunto de dados da sua equipe** e entregue um notebook `.ipynb` que executa do início ao fim, na pasta da equipe.

| Critério | O que se espera | Pontos |
|---|---|:--:|
| Diagnóstico | Ausentes, outliers, duplicados e inconsistências identificados com código | 3 |
| Decisões justificadas | Cada decisão tem motivo, em markdown | 3 |
| Diário de transformações | O quê, por quê e quantos registros afetados ([`03_diario_de_transformacoes.md`](../projeto_integrador/docs/03_diario_de_transformacoes.md)) | 2 |
| Sem vazamento | Valores de tratamento calculados só no treino; `random_state` fixo | 2 |
