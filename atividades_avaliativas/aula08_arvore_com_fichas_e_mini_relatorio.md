# Aula 8 — Árvore com fichas e mini-relatório comparativo de dois modelos

**Tipo:** formativa · **Formato:** grupos (quadro, 20 min) e equipe (entrega) · **Valor:** 10 pontos

## Parte A — Atividade no quadro: árvore com fichas
Cada grupo recebe as 12 fichas (dados **fictícios**). **Receber → perguntar → repetir:** escolha a pergunta que melhor separa as classes, divida as fichas e repita em cada grupo misto até as folhas ficarem puras. Desenhe a árvore no quadro e explique as escolhas (calcule o Gini ponderado de cada pergunta candidata na raiz).

| Ficha | Frequência | Trabalha | Turno | Evadiu |
|:-:|---|---|---|---|
| 1 | alta | não | Matutino | não |
| 2 | alta | sim | Matutino | não |
| 3 | alta | não | Matutino | não |
| 4 | alta | não | Noturno | não |
| 5 | alta | sim | Noturno | sim |
| 6 | baixa | sim | Noturno | sim |
| 7 | baixa | sim | Matutino | sim |
| 8 | baixa | não | Noturno | não |
| 9 | baixa | sim | Noturno | sim |
| 10 | baixa | sim | Matutino | sim |
| 11 | baixa | não | Matutino | não |
| 12 | alta | sim | Matutino | não |

## Parte B — Mini-relatório comparativo (entrega da equipe, notebook 03)
Treine um **segundo modelo** (k-NN ou árvore) com a **mesma divisão e semente** do primeiro, registre os dois na tabela de experimentos ([`04_tabela_de_experimentos.csv`](../projeto_integrador/docs/04_tabela_de_experimentos.csv)) e escreva **três linhas** de interpretação: qual o melhor modelo, por quê e o que investigar, com números.

| Critério | O que se espera | Pontos |
|---|---|:--:|
| Segundo modelo | k-NN ou árvore treinado com a mesma divisão e semente | 3 |
| Tabela de experimentos | Dois modelos, parâmetros, semente e métrica | 3 |
| Três linhas de interpretação | Melhor modelo, por quê e o que investigar, com números | 3 |
| Cuidados técnicos | Escala no k-NN; sem usar o teste para escolher k ou profundidade | 1 |

## Parte C — Cálculos (individual)
1. Distâncias euclidiana e de Manhattan entre (1, 2) e (4, 6).
2. Gini da raiz do Iris (50/50/50) e o Gini ponderado após `petal length ≤ 2,45`.
3. Gini da raiz das 12 fichas (7 “não”, 5 “sim”).
