# Gabarito · Questão 09 · Aula 9: Random Forest

> Enunciado: [`atividades_avaliativas/notebook_iris/questao09_random_forest.md`](../../../atividades_avaliativas/notebook_iris/questao09_random_forest.md).
> Aceite redações equivalentes e respostas corretas com raciocínio diferente do indicado. Em questões de cálculo, dê pontuação parcial a desenvolvimento correto com erro de arredondamento.

A floresta escolhida tem 200 árvores e `min_samples_leaf` = 8 (acurácia OOB 0,978; validação 0,933). Árvores individuais treinadas em 100 amostras bootstrap tiveram acurácia média de validação 0,911, pior 0,767 e melhor 0,967. Na regressão do comprimento da pétala, a floresta teve R² 0,983 e a regressão linear 0,982.

**Dados do notebook (Tabela 9.5: importância média e desvio entre árvores)**

| Medida | Importância média | Desvio entre árvores |
|---|---|---|
| larg_petala | 0,440 | 0,356 |
| comp_petala | 0,419 | 0,355 |
| comp_sepala | 0,136 | 0,233 |
| larg_sepala | 0,006 | 0,021 |

## Itens e respostas esperadas

**a)** Explique, em suas palavras, como a floresta é construída (duas fontes de aleatoriedade) e por que ela é mais estável que uma árvore sozinha. Use as acurácias do enunciado. *(3 pontos)*

> **Resposta esperada**
> 
> - Cada árvore é treinada em uma **amostra bootstrap** (sorteio com reposição) e, em cada divisão, considera apenas um **subconjunto aleatório de variáveis**. A previsão final é a **votação** das árvores.
> - Árvores sozinhas variam muito (de 0,767 a 0,967, amplitude de 0,200); a votação cancela erros que não são compartilhados: a floresta teve 0,933, acima da média das árvores (0,911) e sem o risco de uma árvore ruim.

**b)** O que é a acurácia OOB e por que ela é útil? Qual fração aproximada das amostras fica fora de cada bootstrap? *(3 pontos)*

> **Resposta esperada**
> 
> - Cada árvore não vê, em média, cerca de **36,8% (e⁻¹)** das amostras. Essas amostras "fora da sacola" (out-of-bag) servem como validação interna.
> - A OOB (0,978) estima o desempenho **usando só o treino**, sem gastar a validação nem o teste.

**c)** Na regressão, a floresta (R² 0,983) mal supera a regressão linear (0,982). Qual modelo você escolheria e por quê? Qual limitação da floresta de regressão o notebook menciona? *(2 pontos)*

> **Resposta esperada**
> 
> - A **regressão linear**: desempenho praticamente igual, mais simples e fácil de explicar (regra da simplicidade).
> - A floresta **não extrapola**: nunca prevê um valor fora da faixa vista no treino.

**d)** A importância de `larg_petala` (0,440) tem desvio de 0,356 entre as árvores. O que esse desvio alto indica? *(2 pontos)*

> **Resposta esperada**
> 
> - Que, em cada árvore, a importância varia muito (depende de quais variáveis foram sorteadas e de quais amostras entraram). As duas medidas da pétala são **correlacionadas** e dividem a importância entre si; a média é mais confiável que o valor de uma árvore.

**Total: 10 pontos.**
