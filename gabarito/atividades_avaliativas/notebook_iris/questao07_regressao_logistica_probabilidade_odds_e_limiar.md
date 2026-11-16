# Gabarito · Questão 07 · Aula 7: Regressão logística: probabilidade, odds e limiar

> Enunciado: [`atividades_avaliativas/notebook_iris/questao07_regressao_logistica_probabilidade_odds_e_limiar.md`](../../../atividades_avaliativas/notebook_iris/questao07_regressao_logistica_probabilidade_odds_e_limiar.md).
> Aceite redações equivalentes e respostas corretas com raciocínio diferente do indicado. Em questões de cálculo, dê pontuação parcial a desenvolvimento correto com erro de arredondamento.

Na regressão logística binária ("a flor é virginica?") com variáveis padronizadas, o coeficiente de `comp_petala` foi 1,769 (odds ratio 5,862) e o de `larg_petala` foi 2,839 (odds ratio 17,107). Na validação há 10 virginicas em 30 flores.

**Dados do notebook (Tabela 7.2: efeito do limiar)**

| Limiar | Previstas como virginica | Precisão | Recall | F1 |
|---|---|---|---|---|
| 0,20 | 15 | 0,67 | 1,00 | 0,80 |
| 0,50 | 10 | 0,90 | 0,90 | 0,90 |
| 0,80 | 6 | 1,00 | 0,60 | 0,75 |

## Itens e respostas esperadas

**a)** A sigmoide é p = 1 / (1 + e^(−z)). Calcule p para z = 0, z = 2 e z = −2 (use e² ≈ 7,389). *(2 pontos)*

> **Resposta esperada**
> 
> - z = 0: p = 1/(1+1) = **0,500**.
> - z = 2: p = 1/(1 + 0,1353) = **0,881**.
> - z = −2: p = 1/(1 + 7,389) = **0,119**. (Simetria: p(−z) = 1 − p(z).)

**b)** Interprete o odds ratio de 17,107 para `larg_petala`. *(2 pontos)*

> **Resposta esperada**
> 
> - Aumentar `larg_petala` em **1 desvio-padrão** (variável padronizada), mantendo `comp_petala`, multiplica as **odds** de ser virginica por cerca de 17,1.
> - Não é a probabilidade que é multiplicada, e sim a razão p/(1−p).

**c)** Com base na tabela, quantas virginicas verdadeiras foram encontradas em cada limiar (0,20; 0,50; 0,80)? Explique o compromisso entre precisão e recall. *(3 pontos)*

> **Resposta esperada**
> 
> - 0,20: precisão 0,67 × 15 previstas ≈ **10** verdadeiras (recall 1,00).
> - 0,50: 0,90 × 10 = **9** (recall 0,90).
> - 0,80: 1,00 × 6 = **6** (recall 0,60).
> - Limiar baixo: encontra mais virginicas (recall alto), com mais falsos alarmes (precisão menor). Limiar alto: só aponta com muita certeza (precisão alta), mas deixa passar casos (recall menor).

**d)** Numa triagem em que deixar passar uma virginica é mais grave que um falso alarme, qual limiar você preferiria? Quem decide o limiar? *(3 pontos)*

> **Resposta esperada**
> 
> - Um limiar **baixo** (por exemplo 0,20 a 0,30), para maximizar o recall.
> - O limiar é uma **decisão de negócio**: depende de qual erro custa mais (a Aula 11 escolhe o limiar pelo custo).

**Total: 10 pontos.**
