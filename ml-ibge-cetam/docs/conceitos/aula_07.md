# Aula 7 — Modelos supervisionados II: Regressão Logística
**Fase 4 do projeto — Modelagem (regressão logística)**

### Ideia
Apesar do nome, é um modelo de **classificação**. Ela calcula uma soma ponderada (como na regressão linear) e a transforma em **probabilidade** pela função **sigmoide**:

$$P(y=1\mid x) = \frac{1}{1+e^{-z}}, \qquad z = b_0 + b_1x_1+\dots+b_nx_n$$

- **Odds** (chance) $= p/(1-p)$; **log-odds** $= \ln\big(p/(1-p)\big) = z$. Por isso o modelo é *linear nos log-odds*.
- **Razão de chances (odds ratio)** $= e^{b_j}$: quanto as chances de classe 1 se multiplicam quando $x_j$ aumenta 1 unidade (em desvios-padrão, se padronizada).
- **Limiar de decisão** (padrão 0,5): prevê classe 1 se $p \ge$ limiar. Mudar o limiar troca **precisão** por **recall**.
- O ajuste minimiza a **log-loss** (entropia cruzada).

### Matriz de confusão e métricas
| | Previsto 0 | Previsto 1 |
|---|---|---|
| **Real 0** | VN (verdadeiro negativo) | FP (falso positivo) |
| **Real 1** | FN (falso negativo) | VP (verdadeiro positivo) |

Acurácia $=\frac{VP+VN}{total}$ · Precisão $=\frac{VP}{VP+FP}$ · Recall $=\frac{VP}{VP+FN}$ · F1 $=\frac{2\cdot P\cdot R}{P+R}$

### Resumo da aula 7
- A regressão logística devolve **probabilidades**; o **limiar** converte em classe.
- Coeficientes → **razões de chances** ($e^b$). Mudar o limiar **troca precisão por recall**.
- Matriz de confusão: **VP, VN, FP, FN** → acurácia, precisão, recall, F1.

**Para pensar:** (1) Para o IBGE, é pior um FN ou um FP? (2) Por que o limiar 0,5 não é obrigatório?

---
**Onde praticar:** [`Guia_Completo_Machine_Learning_IBGE.ipynb`](../../notebooks/00_guia_completo/Guia_Completo_Machine_Learning_IBGE.ipynb) (seção da Aula 7).

[← Aula 06](aula_06.md) · [Índice](README.md) · [Aula 08 →](aula_08.md)
