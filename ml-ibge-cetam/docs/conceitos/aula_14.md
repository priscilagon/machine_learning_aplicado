# Aula 14 — Aprendizado não supervisionado I: K-Means
**Projeto Não Supervisionado — NS1 · Produto: Proposta do Projeto Não Supervisionado**

### Supervisionado x não supervisionado
No aprendizado **supervisionado** há um **alvo** (rótulo) a prever. No **não supervisionado** **não há alvo**: o algoritmo procura **estrutura** (grupos, padrões) nos dados. Não existe "acerto" — a avaliação é por **coesão/separação** e pela **interpretação** feita por humanos.

### O algoritmo K-Means
1. Sorteia **k centroides** iniciais.
2. **Atribui** cada ponto ao centroide mais próximo (distância euclidiana).
3. **Recalcula** cada centroide como a **média** dos pontos do seu grupo.
4. Repete 2 e 3 até **estabilizar**.

Minimiza a **inércia** $=\sum_i \lVert x_i-\mu_{c(i)}\rVert^2$. Cuidados: exige **padronização**; supõe grupos **esféricos** de tamanho parecido; depende da **inicialização** (mínimos locais) → use `n_init > 1`; **k precisa ser informado**.

### Resumo da aula 14
- Não supervisionado = **sem alvo**; o K-Means alterna **atribuir** e **recalcular médias** até estabilizar.
- Exige **padronização** e **k informado**; depende da inicialização (**n_init > 1**).
- A **Proposta** declara pergunta, variáveis, o que fica fora e critério de sucesso.

**Para pensar:** (1) Por que `downloads` fica fora do agrupamento? (2) O que acontece com o K-Means se não padronizarmos `len_desc` (centenas) e `tem_cartografia` (0/1)?

---
**Onde praticar:** [`Guia_Completo_Machine_Learning_IBGE.ipynb`](../../notebooks/00_guia_completo/Guia_Completo_Machine_Learning_IBGE.ipynb) (seção da Aula 14).

[← Aula 13](aula_13.md) · [Índice](README.md) · [Aula 15 →](aula_15.md)
