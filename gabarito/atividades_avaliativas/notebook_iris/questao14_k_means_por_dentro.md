# Gabarito · Questão 14 · Aula 14: K-Means por dentro

> Enunciado: [`atividades_avaliativas/notebook_iris/questao14_k_means_por_dentro.md`](../../../atividades_avaliativas/notebook_iris/questao14_k_means_por_dentro.md).
> Aceite redações equivalentes e respostas corretas com raciocínio diferente do indicado. Em questões de cálculo, dê pontuação parcial a desenvolvimento correto com erro de arredondamento.

As 4 medidas foram padronizadas e a coluna `especie` foi escondida do algoritmo; ela só serve para conferir o resultado pelo ARI. A implementação própria em NumPy e a do scikit-learn chegaram à mesma inércia (18,047) e ao mesmo ARI (0,886) na Célula 14.2. A tabela abaixo mostra o efeito da inicialização nas 4 medidas.

**Dados do notebook (Tabela 14.4)**

| Inicialização | Inércia mínima | Inércia máxima | ARI mínimo | ARI máximo |
|---|---|---|---|---|
| k-means++ | 140,966 | 142,111 | 0,592 | 0,645 |
| random | 140,966 | 192,037 | 0,429 | 0,645 |

## Itens e respostas esperadas

**a)** Descreva os passos do algoritmo K-Means implementado no notebook. *(3 pontos)*

> **Resposta esperada**
> 
> - 1) escolher k **centroides** iniciais; 2) **atribuir** cada ponto ao centroide mais próximo; 3) **recalcular** cada centroide como a média dos pontos do grupo; 4) repetir 2 e 3 até os centroides pararem de mudar (convergência).

**b)** O que é a inércia? Por que as variáveis foram padronizadas antes do agrupamento? *(2 pontos)*

> **Resposta esperada**
> 
> - Inércia = **soma dos quadrados das distâncias** de cada ponto ao centroide do seu grupo (quanto menor, mais compactos os grupos).
> - O K-Means usa distâncias: sem padronizar, a variável de maior escala dominaria. (A Aula 15 mostra, porém, que padronizar nem sempre melhora o ARI.)

**c)** Por que a inicialização "random" teve inércia máxima de 192,037, enquanto a mínima foi 140,966? Que regra prática o notebook recomenda? *(3 pontos)*

> **Resposta esperada**
> 
> - O K-Means converge para um **mínimo local** que depende dos centroides iniciais; uma inicialização ruim leva a uma solução pior (inércia 192,037).
> - Regra: usar **k-means++**, `n_init` >= 10 (fica a tentativa de menor inércia) e **fixar a semente** para o resultado ser repetível.

**d)** Explique o ARI (0 a 1) e por que a espécie só é usada no final. *(2 pontos)*

> **Resposta esperada**
> 
> - O ARI compara o agrupamento com rótulos conhecidos: **1** = grupos iguais às espécies; **0** = concordância de acaso.
> - O agrupamento é **não supervisionado**: a espécie não pode entrar no treino; serve só para **conferir** o resultado.

**Total: 10 pontos.**
