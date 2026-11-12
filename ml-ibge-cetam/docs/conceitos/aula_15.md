# Aula 15 — Escolha de k e interpretação de clusters
**Projeto Não Supervisionado — NS2 · Produto: Quadro de perfis dos clusters**

Não há "k correto" dado pelos dados: usam-se **critérios**.
- **Método do cotovelo:** olhe onde a queda da inércia **desacelera**.
- **Coeficiente de silhueta** $s=\dfrac{b-a}{\max(a,b)}$ ($a$ = distância média ao próprio grupo, $b$ = ao grupo vizinho mais próximo). De −1 a 1: **> 0,5** boa estrutura; **< 0,25** estrutura fraca.
- **Interpretação:** perfil de cada cluster (médias em **unidades originais** e das variáveis de fora) + **nome de negócio**.
- **Estabilidade:** trocar a semente e medir o **ARI** (índice de Rand ajustado; 1 = grupos idênticos).

### Resumo da aula 15
- **Cotovelo** + **silhueta** orientam a escolha de k; a decisão final também considera **interpretabilidade**.
- O **quadro de perfis** (médias em unidades originais + variáveis de fora) dá nome de negócio a cada grupo.
- **ARI alto entre sementes** = grupos estáveis.

**Para pensar:** (1) Se a silhueta é maior em k=2 mas k=3 é mais interpretável, qual escolher? (2) O que significa os grupos diferirem em downloads sem terem usado downloads?

---
**Onde praticar:** [`Guia_Completo_Machine_Learning_IBGE.ipynb`](../../notebooks/00_guia_completo/Guia_Completo_Machine_Learning_IBGE.ipynb) (seção da Aula 15).

[← Aula 14](aula_14.md) · [Índice](README.md) · [Aula 16 →](aula_16.md)
