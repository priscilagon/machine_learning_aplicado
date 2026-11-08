# Gabarito — Aula 1

## Quiz diagnóstico

| Questão | Resposta | Por quê |
|---|---|---|
| 1 · `range(3)` | **C** · 0 1 2 | `range(3)` gera 0, 1 e 2; o 3 fica de fora |
| 2 · `df.shape` | **B** · (150, 5) | `shape` devolve (linhas, colunas) |
| 3 · mediana | **A** · 4 | Ordenados: 2, 4, 4, 10; média dos centrais (4 + 4) / 2 = 4 |
| 4 · outliers | **C** · Média | A média usa todos os valores; mediana e quartis resistem a extremos |
| 5 · aprende | **B** · Filtro de spam | Aprende com e-mails já marcados; os outros seguem regras fixas |
| 6 · modelo | **D** · Função aprendida | O modelo é a função aprendida dos dados que faz previsões |

**Leitura:** 3 ou mais erros nas questões 1 e 2 indicam necessidade de reforço em Python. Erros em 3 e 4 pedem revisão rápida de estatística na Aula 3. O quiz **não vale nota**.

## Classificando problemas

| Cartão | Aprendizado | Tipo de problema | Variável-alvo |
|---|---|---|---|
| 1 · E-mail | Supervisionado | Classificação | spam (sim ou não) |
| 2 · Rio Negro | Supervisionado | Regressão | cota diária (m) |
| 3 · Supermercado | Não supervisionado | Agrupamento | não há alvo |
| 4 · Evasão | Supervisionado | Classificação | evadiu (sim ou não) |
| 5 · Imóveis | Supervisionado | Regressão | preço de venda |
| 6 · Notícias | Não supervisionado | Agrupamento | não há alvo |
| 7 · Flores | Supervisionado | Classificação | espécie |
| 8 · Energia | Supervisionado | Regressão | consumo (kWh) |
| 9 · Cartão de crédito | Supervisionado | Classificação | fraude (sim ou não) |
| 10 · Clínica | Não supervisionado | Agrupamento | não há alvo |
| 11 · Notas | Supervisionado | Regressão | nota final |
| 12 · Imagens de pele | Supervisionado | Classificação | benigna ou maligna |

**Pontos de discussão:** o preço do imóvel, se agrupado em faixas (barato, médio, caro), vira classificação · cartão 12 envolve dados de saúde (quem decide? como tratar um erro?) · recomendação de vídeos mistura técnicas supervisionadas e não · cartão 4: quais dados só existem depois que o estudante evade?

## Pontuação sugerida (10 pontos)

Coerência da classificação 4 · variável-alvo 3 · justificativa na defesa 2 · participação 1. Em 12 cartões, cada cartão errado em tipo desconta ≈ 0,33 ponto da coerência e ≈ 0,25 da variável-alvo.
