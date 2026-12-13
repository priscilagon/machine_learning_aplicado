# Gabarito · Questão 08 · Aula 8: k-NN e árvore de decisão

> Enunciado: [`atividades_avaliativas/notebook_iris/questao08_k_nn_e_arvore_de_decisao.md`](../../../atividades_avaliativas/notebook_iris/questao08_k_nn_e_arvore_de_decisao.md).
> Aceite redações equivalentes e respostas corretas com raciocínio diferente do indicado. Em questões de cálculo, dê pontuação parcial a desenvolvimento correto com erro de arredondamento.

No k-NN, o notebook varreu valores de k e escolheu o maior k entre os empatados. Na árvore escolhida (profundidade 4), as regras foram: `comp_petala <= 2,45` → setosa; senão, `larg_petala > 1,65` → virginica; senão, `comp_petala <= 5,00` → versicolor; senão, `comp_sepala <= 6,15` → versicolor, e virginica caso contrário.

**Dados do notebook (Tabela 8.1)**

| k | Acurácia treino | Acurácia validação |
|---|---|---|
| 1 | 1,000 | 0,900 |
| 15 | 0,967 | 0,967 |
| 25 | 0,922 | 0,900 |

## Itens e respostas esperadas

**a)** Por que k = 1 tem acurácia 1,000 no treino e só 0,900 na validação? Por que o k-NN exige padronizar as medidas e a árvore não? *(3 pontos)*

> **Resposta esperada**
> 
> - Com k = 1, cada ponto de treino é o seu próprio vizinho mais próximo: acerta 100% do treino e **decora** o ruído (overfitting). Em k maior a decisão é suavizada.
> - O k-NN usa **distâncias**: uma medida de escala maior dominaria o cálculo.
> - A árvore compara cada variável com um limite, de forma independente: a escala não altera as divisões.

**b)** Na raiz, as 90 flores de treino têm 30 de cada espécie. Calcule o Gini da raiz. A primeira divisão isola 30 setosas (nó esquerdo) e deixa 60 flores (30 versicolor e 30 virginica) à direita. Calcule o Gini dos filhos e o Gini ponderado. *(3 pontos)*

> **Resposta esperada**
> 
> - Raiz: 1 − 3 × (1/3)² = **0,667**.
> - Filho esquerdo (só setosa): **0**. Filho direito: 1 − 2 × (1/2)² = **0,500**.
> - Ponderado: (30 × 0 + 60 × 0,5) / 90 = **0,333**. A divisão reduziu a impureza de 0,667 para 0,333.

**c)** Classifique, pelas regras da árvore: (X) comp_petala 4,0; larg_petala 1,3; comp_sepala 5,6. (Y) comp_petala 5,2; larg_petala 1,5; comp_sepala 6,5. (Z) comp_petala 5,0; larg_petala 1,9; comp_sepala 6,0. *(2 pontos)*

> **Resposta esperada**
> 
> - X: 4,0 > 2,45; 1,3 <= 1,65; 4,0 <= 5,00 → **versicolor**.
> - Y: 5,2 > 2,45; 1,5 <= 1,65; 5,2 > 5,00; comp_sepala 6,5 > 6,15 → **virginica**.
> - Z: 5,0 > 2,45; 1,9 > 1,65 → **virginica**.

**d)** As importâncias da árvore foram: comp_petala 0,516; larg_petala 0,468; comp_sepala 0,017; larg_sepala 0,000. O que isso diz sobre o uso das medidas? *(2 pontos)*

> **Resposta esperada**
> 
> - A árvore decide quase só com as **medidas da pétala** (0,516 + 0,468 = 98,4% da importância).
> - `larg_sepala` não foi usada (importância 0). Isso é coerente com a EDA: a sépala separa pouco as espécies.

**Total: 10 pontos.**
