# Aula 16 — Agrupamento hierárquico e DBSCAN (noção)
**Projeto Não Supervisionado — NS3 · Produto: Quiz de técnicas + comparação no diário**

### Hierárquico aglomerativo
Cada ponto começa sozinho; os **dois grupos mais próximos** são fundidos sucessivamente. O **dendrograma** mostra a árvore de fusões; **cortar a altura** define os clusters. Critérios de ligação: **ward** (minimiza o aumento da variância), **complete** (maior distância), **average**, **single** (menor distância; gera "correntes").

### DBSCAN (densidade)
Ponto **central** = tem ≥ `min_samples` vizinhos num raio `eps`. Une pontos centrais próximos; **não exige k**, acha formas arbitrárias e marca **ruído (−1)**. Muito sensível a `eps`; sofre quando as densidades variam.

| | K-Means | Hierárquico | DBSCAN |
|---|---|---|---|
| Informa k? | sim | pode escolher depois (dendrograma) | **não** |
| Formato dos grupos | esféricos | depende da ligação | **qualquer** |
| Ruído/outliers | não trata | não trata | **marca como ruído** |

### Resumo da aula 16
- **Hierárquico:** dendrograma, corte define k; **ligação** muda o resultado. **DBSCAN:** densidade, sem k, com ruído, sensível a `eps`.
- Compare técnicas por **silhueta, ARI e ruído**, e pela **interpretabilidade**.

**Para pensar:** (1) Em que situação o DBSCAN supera o K-Means? (2) Por que a silhueta do DBSCAN deve excluir o ruído?

---
**Onde praticar:** [`Guia_Completo_Machine_Learning_IBGE.ipynb`](../../notebooks/00_guia_completo/Guia_Completo_Machine_Learning_IBGE.ipynb) (seção da Aula 16).

[← Aula 15](aula_15.md) · [Índice](README.md) · [Aula 17 →](aula_17.md)
