# Gabarito · Questão 16 · Aula 16: Hierárquico, DBSCAN e comparação de métodos

> Enunciado: [`atividades_avaliativas/notebook_iris/questao16_hierarquico_dbscan_e_comparacao_de_metodos.md`](../../../atividades_avaliativas/notebook_iris/questao16_hierarquico_dbscan_e_comparacao_de_metodos.md).
> Aceite redações equivalentes e respostas corretas com raciocínio diferente do indicado. Em questões de cálculo, dê pontuação parcial a desenvolvimento correto com erro de arredondamento.

O notebook comparou ligações no agrupamento hierárquico, varreu o parâmetro `eps` do DBSCAN (min_samples = 5) e comparou K-Means, hierárquico e DBSCAN em três conjuntos **artificiais** (círculos, luas e blocos).

**Dados do notebook (Tabelas 16.1 e 16.2, trechos)**

| Método / parâmetro | Grupos | Detalhe | ARI | Silhueta |
|---|---|---|---|---|
| Hierárquico ward | 3 | 71 / 49 / 30 | 0,615 | 0,446 |
| Hierárquico single | 3 | 100 / 49 / 1 | 0,558 | 0,503 |
| DBSCAN eps = 0,3 | 3 | 120 ruídos (80%) | 0,088 | 0,637 |
| DBSCAN eps = 0,7 | 2 | 8 ruídos | 0,532 | 0,610 |

## Itens e respostas esperadas

**a)** Por que a ligação "single" teve a maior silhueta (0,503) mesmo sendo a pior na prática? O que o dendrograma mostra? *(2 pontos)*

> **Resposta esperada**
> 
> - A single liga flores em **corrente** e isola pontos extremos (um grupo com UMA flor); esses grupos minúsculos inflam a silhueta. Um número isolado pode enganar.
> - O dendrograma mostra a **sequência de fusões** e a altura em que ocorrem; cortá-lo em uma altura define o número de grupos.

**b)** No DBSCAN, o que são `eps` e `min_samples`? Por que eps = 0,3 foi rejeitado e eps = 0,7 escolhido (regra: >= 2 grupos e <= 10% de ruído)? Verifique a porcentagem de ruído de eps = 0,7. *(3 pontos)*

> **Resposta esperada**
> 
> - `eps` = raio da vizinhança; `min_samples` = nº mínimo de pontos na vizinhança para um ponto ser "central". Pontos sem vizinhança suficiente são **ruído**.
> - eps = 0,3: 120 de 150 = **80%** de ruído, inaceitável.
> - eps = 0,7: 8/150 = **5,3%** de ruído e 2 grupos: atende à regra.

**c)** Em luas e círculos (conjuntos artificiais), o K-Means teve ARI de 0,247 e −0,003, enquanto o DBSCAN teve 1,000. Explique. *(3 pontos)*

> **Resposta esperada**
> 
> - O K-Means assume grupos **esféricos/convexos** em torno de centroides: não separa formas curvas ou aninhadas (o ARI ≈ 0 nos círculos equivale ao acaso).
> - O DBSCAN agrupa por **densidade**, aceita formatos livres e identifica ruído.
> - Não existe método melhor para tudo.

**d)** Nas íris, qual método você recomendaria ao botânico para descrever "três espécies" e qual para descrever a estrutura natural dos dados? Justifique com a Tabela 16.4. *(2 pontos)*

> **Resposta esperada**
> 
> - Para três grupos descritíveis: **K-Means (k = 3)** (ARI 0,620) ou hierárquico ward (0,615): grupos de tamanho parecido e fáceis de explicar.
> - Para a estrutura **natural**: o DBSCAN (eps = 0,7) revela 2 blocos (setosa e versicolor + virginica), coerente com a silhueta.
> Aceitar outra escolha desde que justificada pelo formato dos grupos, tamanho da base e necessidade de explicar.

**Total: 10 pontos.**
