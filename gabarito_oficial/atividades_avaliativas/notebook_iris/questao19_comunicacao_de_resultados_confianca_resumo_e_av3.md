# Gabarito · Questão 19 · Aula 19: Comunicação de resultados: confiança, resumo e AV3

> Enunciado: [`atividades_avaliativas/notebook_iris/questao19_comunicacao_de_resultados_confianca_resumo_e_av3.md`](../../../atividades_avaliativas/notebook_iris/questao19_comunicacao_de_resultados_confianca_resumo_e_av3.md).
> Aceite redações equivalentes e respostas corretas com raciocínio diferente do indicado. Em questões de cálculo, dê pontuação parcial a desenvolvimento correto com erro de arredondamento.

Com a validação cruzada nas 120 flores, o notebook agrupou as previsões da regressão logística por faixa de confiança (maior probabilidade prevista). A rubrica do ensaio dá de 1 a 4 em cada um dos 4 critérios (clareza, uso do tempo, visuais, linguagem).

**Dados do notebook (Tabela 19.2)**

| Faixa de confiança | Flores | Acertos | Taxa de acerto |
|---|---|---|---|
| < 0,60 | 3 | 1 | 0,333 |
| 0,60 a 0,80 | 25 | 22 | 0,880 |
| 0,80 a 0,95 | 44 | 44 | 1,000 |
| >= 0,95 | 48 | 48 | 1,000 |

## Itens e respostas esperadas

**a)** A partir da tabela, calcule o total de flores, de acertos e de erros e a acurácia geral. Em quais faixas estão os erros? *(2 pontos)*

> **Resposta esperada**
> 
> - Flores: 3 + 25 + 44 + 48 = **120**. Acertos: 1 + 22 + 44 + 48 = **115**. Erros: **5** (2 na faixa < 0,60 e 3 na faixa 0,60 a 0,80). Acurácia = 115/120 = **0,958**.

**b)** Proponha a regra de encaminhamento "confiança < 0,80 vai ao botânico". Quantas flores (e que porcentagem) seriam encaminhadas e quantos erros a regra captura? Qual é o custo dessa regra? *(3 pontos)*

> **Resposta esperada**
> 
> - Encaminhadas: 3 + 25 = **28 flores = 23,3%** (28/120).
> - Captura **5 dos 5 erros**.
> - Custo: o botânico confere cerca de 1 em cada 4 flores (a maioria já estava correta: 23 acertos entre as 28). O limite de 0,80 é uma **proposta didática** a ser discutida com quem usa o modelo.

**c)** Escreva um resumo de até 5 linhas, sem jargão, para um gestor, usando os números do notebook (teste: acurácia 0,933; IC de 83% a 100%; base de 150 flores). *(3 pontos)*

> **Resposta esperada**
> 
> Resposta modelo (variações aceitas): "Medimos 150 flores de íris (3 espécies) e treinamos modelos para descobrir a espécie pelas medidas. Em 30 flores nunca vistas, o melhor modelo acertou cerca de 93% (intervalo provável: 83% a 100%). A setosa é fácil de identificar; o difícil é separar versicolor de virginica. Como a base é pequena, casos duvidosos devem ser conferidos por um especialista."
> Critérios: até 5 linhas; conclusão primeiro; números com contexto (intervalo); limitação declarada; ausência de termos como "recall".

**d)** Aplique a rubrica do ensaio a uma equipe com notas 4, 3, 3 e 4 e converta para nota de 0 a 10. Mostre a fórmula. *(2 pontos)*

> **Resposta esperada**
> 
> - Nota = soma das notas / (4 × número de critérios) × 10 = (4 + 3 + 3 + 4) / 16 × 10 = 14/16 × 10 = **8,75** (o notebook exibe 8,8 ao arredondar a uma casa).

**Total: 10 pontos.**
