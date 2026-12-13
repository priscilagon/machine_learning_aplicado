# Gabarito · Questão 17 · Aula 17: Redução de dimensionalidade: PCA e t-SNE

> Enunciado: [`atividades_avaliativas/notebook_iris/questao17_reducao_de_dimensionalidade_pca_e_t_sne.md`](../../../atividades_avaliativas/notebook_iris/questao17_reducao_de_dimensionalidade_pca_e_t_sne.md).
> Aceite redações equivalentes e respostas corretas com raciocínio diferente do indicado. Em questões de cálculo, dê pontuação parcial a desenvolvimento correto com erro de arredondamento.

O PCA foi aplicado às 4 medidas padronizadas. A tabela mostra a variância e as cargas (loadings). Ao usar 1, 2, 3 e 4 componentes como entrada da regressão logística, a acurácia em validação cruzada foi 0,917; 0,917; 0,958 e 0,958. A confiabilidade da vizinhança (trustworthiness) do t-SNE foi 0,981; 0,990 e 0,987 para perplexity 5, 20 e 40.

**Dados do notebook (Tabela 17.1)**

| Componente | Variância (%) | Acumulada (%) | Carga comp_sepala | Carga larg_sepala | Carga comp_petala | Carga larg_petala |
|---|---|---|---|---|---|---|
| PC1 | 72,77 | 72,77 | 0,522 | −0,263 | 0,581 | 0,566 |
| PC2 | 23,03 | 95,80 | 0,372 | 0,926 | 0,021 | 0,065 |
| PC3 | 3,68 | 99,48 | — | — | — | — |
| PC4 | 0,52 | 100,00 | — | — | — | — |

## Itens e respostas esperadas

**a)** Quantos componentes são necessários para manter pelo menos 99% da variância? O que se perde ao resumir as 4 medidas em 2 componentes? *(2 pontos)*

> **Resposta esperada**
> 
> - **3 componentes** (99,48%).
> - Com 2 componentes mantêm-se 95,80% da variância; perdem-se 4,20%, e a acurácia da logística cai de 0,958 para 0,917 (alguma informação útil para separar versicolor e virginica fica nos componentes descartados).

**b)** Interprete PC1 e PC2 a partir das cargas. *(3 pontos)*

> **Resposta esperada**
> 
> - **PC1**: `comp_petala`, `larg_petala` e `comp_sepala` com o **mesmo sinal** e pesos parecidos: eixo de "tamanho geral da flor" (explica 72,77%).
> - **PC2**: dominado por `larg_sepala` (0,926): separa flores de sépala larga e estreita, independentemente do tamanho.

**c)** Cite três cuidados ao usar o t-SNE. Escolher a perplexity 20 só porque a trustworthiness foi maior é suficiente? *(2 pontos)*

> **Resposta esperada**
> 
> - (1) rodar com mais de uma perplexity e mais de uma semente; (2) **não medir distâncias** entre grupos; (3) **não usar** o t-SNE como entrada de modelos.
> - Não é suficiente: as diferenças (0,990 contra 0,987) são pequenas; a figura e a estabilidade entre sementes também devem ser avaliadas.

**d)** Na tabela da "maldição da dimensionalidade", a razão (maior − menor)/menor das distâncias cai de 289,739 (2 dimensões) para 0,158 (1.000 dimensões). O que isso significa para métodos baseados em distância? *(3 pontos)*

> **Resposta esperada**
> 
> - Em muitas dimensões, as distâncias entre pontos ficam **quase iguais** (concentração de distâncias): "perto" e "longe" perdem sentido.
> - k-NN, K-Means e DBSCAN, que dependem de distâncias, perdem qualidade. Por isso se usam seleção de variáveis e PCA.
> - As íris têm 4 dimensões: o problema não aparece aqui.

**Total: 10 pontos.**
