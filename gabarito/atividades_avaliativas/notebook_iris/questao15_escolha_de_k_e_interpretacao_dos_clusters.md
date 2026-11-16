# Gabarito · Questão 15 · Aula 15: Escolha de k e interpretação dos clusters

> Enunciado: [`atividades_avaliativas/notebook_iris/questao15_escolha_de_k_e_interpretacao_dos_clusters.md`](../../../atividades_avaliativas/notebook_iris/questao15_escolha_de_k_e_interpretacao_dos_clusters.md).
> Aceite redações equivalentes e respostas corretas com raciocínio diferente do indicado. Em questões de cálculo, dê pontuação parcial a desenvolvimento correto com erro de arredondamento.

O notebook comparou k de 2 a 8 e depois descreveu os grupos para k = 3. Abaixo, os critérios para k = 2, 3 e 4 e a tabela de contingência entre grupos e espécies.

**Dados do notebook (Tabelas 15.1 e 15.3)**

| k | Inércia | Silhueta | Davies-Bouldin | Grupo → espécies |
|---|---|---|---|---|
| 2 | 223,732 | 0,580 | 0,598 | — |
| 3 | 140,966 | 0,459 | 0,835 | G1: 50 setosa \| G2: 39 versicolor, 14 virginica \| G3: 11 versicolor, 36 virginica |
| 4 | 114,618 | 0,385 | 0,873 | — |

## Itens e respostas esperadas

**a)** Qual k a silhueta aponta como o melhor? Por que o notebook escolheu k = 3? Qual a lição? *(3 pontos)*

> **Resposta esperada**
> 
> - A silhueta é maior em **k = 2** (0,580): há um grupo muito bem separado (setosa) e outro maior (versicolor + virginica, que se sobrepõem).
> - Escolheu-se k = 3 por **razão de domínio** (distinguir as 3 espécies), sabendo que o par versicolor/virginica não se separa de forma nítida.
> - Lição: os indicadores orientam, mas a decisão final combina números e conhecimento do problema.

**b)** Calcule a pureza do agrupamento com k = 3, rotulando cada grupo pela espécie majoritária. *(2 pontos)*

> **Resposta esperada**
> 
> - (50 + 39 + 36) / 150 = 125/150 = **0,833 (83,3%)**.
> - Os 25 erros estão no par versicolor/virginica.

**c)** A inércia de k = 2 para k = 3 caiu quanto? E de 3 para 4? Por que a inércia sozinha não serve para escolher k? *(2 pontos)*

> **Resposta esperada**
> 
> - 223,732 − 140,966 = **82,766**; 140,966 − 114,618 = **26,348** (o "cotovelo" está em k = 3).
> - A inércia **sempre diminui** quando k aumenta (com k = n seria 0): é preciso olhar a queda e outros critérios (silhueta, Davies-Bouldin, Calinski-Harabasz).

**d)** Sem padronizar, o ARI foi 0,730 e a silhueta 0,553; com padronização, 0,620 e 0,459. Explique por que padronizar piorou e qual cuidado geral decorre disso. *(3 pontos)*

> **Resposta esperada**
> 
> - Todas as medidas já estão em cm e em escala parecida. Ao padronizar, a **largura da sépala** (que pouco separa as espécies) passa a pesar tanto quanto as medidas da pétala (que separam muito).
> - Regra geral: padronize, mas **confira**; não existe receita única.

**Total: 10 pontos.**
