# Aula 11 — Avaliação e validação I: métricas de classificação
**Fase 5 do projeto — Avaliação (classificação) · Produto: exercício "Qual métrica?"**

### Escolher a métrica pelo **custo do erro**
- **Acurácia:** boa só com classes equilibradas.
- **Precisão:** importa quando o **falso positivo** custa caro (convidar quem não deveria).
- **Recall (sensibilidade):** importa quando o **falso negativo** custa caro (deixar passar um caso importante).
- **F1:** equilíbrio entre precisão e recall; boa para classes desbalanceadas.
- **ROC-AUC:** probabilidade de um positivo receber escore maior que um negativo; **independe do limiar**. AUC 0,5 = acaso.
- **PR-AUC / average precision:** mais informativa que a ROC quando a classe positiva é rara.
- **Paradoxo da acurácia:** em classe rara, "sempre responder não" tem acurácia alta e recall zero.

### Resumo da aula 11
- Escolha a métrica pelo **custo do erro**: recall (FN caro), precisão (FP caro), F1 (equilíbrio), AUC (ranqueamento).
- Em **classes raras** a acurácia engana (paradoxo da acurácia).
- **ROC/PR** avaliam o modelo em todos os limiares.

**Para pensar:** (1) Em que cenário do IBGE o recall é prioridade? (2) Por que AUC não depende do limiar?

---
**Onde praticar:** [`Guia_Completo_Machine_Learning_IBGE.ipynb`](../../notebooks/00_guia_completo/Guia_Completo_Machine_Learning_IBGE.ipynb) (seção da Aula 11).

[← Aula 10](aula_10.md) · [Índice](README.md) · [Aula 12 →](aula_12.md)
