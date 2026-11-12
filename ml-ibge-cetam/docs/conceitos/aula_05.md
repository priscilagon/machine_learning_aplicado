# Aula 5 — Preparação de dados II: escala, encoding e divisão treino/validação/teste
**Fase 3 do projeto — Pré-processamento (escala, encoding, divisão)**

### Escalonamento de variáveis
| Técnica | Fórmula | Resultado | Quando usar |
|---|---|---|---|
| **Padronização (z-score)** | $z = (x - \mu)/\sigma$ | média 0, desvio 1 | k-NN, SVM, regressão, PCA, K-Means |
| **Normalização (min-max)** | $x' = (x - x_{min})/(x_{max} - x_{min})$ | intervalo [0, 1] | redes neurais, algoritmos que exigem limites |
| **Robusta** | $(x - \text{mediana})/\text{IQR}$ | pouco afetada por outliers | dados com muitos outliers |

**Árvores e Random Forest não precisam de escala** (cortam por limiar). Modelos de **distância ou margem** (k-NN, SVM, K-Means) **exigem**.

### Encoding de variáveis categóricas
- **One-hot:** uma coluna 0/1 por categoria — para variáveis **nominais** (sem ordem). Evita criar uma ordem falsa.
- **Ordinal:** números 0, 1, 2... respeitando a ordem — apenas para variáveis **ordinais** (baixa < média < alta).
- **Alvo:** a variável-alvo categórica é codificada em 0/1 (como `popular`).

### Divisão dos dados: treino / validação / teste
- **Treino (60%):** ajusta os parâmetros do modelo. **Validação (20%):** compara modelos e ajusta hiperparâmetros. **Teste (20%):** estimativa final, **usada uma única vez**.
- **Estratificada:** mantém a proporção das classes em cada parte.
- **Vazamento no pré-processamento:** o escalonador/imputador deve ser **ajustado (`fit`) só no treino** e apenas **aplicado (`transform`)** à validação e ao teste.
- **Pipeline** encadeia pré-processamento e modelo, garantindo que o `fit` ocorra só com o treino dentro de cada validação.

### Resumo da aula 5
- **Padronização/min-max/robusta** mudam a escala, não a forma da distribuição; modelos de distância e margem **exigem** escala.
- **One-hot** para nominais; **ordinal** só quando há ordem.
- Divisão **60/20/20 estratificada**; o teste é usado **uma única vez**; `fit` do pré-processamento **só no treino**.
- Acurácia quase perfeita é **sinal de alerta** de vazamento.

**Para pensar:** (1) Por que a Random Forest dispensa padronização? (2) O que acontece se o scaler for ajustado com a base toda? (3) Por que a validação existe separada do teste?

---
**Onde praticar:** [`Guia_Completo_Machine_Learning_IBGE.ipynb`](../../notebooks/00_guia_completo/Guia_Completo_Machine_Learning_IBGE.ipynb) (seção da Aula 5).

[← Aula 04](aula_04.md) · [Índice](README.md) · [Aula 06 →](aula_06.md)
