# Aula 10 — Modelos supervisionados V: SVM (Support Vector Machine)
**Fase 4 do projeto — Consolidação da modelagem**

### Ideia
O SVM procura o **hiperplano de maior margem** entre as classes. A **margem** é a faixa vazia em torno da fronteira; os **vetores de suporte** são os pontos que a definem (só eles importam!).

- **Parâmetro C:** tolerância a erros. **C alto** → margem estreita, poucos erros no treino (risco de overfitting). **C baixo** → margem larga, mais tolerante (mais viés).
- **Kernel:** permite fronteiras **não lineares** sem criar as features explicitamente (*kernel trick*). **linear**, **polinomial**, **RBF** (gaussiano, o mais usado).
- **gamma (RBF):** alcance de cada ponto. gamma alto → fronteira muito irregular (overfitting).
- **Exige padronização.** Não gera probabilidades por padrão (usa `decision_function`).
- Funciona bem com poucas amostras e muitas variáveis; pode ser lento em bases muito grandes.

### Resumo da aula 10
- SVM = **maior margem**; só os **vetores de suporte** importam; **C** controla a tolerância e **kernel/gamma** a flexibilidade da fronteira.
- Exige **padronização**. Proporção alta de vetores de suporte indica classes sobrepostas.

**Para pensar:** (1) O que acontece com a margem se C for muito alto? (2) Quando o kernel linear basta?

---
**Onde praticar:** [`Guia_Completo_Machine_Learning_IBGE.ipynb`](../../notebooks/00_guia_completo/Guia_Completo_Machine_Learning_IBGE.ipynb) (seção da Aula 10).

[← Aula 09](aula_09.md) · [Índice](README.md) · [Aula 11 →](aula_11.md)
