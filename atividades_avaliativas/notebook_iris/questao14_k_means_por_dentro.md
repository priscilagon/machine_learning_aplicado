# Questão 14 · Aula 14: K-Means por dentro

> **Notebook:** [`ML_Aplicado_Iris_Completo_Aulas_1_a_20.ipynb`](../../notebooks/iris/ML_Aplicado_Iris_Completo_Aulas_1_a_20.ipynb) · **Consulte:** Células 14.1 a 14.3; Tabelas 14.1 a 14.4.
> Cada questão vale **10 pontos**.

As 4 medidas foram padronizadas e a coluna `especie` foi escondida do algoritmo; ela só serve para conferir o resultado pelo ARI. A implementação própria em NumPy e a do scikit-learn chegaram à mesma inércia (18,047) e ao mesmo ARI (0,886) na Célula 14.2. A tabela abaixo mostra o efeito da inicialização nas 4 medidas.

**Dados do notebook (Tabela 14.4)**

| Inicialização | Inércia mínima | Inércia máxima | ARI mínimo | ARI máximo |
|---|---|---|---|---|
| k-means++ | 140,966 | 142,111 | 0,592 | 0,645 |
| random | 140,966 | 192,037 | 0,429 | 0,645 |

## Itens

**a)** Descreva os passos do algoritmo K-Means implementado no notebook. *(3 pontos)*

**b)** O que é a inércia? Por que as variáveis foram padronizadas antes do agrupamento? *(2 pontos)*

**c)** Por que a inicialização "random" teve inércia máxima de 192,037, enquanto a mínima foi 140,966? Que regra prática o notebook recomenda? *(3 pontos)*

**d)** Explique o ARI (0 a 1) e por que a espécie só é usada no final. *(2 pontos)*

