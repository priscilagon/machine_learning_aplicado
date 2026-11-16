# Questão 18 · Aula 18: Reprodutibilidade, interpretabilidade e análise de erros

> **Notebook:** [`ML_Aplicado_Iris_Completo_Aulas_1_a_20.ipynb`](../../notebooks/iris/ML_Aplicado_Iris_Completo_Aulas_1_a_20.ipynb) · **Consulte:** Células 18.1 a 18.6; Tabelas 18.1 a 18.8.
> Cada questão vale **10 pontos**.

Cinco execuções da mesma floresta pequena deram, sem semente, 0,933; 0,933; 0,933; 0,900; 0,900 e, com semente 42, 0,933 em todas. Pela validação cruzada nas 120 flores de desenvolvimento, os acertos foram 40 de 40 (setosa), 38 de 40 (versicolor) e 37 de 40 (virginica). A pasta de entrega tem seis arquivos.

**Dados do notebook (Tabela 18.4: importância das medidas)**

| Medida | Logística: \|coef.\| médio | Floresta: impureza | Permutação: queda da acurácia |
|---|---|---|---|
| larg_petala | 1,622 | 0,440 | 0,202 |
| comp_petala | 1,081 | 0,419 | 0,186 |
| larg_sepala | 0,529 | 0,006 | 0,071 |
| comp_sepala | 0,661 | 0,136 | 0,061 |

## Itens

**a)** Quantos valores distintos de acurácia aparecem sem semente e com semente? Por que fixar a semente é indispensável para reproduzir um resultado? *(2 pontos)*

**b)** Liste os seis arquivos da pasta `entrega_projeto_iris/` e a função de cada um. Cite um item que deve ir no `.gitignore` e um que nunca pode subir ao GitHub. *(3 pontos)*

**c)** Compare as três importâncias da tabela. Elas concordam? Por que podem discordar e por que importância não é causa? *(2 pontos)*

**d)** Calcule a acurácia global em validação cruzada e o recall de cada espécie. Onde estão os erros e o que o projeto deve fazer com eles? *(3 pontos)*

