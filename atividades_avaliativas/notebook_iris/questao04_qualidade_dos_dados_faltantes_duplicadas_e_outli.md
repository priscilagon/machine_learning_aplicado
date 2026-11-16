# Questão 04 · Aula 4: Qualidade dos dados: faltantes, duplicadas e outliers

> **Notebook:** [`ML_Aplicado_Iris_Completo_Aulas_1_a_20.ipynb`](../../notebooks/iris/ML_Aplicado_Iris_Completo_Aulas_1_a_20.ipynb) · **Consulte:** Células 4.1 a 4.4; Tabelas 4.1 a 4.6.
> Cada questão vale **10 pontos**.

O notebook estragou de propósito 14 células de uma **cópia** da base (12 apagadas, 1 sinal trocado e 1 vírgula deslocada). Na base original (real), há 3 linhas duplicadas e, pelo critério do IQR, 4 valores fora dos limites, todos em `larg_sepala` (Q1 = 2,80 e Q3 = 3,30).

**Dados do notebook (Tabela 4.6: erro de cada imputação nas 14 células)**

| Estratégia | RMSE (cm) |
|---|---|
| k-NN (5 vizinhos) | 0,211 |
| Regressão iterativa | 0,261 |
| Média dentro da espécie | 0,322 |
| Média da coluna | 0,946 |
| Mediana da coluna | 1,010 |

## Itens

**a)** Calcule os limites do IQR para `larg_sepala`. Os valores 4,4 cm e 2,0 cm são candidatos a outlier? *(3 pontos)*

**b)** O notebook decidiu MANTER os outliers e as 3 linhas duplicadas. Justifique as duas decisões. *(3 pontos)*

**c)** Ordene as estratégias da tabela do menor para o maior erro e explique o padrão. Por que as médias e vizinhos devem ser calculados só com o treino? *(3 pontos)*

**d)** Por que, após converter os valores impossíveis, restaram 14 células ausentes e não 12? *(1 ponto)*

