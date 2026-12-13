# Gabarito · Questão 06 · Aula 6: Regressão linear: comprimento da pétala

> Enunciado: [`atividades_avaliativas/notebook_iris/questao06_regressao_linear_comprimento_da_petala.md`](../../../atividades_avaliativas/notebook_iris/questao06_regressao_linear_comprimento_da_petala.md).
> Aceite redações equivalentes e respostas corretas com raciocínio diferente do indicado. Em questões de cálculo, dê pontuação parcial a desenvolvimento correto com erro de arredondamento.

A reta simples do notebook (comp_petala em função de larg_petala) tem intercepto b0 = 1,0657 e coeficiente b1 = 2,2450. Os três modelos foram avaliados na validação; o baseline (média do treino) teve R² = −0,002. A meta do projeto é R² >= 0,90.

**Dados do notebook (Tabela 6.5)**

| Modelo | MAE (cm) | RMSE (cm) | R² |
|---|---|---|---|
| Baseline: média do treino | 1,559 | 1,758 | −0,002 |
| 1. Simples (larg_petala) | 0,431 | 0,536 | 0,907 |
| 2. Múltipla (3 medidas) | 0,225 | 0,284 | 0,974 |
| 3. Múltipla (3 medidas + espécie) | 0,174 | 0,233 | 0,982 |

## Itens e respostas esperadas

**a)** Use a reta simples para prever o comprimento da pétala de flores com `larg_petala` = 1,0 cm e 2,0 cm. Interprete b1. *(3 pontos)*

> **Resposta esperada**
> 
> - 1,0: 1,0657 + 2,2450 × 1,0 = **3,31 cm**.
> - 2,0: 1,0657 + 2,2450 × 2,0 = **5,56 cm**.
> - b1: a cada **+1 cm** de largura da pétala, o comprimento previsto aumenta cerca de **2,24 cm**.

**b)** Quanto o MAE caiu, em porcentagem, do modelo 1 para o modelo 3? Todos os modelos superam o baseline e a meta do projeto? *(3 pontos)*

> **Resposta esperada**
> 
> - Queda: (0,431 − 0,174) / 0,431 = 0,257 / 0,431 ≈ **59,6%**.
> - Todos superam o baseline (R² −0,002). Todos atingem a meta R² >= 0,90 na validação (0,907; 0,974; 0,982), mas o teste só é aberto na Aula 13.

**c)** Nos resíduos do modelo 3, a média foi 0,060 cm, o desvio 0,229 cm e o maior erro por falta 0,561 cm. O que a média perto de zero indica? O que um padrão curvo no gráfico de resíduos indicaria? *(2 pontos)*

> **Resposta esperada**
> 
> - Média perto de zero: o modelo **não erra sistematicamente** para mais nem para menos.
> - Padrão curvo (ou funil) nos resíduos: a relação não é bem descrita por uma reta ou a variância dos erros não é constante; sugere outro modelo ou outra variável.

**d)** No modelo 3, o coeficiente de `especie_virginica` é 1,886. O que ele significa? *(2 pontos)*

> **Resposta esperada**
> 
> - Mantidas as outras medidas, uma virginica tem comprimento de pétala previsto **1,886 cm maior** que uma setosa (a categoria de referência).

**Total: 10 pontos.**
