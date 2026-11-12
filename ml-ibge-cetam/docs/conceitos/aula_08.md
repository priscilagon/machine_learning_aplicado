# Aula 8 — Modelos supervisionados III: k-NN e Árvores de Decisão
**Fase 4 do projeto — Modelagem (k-NN e árvores)**

### k-NN (k vizinhos mais próximos)
- **Não aprende parâmetros**: guarda os dados (*aprendizado preguiçoso*). Para classificar um exemplo, acha os **k mais próximos** (distância euclidiana) e decide por **votação**.
- **k pequeno** → fronteira irregular, decora ruído (**alta variância**, overfitting). **k grande** → fronteira suave (**alto viés**).
- **Exige variáveis padronizadas** (a distância é dominada pela variável de maior escala). Sofre com muitas dimensões (*maldição da dimensionalidade*).

### Árvore de decisão
- Divide os dados com perguntas do tipo "`len_desc <= 771,5`?". Em cada nó escolhe o corte que mais **reduz a impureza**.
- **Impureza de Gini:** $G = 1 - \sum_k p_k^2$ (0 = nó puro). **Entropia:** $-\sum p_k\log_2 p_k$. O **ganho** é a impureza do pai menos a média ponderada dos filhos.
- Sem limite de profundidade a árvore **memoriza o treino (overfitting)**. Controlam-se `max_depth`, `min_samples_leaf`.
- Vantagens: **interpretável**, não precisa de escala. Limitação: instável (pequenas mudanças nos dados alteram a árvore).

### Resumo da aula 8
- **k-NN** vota entre os vizinhos; exige **padronização**; k pequeno overfita, k grande suaviza.
- **Árvore** divide por regras que reduzem o **Gini**; é **interpretável**; sem limite de profundidade **overfita**.

**Para pensar:** (1) Por que o k-NN sem escala pode ignorar variáveis binárias? (2) Como reconhecer overfitting olhando a tabela de profundidades?

---
**Onde praticar:** [`Guia_Completo_Machine_Learning_IBGE.ipynb`](../../notebooks/00_guia_completo/Guia_Completo_Machine_Learning_IBGE.ipynb) (seção da Aula 8).

[← Aula 07](aula_07.md) · [Índice](README.md) · [Aula 09 →](aula_09.md)
