# Questão 05 · Aula 5: Escala, codificação, divisão e pipeline (modelo da AV1)

> **Notebook:** [`ML_Aplicado_Iris_Completo_Aulas_1_a_20.ipynb`](../../notebooks/iris/ML_Aplicado_Iris_Completo_Aulas_1_a_20.ipynb) · **Consulte:** Células 5.1 a 5.5; Tabelas 5.1 a 5.8.
> Cada questão vale **10 pontos**.

As 150 flores foram divididas de forma estratificada em treino, validação e teste (60%, 20%, 20%). No treino, `comp_sepala` tem média 5,837 e desvio 0,861 e `comp_petala` tem mínimo 1,10 e máximo 6,90 (Tabelas 5.2 e 5.5).

**Dados do notebook (Tabela 5.1)**

| Conjunto | Flores | setosa | versicolor | virginica |
|---|---|---|---|---|
| Treino | 90 | 30 | 30 | 30 |
| Validação | 30 | 10 | 10 | 10 |
| Teste (no cofre) | 30 | 10 | 10 | 10 |

## Itens

**a)** O que significa a divisão ser **estratificada** e por que ela importa nesta base? *(2 pontos)*

**b)** Calcule o valor padronizado (z-score) de uma flor com `comp_sepala` = 6,7 cm e o valor Min-Max de uma flor com `comp_petala` = 4,0 cm. *(3 pontos)*

**c)** Por que a média, o desvio, o mínimo e o máximo usados nessas contas devem vir apenas do treino? Como o `Pipeline` garante isso? *(3 pontos)*

**d)** Com 3 espécies, quantas colunas o one-hot encoding gera usando `drop="first"`? Por que não codificar as espécies como 0, 1 e 2? *(2 pontos)*

