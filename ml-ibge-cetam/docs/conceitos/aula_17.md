# Aula 17 — Redução de dimensionalidade: PCA (aplicação) e t-SNE (noção)
**Projeto Não Supervisionado — NS4 · Produto: Notebook e resumo do Projeto Não Supervisionado**

### PCA (Análise de Componentes Principais)
Projeta os dados em **novos eixos** (componentes), **não correlacionados** e ordenados pela **variância** que explicam. Matematicamente, são os **autovetores da matriz de covariância**; os **autovalores** medem a variância de cada eixo.
- **Variância explicada** (acumulada) decide quantos componentes manter (p.ex. 95%).
- **Loadings** mostram quais variáveis compõem cada componente.
- Linear; exige padronização; perde informação ao reduzir.

### t-SNE
Técnica **não linear** para **visualização**: preserva **vizinhanças locais**. **Distâncias entre grupos e tamanhos dos grupos no gráfico não têm interpretação direta**; depende de `perplexity` e semente. Serve para explorar, **não para medir**.

### Resumo da aula 17
- **PCA:** autovetores da covariância; **variância explicada** e **loadings** guiam a redução; reduzir demais perde informação.
- **t-SNE:** só para visualizar vizinhanças; **perplexity** muda o desenho.

**Para pensar:** (1) PC1 e PC2 explicam variância suficiente para concluir sobre os clusters? (2) Por que não interpretar distâncias entre grupos no t-SNE?

---
**Onde praticar:** [`Guia_Completo_Machine_Learning_IBGE.ipynb`](../../notebooks/00_guia_completo/Guia_Completo_Machine_Learning_IBGE.ipynb) (seção da Aula 17).

[← Aula 16](aula_16.md) · [Índice](README.md) · [Aula 18 →](aula_18.md)
