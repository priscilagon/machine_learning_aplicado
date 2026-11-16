# Questão 06 · Aula 6: Regressão linear: comprimento da pétala

> **Notebook:** [`ML_Aplicado_Iris_Completo_Aulas_1_a_20.ipynb`](../../notebooks/iris/ML_Aplicado_Iris_Completo_Aulas_1_a_20.ipynb) · **Consulte:** Células 6.1 a 6.3; Tabelas 6.1 a 6.5.
> Cada questão vale **10 pontos**.

A reta simples do notebook (comp_petala em função de larg_petala) tem intercepto b0 = 1,0657 e coeficiente b1 = 2,2450. Os três modelos foram avaliados na validação; o baseline (média do treino) teve R² = −0,002. A meta do projeto é R² >= 0,90.

**Dados do notebook (Tabela 6.5)**

| Modelo | MAE (cm) | RMSE (cm) | R² |
|---|---|---|---|
| Baseline: média do treino | 1,559 | 1,758 | −0,002 |
| 1. Simples (larg_petala) | 0,431 | 0,536 | 0,907 |
| 2. Múltipla (3 medidas) | 0,225 | 0,284 | 0,974 |
| 3. Múltipla (3 medidas + espécie) | 0,174 | 0,233 | 0,982 |

## Itens

**a)** Use a reta simples para prever o comprimento da pétala de flores com `larg_petala` = 1,0 cm e 2,0 cm. Interprete b1. *(3 pontos)*

**b)** Quanto o MAE caiu, em porcentagem, do modelo 1 para o modelo 3? Todos os modelos superam o baseline e a meta do projeto? *(3 pontos)*

**c)** Nos resíduos do modelo 3, a média foi 0,060 cm, o desvio 0,229 cm e o maior erro por falta 0,561 cm. O que a média perto de zero indica? O que um padrão curvo no gráfico de resíduos indicaria? *(2 pontos)*

**d)** No modelo 3, o coeficiente de `especie_virginica` é 1,886. O que ele significa? *(2 pontos)*

