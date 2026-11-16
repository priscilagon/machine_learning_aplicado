# Gabarito · Questão 05 · Aula 5: Escala, codificação, divisão e pipeline (modelo da AV1)

> Enunciado: [`atividades_avaliativas/notebook_iris/questao05_escala_codificacao_divisao_e_pipeline_modelo_da.md`](../../../atividades_avaliativas/notebook_iris/questao05_escala_codificacao_divisao_e_pipeline_modelo_da.md).
> Aceite redações equivalentes e respostas corretas com raciocínio diferente do indicado. Em questões de cálculo, dê pontuação parcial a desenvolvimento correto com erro de arredondamento.

As 150 flores foram divididas de forma estratificada em treino, validação e teste (60%, 20%, 20%). No treino, `comp_sepala` tem média 5,837 e desvio 0,861 e `comp_petala` tem mínimo 1,10 e máximo 6,90 (Tabelas 5.2 e 5.5).

**Dados do notebook (Tabela 5.1)**

| Conjunto | Flores | setosa | versicolor | virginica |
|---|---|---|---|---|
| Treino | 90 | 30 | 30 | 30 |
| Validação | 30 | 10 | 10 | 10 |
| Teste (no cofre) | 30 | 10 | 10 | 10 |

## Itens e respostas esperadas

**a)** O que significa a divisão ser **estratificada** e por que ela importa nesta base? *(2 pontos)*

> **Resposta esperada**
> 
> - Cada conjunto mantém a **mesma proporção de espécies** da base (aqui, 1/3 de cada).
> - Evita que o teste ou a validação fiquem sem uma espécie ou com proporção distorcida, o que tornaria as métricas enganosas, sobretudo em bases pequenas.

**b)** Calcule o valor padronizado (z-score) de uma flor com `comp_sepala` = 6,7 cm e o valor Min-Max de uma flor com `comp_petala` = 4,0 cm. *(3 pontos)*

> **Resposta esperada**
> 
> - z = (6,7 − 5,837) / 0,861 = 0,863 / 0,861 ≈ **1,00**.
> - Min-Max = (4,0 − 1,10) / (6,90 − 1,10) = 2,90 / 5,80 = **0,50**.

**c)** Por que a média, o desvio, o mínimo e o máximo usados nessas contas devem vir apenas do treino? Como o `Pipeline` garante isso? *(3 pontos)*

> **Resposta esperada**
> 
> - Se viessem de toda a base, o teste influenciaria o pré-processamento (**vazamento**) e o resultado ficaria otimista.
> - No `Pipeline` + `ColumnTransformer`, o pré-processamento é ajustado (`fit`) só com o treino e apenas **aplicado** (`transform`) à validação e ao teste.

**d)** Com 3 espécies, quantas colunas o one-hot encoding gera usando `drop="first"`? Por que não codificar as espécies como 0, 1 e 2? *(2 pontos)*

> **Resposta esperada**
> 
> - **2 colunas** (versicolor e virginica); a setosa é a categoria de referência (0 nas duas).
> - Os códigos 0, 1, 2 criariam uma ordem que não existe: o modelo entenderia que virginica (2) é "maior" que setosa (0).

**Total: 10 pontos.**
