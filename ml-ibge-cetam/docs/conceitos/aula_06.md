# Aula 6 — Modelos supervisionados I: Regressão Linear
**Fase 4 do projeto — Modelagem (regressão linear / baseline)**

### Ideia
A regressão linear prevê um **número** como uma soma ponderada das variáveis:

$$\hat{y} = b_0 + b_1 x_1 + b_2 x_2 + \dots + b_n x_n$$

- $b_0$ é o **intercepto**; cada $b_j$ é o **coeficiente**: quanto $\hat{y}$ muda quando $x_j$ aumenta 1 unidade, **mantidas as demais constantes**.
- Os coeficientes são escolhidos para **minimizar o erro quadrático** (método dos **mínimos quadrados**, OLS): $\min \sum (y_i - \hat{y}_i)^2$.
- Na regressão simples (1 variável): $b_1 = \dfrac{\text{cov}(x,y)}{\text{var}(x)}$ e $b_0 = \bar{y} - b_1\bar{x}$.
- Com features **padronizadas**, os coeficientes ficam na mesma unidade e **podem ser comparados**.

### Baseline
Todo projeto começa por um **baseline**: aqui, prever sempre a **média** do treino. Um modelo só tem valor se superá-lo.

### Pressupostos e cuidados
Relação aproximadamente linear; resíduos sem padrão; variáveis explicativas pouco correlacionadas entre si (multicolinearidade); sensibilidade a outliers. **Coeficiente não é causalidade.**

### Resumo da aula 6
- Regressão linear = soma ponderada; coeficientes por **mínimos quadrados** (equação normal).
- **Baseline** (média) é o ponto de partida; **R²** compara o modelo com ele; **MAE em "vezes"** (exp) traduz o erro para downloads.
- Coeficientes com features padronizadas são comparáveis, mas **não provam causa**.

**Para pensar:** (1) O que um R² negativo significaria? (2) Por que `len_desc` pode ter coeficiente negativo sem que o tamanho do texto "cause" menos downloads?

---
**Onde praticar:** [`Guia_Completo_Machine_Learning_IBGE.ipynb`](../../notebooks/00_guia_completo/Guia_Completo_Machine_Learning_IBGE.ipynb) (seção da Aula 6).

[← Aula 05](aula_05.md) · [Índice](README.md) · [Aula 07 →](aula_07.md)
