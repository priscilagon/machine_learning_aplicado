# Questão 19 · Aula 19: Comunicação de resultados: confiança, resumo e AV3

> **Notebook:** [`ML_Aplicado_Iris_Completo_Aulas_1_a_20.ipynb`](../../notebooks/iris/ML_Aplicado_Iris_Completo_Aulas_1_a_20.ipynb) · **Consulte:** Células 19.1 a 19.4; Tabelas 19.1 a 19.5.
> Cada questão vale **10 pontos**.

Com a validação cruzada nas 120 flores, o notebook agrupou as previsões da regressão logística por faixa de confiança (maior probabilidade prevista). A rubrica do ensaio dá de 1 a 4 em cada um dos 4 critérios (clareza, uso do tempo, visuais, linguagem).

**Dados do notebook (Tabela 19.2)**

| Faixa de confiança | Flores | Acertos | Taxa de acerto |
|---|---|---|---|
| < 0,60 | 3 | 1 | 0,333 |
| 0,60 a 0,80 | 25 | 22 | 0,880 |
| 0,80 a 0,95 | 44 | 44 | 1,000 |
| >= 0,95 | 48 | 48 | 1,000 |

## Itens

**a)** A partir da tabela, calcule o total de flores, de acertos e de erros e a acurácia geral. Em quais faixas estão os erros? *(2 pontos)*

**b)** Proponha a regra de encaminhamento "confiança < 0,80 vai ao botânico". Quantas flores (e que porcentagem) seriam encaminhadas e quantos erros a regra captura? Qual é o custo dessa regra? *(3 pontos)*

**c)** Escreva um resumo de até 5 linhas, sem jargão, para um gestor, usando os números do notebook (teste: acurácia 0,933; IC de 83% a 100%; base de 150 flores). *(3 pontos)*

**d)** Aplique a rubrica do ensaio a uma equipe com notas 4, 3, 3 e 4 e converta para nota de 0 a 10. Mostre a fórmula. *(2 pontos)*

