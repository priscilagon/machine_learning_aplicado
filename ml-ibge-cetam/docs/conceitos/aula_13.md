# Aula 13 — Overfitting, underfitting, regularização e Laboratório de Avaliação
**Fase 5 do projeto — Seleção do modelo · Produto: Relatório do Laboratório de Avaliação e Comparação de Modelos**

### Viés e variância
| | **Underfitting** (alto viés) | **Bom ajuste** | **Overfitting** (alta variância) |
|---|---|---|---|
| Treino | ruim | bom | **muito bom** |
| Validação | ruim | bom | **ruim** |
| Causa | modelo simples demais | complexidade adequada | modelo complexo demais / poucos dados |

Remédios do overfitting: **mais dados**, **modelo mais simples**, **regularização**, **validação cruzada**, *early stopping*, **poda** de árvores.

### Regularização
Adiciona uma **penalidade** aos coeficientes grandes:
- **Ridge (L2):** $\min \sum(y-\hat y)^2+\alpha\sum b_j^2$ → **encolhe** os coeficientes.
- **Lasso (L1):** $\min \sum(y-\hat y)^2+\alpha\sum |b_j|$ → pode **zerar** coeficientes (seleciona variáveis).
- Na regressão logística o parâmetro **C** é o inverso da força: **C pequeno = regularização forte**.

### Ajuste de hiperparâmetros
**Hiperparâmetros** são escolhas feitas *antes* do treino (profundidade, k, C...). **GridSearchCV** testa combinações com validação cruzada.

### Laboratório de Avaliação
Comparar **todos os modelos com o mesmo protocolo**: mesmos dados, mesma validação cruzada, mesmas métricas e mesma semente. Só então escolher — e avaliar **uma única vez** no teste.

### Resumo da aula 13
- **Underfitting** (treino e validação ruins) x **overfitting** (treino ótimo, validação ruim); o **gap** treino-CV mostra o problema.
- **Ridge** encolhe, **Lasso** zera; em logística, **C** pequeno = regularização forte.
- **GridSearchCV** ajusta hiperparâmetros; o **Laboratório** compara modelos com o **mesmo protocolo** e usa **média ± desvio**.
- Só é "melhor" quando a diferença supera a variação entre folds.

**Para pensar:** (1) Por que o melhor F1 do GridSearchCV é otimista? (2) Quando preferir um modelo mais simples ao vencedor por pouco?

---
**Onde praticar:** [`Guia_Completo_Machine_Learning_IBGE.ipynb`](../../notebooks/00_guia_completo/Guia_Completo_Machine_Learning_IBGE.ipynb) (seção da Aula 13).

[← Aula 12](aula_12.md) · [Índice](README.md) · [Aula 14 →](aula_14.md)
