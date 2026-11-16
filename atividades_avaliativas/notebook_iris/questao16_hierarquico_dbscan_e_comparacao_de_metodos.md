# Questão 16 · Aula 16: Hierárquico, DBSCAN e comparação de métodos

> **Notebook:** [`ML_Aplicado_Iris_Completo_Aulas_1_a_20.ipynb`](../../notebooks/iris/ML_Aplicado_Iris_Completo_Aulas_1_a_20.ipynb) · **Consulte:** Células 16.1 a 16.4; Tabelas 16.1 a 16.4.
> Cada questão vale **10 pontos**.

O notebook comparou ligações no agrupamento hierárquico, varreu o parâmetro `eps` do DBSCAN (min_samples = 5) e comparou K-Means, hierárquico e DBSCAN em três conjuntos **artificiais** (círculos, luas e blocos).

**Dados do notebook (Tabelas 16.1 e 16.2, trechos)**

| Método / parâmetro | Grupos | Detalhe | ARI | Silhueta |
|---|---|---|---|---|
| Hierárquico ward | 3 | 71 / 49 / 30 | 0,615 | 0,446 |
| Hierárquico single | 3 | 100 / 49 / 1 | 0,558 | 0,503 |
| DBSCAN eps = 0,3 | 3 | 120 ruídos (80%) | 0,088 | 0,637 |
| DBSCAN eps = 0,7 | 2 | 8 ruídos | 0,532 | 0,610 |

## Itens

**a)** Por que a ligação "single" teve a maior silhueta (0,503) mesmo sendo a pior na prática? O que o dendrograma mostra? *(2 pontos)*

**b)** No DBSCAN, o que são `eps` e `min_samples`? Por que eps = 0,3 foi rejeitado e eps = 0,7 escolhido (regra: >= 2 grupos e <= 10% de ruído)? Verifique a porcentagem de ruído de eps = 0,7. *(3 pontos)*

**c)** Em luas e círculos (conjuntos artificiais), o K-Means teve ARI de 0,247 e −0,003, enquanto o DBSCAN teve 1,000. Explique. *(3 pontos)*

**d)** Nas íris, qual método você recomendaria ao botânico para descrever "três espécies" e qual para descrever a estrutura natural dos dados? Justifique com a Tabela 16.4. *(2 pontos)*

