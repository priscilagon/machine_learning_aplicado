# Proposta do Projeto Não Supervisionado

| Item | Definição |
|---|---|
| Pergunta | Existem perfis naturais de conjuntos de dados no catálogo? |
| Dados | Toda a base (sem alvo, sem divisão treino/teste) |
| Variáveis de agrupamento | `len_desc, len_nome, n_tags, tem_cartografia, eh_bc250, log_recursos` |
| Fora do agrupamento | `downloads`, `reusos` (usados só para interpretar) |
| Pré-processamento | padronização (z-score) |
| Técnicas | K-Means, hierárquico, DBSCAN, PCA, t-SNE |
| Critério de sucesso | silhueta > 0,25; grupos estáveis (ARI alto) e interpretáveis |

## Quadro de perfis (preencher na Aula 15)
| Cluster | Nome de negócio | Tamanho | Características | Downloads (mediana) |
|---|---|---|---|---|
| 0 | | | | |
| 1 | | | | |
| 2 | | | | |
