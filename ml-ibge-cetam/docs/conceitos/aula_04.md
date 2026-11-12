# Aula 4 — Preparação de dados I: dados faltantes e outliers
**Fase 3 do projeto — Pré-processamento (faltantes e outliers) · Produto: Limpeza de dados**

### Dados faltantes (missing)
- **Dado faltante (NaN)** significa *ausência de informação*; **zero é um valor válido** e não é faltante.
- Tipos: **MCAR** (ausência totalmente aleatória), **MAR** (depende de outras variáveis observadas) e **MNAR** (depende do próprio valor ausente).
- Estratégias: **remover** linhas/colunas; **imputar** (média, mediana, moda, constante, k-NN); **criar indicador de ausência** (flag); **tratar a ausência como informação**.
- Regras práticas: média para dados simétricos, **mediana** para assimétricos, **moda** para categóricos; imputar **sempre com estatísticas do treino**.

### Outliers
- **Outlier** é um valor muito distante da maioria. Pode ser **erro** (corrigir/remover) ou **caso legítimo e raro** (manter!).
- Métodos de detecção: **IQR** (valor < Q1 − 1,5·IQR ou > Q3 + 1,5·IQR), **z-score** (|z| > 3, pressupõe distribuição aproximadamente normal) e **z-score modificado (MAD)**, mais robusto.
- Tratamentos: **manter**, **remover** (se erro), **limitar** (*winsorização*: cortar no percentil 99, por exemplo) ou **transformar** (log1p, raiz).
- **Pergunta-chave:** "este valor é um erro ou um caso importante?" Remover os conjuntos mais populares do catálogo apagaria justamente o que queremos prever.

### Resumo da aula 4
- **NaN ≠ 0 ≠ texto vazio.** Diagnostique antes de tratar; imputação usa estatísticas **do treino**.
- A escolha da estratégia depende da assimetria: **mediana** para dados assimétricos; **k-NN** quando outras variáveis ajudam.
- **Outliers legítimos devem ser mantidos**; o `log1p` reduz a assimetria de downloads (≈ 6,6 → ≈ 0,4) sem perder dados.

**Para pensar:** (1) Em que situação remover um outlier é correto? (2) Por que o método z-score é fraco em dados muito assimétricos? (3) O que muda ao imputar com a média de *toda* a base em vez de só do treino?

---
**Onde praticar:** [`Guia_Completo_Machine_Learning_IBGE.ipynb`](../../notebooks/00_guia_completo/Guia_Completo_Machine_Learning_IBGE.ipynb) (seção da Aula 4).

[← Aula 03](aula_03.md) · [Índice](README.md) · [Aula 05 →](aula_05.md)
