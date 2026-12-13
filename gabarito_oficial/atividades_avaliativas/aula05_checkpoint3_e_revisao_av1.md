# Gabarito — Aula 5

## Revisão AV1 e enquete

| Item | Resposta | Por quê |
|---|---|---|
| Q1 | **B** · Regressão | O alvo (preço) é um número |
| Q2 | **C** · Escolaridade | Categoria com ordem natural |
| Q3 | **D** · 24,375 | 18,75 + 1,5 × 3,75 = 24,375 |
| Q4 | **A** · Árvore de decisão | Corta uma variável por vez |
| Q5 | **B** · `fit` só no treino | O teste não pode influenciar o ajuste |
| Q6 | **C** · OneHotEncoder | Categorias sem ordem |
| Enquete 1 a 6 | F, F, V, V, F, V | Falsas: 1, 2 e 5 (ver slide 7 do deck da Aula 5) |

Aceitar outras justificativas coerentes nas respostas escritas.

## Revisão entre equipes — o que procurar

| Critério | Sinal de acerto | Sinal de problema |
|---|---|---|
| Integridade | Arquivos em `data/processed` e notebook que executa sem erro | Caminho absoluto, célula fora de ordem |
| Consistência | Categorias padronizadas; tipos corretos | “noturno” e “Noturno” juntos |
| Rastreabilidade | Diário com o quê, por quê e quantos | Transformação sem registro |
| Vazamento | `fit` apenas no treino; `Pipeline` | `fit_transform` no conjunto inteiro |
| Reprodutibilidade | `random_state` fixo; `stratify` | Divisão diferente a cada execução |

## Pontuação formativa da prática (10)
Pipeline correto **4** · sem vazamento **3** · diário **2** · salvo e versionado **1**.
