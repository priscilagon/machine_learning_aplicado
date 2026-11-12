# Aula 3 — Coleta e seleção de dados, tipos de variáveis e exploração inicial (EDA)
**Fase 2 do projeto — Coleta e seleção de dados · Produto: Dicionário de dados e EDA**

### Objetivos
Conhecer a base antes de modelar: **o que cada coluna significa**, que **tipo e escala** ela tem, como são suas **distribuições** e quais **relações** existem entre elas.

### Tipos de variáveis e escalas de medida
| Tipo | Escala | Exemplo neste projeto |
|---|---|---|
| Qualitativa **nominal** | categorias sem ordem | organização, tags, nome |
| Qualitativa **ordinal** | categorias com ordem | faixa de popularidade (baixa < média < alta) |
| Quantitativa **discreta** | contagens (inteiros) | recursos, reusos, downloads |
| Quantitativa **contínua** | valores reais | (nenhuma nesta base; ex.: altura, temperatura) |
| Escala **de razão** | tem zero absoluto, razões fazem sentido | downloads (100 é o dobro de 50) |

### Análise Exploratória de Dados (EDA)
Etapas: (1) olhar as primeiras linhas; (2) conferir tipos, nulos e valores únicos; (3) **estatística descritiva** (média, mediana, desvio, quartis, assimetria); (4) **distribuições** (histograma, boxplot); (5) **relações** entre variáveis (correlação, comparação entre grupos).

**Assimetria (skewness):** > 0 indica cauda longa à direita (poucos valores muito grandes). **Coeficiente de variação (CV):** desvio ÷ média; mede a dispersão relativa.
**Correlação de Pearson** mede relação **linear**; **Spearman** mede relação **monotônica** (por postos) e é mais robusta a outliers. Correlação **não é** causalidade.

### Resumo da aula 3
- O **dicionário de dados** documenta significado, tipo, escala, nulos e papel de cada coluna.
- `downloads` é muito **assimétrica** (poucos conjuntos concentram a maioria dos downloads).
- Textos viram **features numéricas** (tamanhos, contagens, indicadores).
- Conjuntos **cartográficos** têm perfil de demanda muito diferente dos demais.

**Para pensar:** (1) Por que a mediana descreve melhor o "download típico" que a média? (2) O que significa Spearman diferir de Pearson? (3) Por que `organizacao` não ajuda um modelo?

---
**Onde praticar:** [`Guia_Completo_Machine_Learning_IBGE.ipynb`](../../notebooks/00_guia_completo/Guia_Completo_Machine_Learning_IBGE.ipynb) (seção da Aula 3).

[← Aula 02](aula_02.md) · [Índice](README.md) · [Aula 04 →](aula_04.md)
