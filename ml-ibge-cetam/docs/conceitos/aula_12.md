# Aula 12 — Avaliação e validação II: métricas de regressão e validação cruzada
**Fase 5 do projeto — Avaliação (regressão e validação cruzada) · Produto: seção "Avaliação" do notebook**

### Métricas de regressão
$$\text{MAE}=\frac1n\sum|y_i-\hat y_i| \qquad \text{RMSE}=\sqrt{\frac1n\sum(y_i-\hat y_i)^2} \qquad R^2=1-\frac{\sum(y_i-\hat y_i)^2}{\sum(y_i-\bar y)^2}$$
- **MAE:** erro médio na unidade do alvo; trata todos os erros de forma linear.
- **RMSE:** eleva ao quadrado, então **penaliza erros grandes**; RMSE ≫ MAE indica erros grandes concentrados.
- **R²:** fração da variância explicada em relação ao baseline (média). 1 = perfeito; 0 = igual ao baseline; **negativo = pior que a média**.
- **Resíduos** $=y-\hat y$ devem se espalhar em torno de 0 sem padrão. Padrões indicam relação não capturada.

### Validação cruzada (k-fold)
Divide os dados em **k partes (folds)**; treina com k−1 e avalia na restante, **k vezes**. Resultado: **média e desvio-padrão** do desempenho — estimativa mais estável que uma única divisão.
- **StratifiedKFold:** mantém a proporção das classes em cada fold (classificação). **KFold:** divisão simples (regressão).
- Use **sempre** para comparar modelos; mantenha o **teste** intocado.

### Resumo da aula 12
- **MAE** (linear), **RMSE** (penaliza erros grandes), **R²** (comparação com a média); **resíduos** revelam o que o modelo não captura.
- **Validação cruzada** dá média ± desvio; é a forma correta de comparar modelos; o **teste** só no final.

**Para pensar:** (1) Por que o RMSE na escala original é tão maior que o MAE? (2) Quando a diferença entre dois modelos é "conclusiva"?

---
**Onde praticar:** [`Guia_Completo_Machine_Learning_IBGE.ipynb`](../../notebooks/00_guia_completo/Guia_Completo_Machine_Learning_IBGE.ipynb) (seção da Aula 12).

[← Aula 11](aula_11.md) · [Índice](README.md) · [Aula 13 →](aula_13.md)
