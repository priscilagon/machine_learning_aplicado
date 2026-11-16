# Questão 07 · Aula 7: Regressão logística: probabilidade, odds e limiar

> **Notebook:** [`ML_Aplicado_Iris_Completo_Aulas_1_a_20.ipynb`](../../notebooks/iris/ML_Aplicado_Iris_Completo_Aulas_1_a_20.ipynb) · **Consulte:** Células 7.1 a 7.3; Tabelas 7.1 a 7.4.
> Cada questão vale **10 pontos**.

Na regressão logística binária ("a flor é virginica?") com variáveis padronizadas, o coeficiente de `comp_petala` foi 1,769 (odds ratio 5,862) e o de `larg_petala` foi 2,839 (odds ratio 17,107). Na validação há 10 virginicas em 30 flores.

**Dados do notebook (Tabela 7.2: efeito do limiar)**

| Limiar | Previstas como virginica | Precisão | Recall | F1 |
|---|---|---|---|---|
| 0,20 | 15 | 0,67 | 1,00 | 0,80 |
| 0,50 | 10 | 0,90 | 0,90 | 0,90 |
| 0,80 | 6 | 1,00 | 0,60 | 0,75 |

## Itens

**a)** A sigmoide é p = 1 / (1 + e^(−z)). Calcule p para z = 0, z = 2 e z = −2 (use e² ≈ 7,389). *(2 pontos)*

**b)** Interprete o odds ratio de 17,107 para `larg_petala`. *(2 pontos)*

**c)** Com base na tabela, quantas virginicas verdadeiras foram encontradas em cada limiar (0,20; 0,50; 0,80)? Explique o compromisso entre precisão e recall. *(3 pontos)*

**d)** Numa triagem em que deixar passar uma virginica é mais grave que um falso alarme, qual limiar você preferiria? Quem decide o limiar? *(3 pontos)*

