# Gabarito · Questão 04 · Aula 4: Qualidade dos dados: faltantes, duplicadas e outliers

> Enunciado: [`atividades_avaliativas/notebook_iris/questao04_qualidade_dos_dados_faltantes_duplicadas_e_outli.md`](../../../atividades_avaliativas/notebook_iris/questao04_qualidade_dos_dados_faltantes_duplicadas_e_outli.md).
> Aceite redações equivalentes e respostas corretas com raciocínio diferente do indicado. Em questões de cálculo, dê pontuação parcial a desenvolvimento correto com erro de arredondamento.

O notebook estragou de propósito 14 células de uma **cópia** da base (12 apagadas, 1 sinal trocado e 1 vírgula deslocada). Na base original (real), há 3 linhas duplicadas e, pelo critério do IQR, 4 valores fora dos limites, todos em `larg_sepala` (Q1 = 2,80 e Q3 = 3,30).

**Dados do notebook (Tabela 4.6: erro de cada imputação nas 14 células)**

| Estratégia | RMSE (cm) |
|---|---|
| k-NN (5 vizinhos) | 0,211 |
| Regressão iterativa | 0,261 |
| Média dentro da espécie | 0,322 |
| Média da coluna | 0,946 |
| Mediana da coluna | 1,010 |

## Itens e respostas esperadas

**a)** Calcule os limites do IQR para `larg_sepala`. Os valores 4,4 cm e 2,0 cm são candidatos a outlier? *(3 pontos)*

> **Resposta esperada**
> 
> - IQR = 3,30 − 2,80 = 0,50.
> - Limite inferior = 2,80 − 1,5 × 0,50 = **2,05**; limite superior = 3,30 + 1,5 × 0,50 = **4,05**.
> - 4,4 > 4,05 e 2,0 < 2,05: **ambos são candidatos** (o notebook aponta 4 candidatos: 4,4; 4,1; 4,2 e 2,0).

**b)** O notebook decidiu MANTER os outliers e as 3 linhas duplicadas. Justifique as duas decisões. *(3 pontos)*

> **Resposta esperada**
> 
> - Os 4 candidatos são três setosas de sépala larga e uma versicolor de sépala estreita: valores raros, mas **esperados** em suas espécies (variação natural, não erro). O IQR só aponta suspeitos; quem decide é a análise.
> - As medidas têm 1 casa decimal e duas flores diferentes podem coincidir. Remover 3 de 150 retiraria dados legítimos. Em dados de observações físicas, linhas iguais podem ser casos distintos (em cadastro de pessoas seria duplicidade).

**c)** Ordene as estratégias da tabela do menor para o maior erro e explique o padrão. Por que as médias e vizinhos devem ser calculados só com o treino? *(3 pontos)*

> **Resposta esperada**
> 
> - k-NN (0,211) < iterativa (0,261) < média por espécie (0,322) < média da coluna (0,946) < mediana (1,010).
> - Quanto mais a estratégia usa informação das **outras medidas e da espécie**, menor tende a ser o erro.
> - Calcular só com o treino evita **vazar** informação do teste (Aula 5).

**d)** Por que, após converter os valores impossíveis, restaram 14 células ausentes e não 12? *(1 ponto)*

> **Resposta esperada**
> 
> - Eram 12 apagadas + 2 impossíveis (o sinal trocado e a vírgula deslocada, que viram NaN pela regra "<= 0 ou > 15 cm") = 14.

**Total: 10 pontos.**
