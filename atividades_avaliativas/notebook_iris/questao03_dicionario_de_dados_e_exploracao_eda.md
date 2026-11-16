# Questão 03 · Aula 3: Dicionário de dados e exploração (EDA)

> **Notebook:** [`ML_Aplicado_Iris_Completo_Aulas_1_a_20.ipynb`](../../notebooks/iris/ML_Aplicado_Iris_Completo_Aulas_1_a_20.ipynb) · **Consulte:** Células 3.1 a 3.5; Tabelas 3.1 a 3.6.
> Cada questão vale **10 pontos**.

A base `iris.csv` tem 150 flores, 3 espécies de 50 e 4 medidas em cm, sem valores ausentes. A tabela abaixo traz médias e desvios-padrão por espécie. O notebook também comparou o arquivo com a cópia do scikit-learn e encontrou 2 linhas diferentes (linhas 36 e 39 do CSV).

**Dados do notebook (Tabelas 3.3 e 3.4: média e desvio)**

| Espécie | comp_petala (média) | comp_petala (desvio) | larg_petala (média) | larg_petala (desvio) |
|---|---|---|---|---|
| setosa | 1,46 | 0,17 | 0,24 | 0,11 |
| versicolor | 4,26 | 0,47 | 1,33 | 0,20 |
| virginica | 5,55 | 0,55 | 2,03 | 0,27 |

## Itens

**a)** Qual medida separa melhor a setosa das demais: `comp_petala` ou `larg_petala`? Justifique comparando a diferença entre médias com os desvios. *(3 pontos)*

**b)** A correlação entre `comp_petala` e `larg_petala` na base toda é 0,96. Isso prova que uma medida causa a outra? Explique usando as médias por espécie. *(3 pontos)*

**c)** O que o notebook concluiu sobre as 2 linhas diferentes do scikit-learn e o que o projeto fez a respeito? Que registro uma boa prática exige? *(2 pontos)*

**d)** Pelos gráficos (histogramas e boxplots), que par de espécies se sobrepõe? Como isso antecipa onde o modelo terá mais erros? *(2 pontos)*

