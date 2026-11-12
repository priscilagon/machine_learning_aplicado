# Aula 9 — Modelos supervisionados IV: Random Forest
**Fase 4 do projeto — Modelagem (Random Forest) · Produto: Tabela de experimentos (≥ 2 modelos)**

### Ideia
Uma **floresta** é um conjunto (*ensemble*) de muitas árvores. Dois sorteios criam diversidade:
1. **Bagging (bootstrap aggregating):** cada árvore é treinada com uma **amostra com reposição** dos dados (cerca de **63%** dos exemplos distintos).
2. **Seleção aleatória de variáveis:** em cada corte, a árvore considera só um **subconjunto** das features.

A previsão final é a **votação** das árvores. Como os erros são diferentes, a média **reduz a variância** de uma árvore isolada.

- **OOB (out-of-bag):** os ~37% de exemplos que ficaram fora da amostra de cada árvore servem como **validação interna gratuita**.
- **Importância das variáveis:** quanto cada variável reduz a impureza nas árvores (cuidado: favorece variáveis com muitos valores; a *importância por permutação* — Aula 18 — é mais confiável).
- **Hiperparâmetros-chave:** `n_estimators`, `max_depth`, `min_samples_leaf`, `max_features`.
- Não precisa de padronização.

### Resumo da aula 9
- **Random Forest** = bagging + variáveis aleatórias + votação; reduz a variância e é robusta.
- **OOB** dá uma estimativa interna de desempenho; **limitar a profundidade** reduz o overfitting.
- A **tabela de experimentos** documenta modelo, hiperparâmetros e métricas — base da escolha do modelo final.

**Para pensar:** (1) Por que mais árvores raramente causam overfitting? (2) Por que não basta olhar a acurácia de treino?

---
**Onde praticar:** [`Guia_Completo_Machine_Learning_IBGE.ipynb`](../../notebooks/00_guia_completo/Guia_Completo_Machine_Learning_IBGE.ipynb) (seção da Aula 9).

[← Aula 08](aula_08.md) · [Índice](README.md) · [Aula 10 →](aula_10.md)
