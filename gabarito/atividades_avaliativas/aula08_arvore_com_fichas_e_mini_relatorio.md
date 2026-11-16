# Gabarito — Aula 8

## Árvore das fichas

```
Trabalha?
├── não → NÃO evade (5 fichas)
└── sim → Frequência?
          ├── baixa → EVADE (4 fichas)
          └── alta  → Turno?
                      ├── Matutino → NÃO evade (2 fichas)
                      └── Noturno  → EVADE (1 ficha)
```

**1ª pergunta (Gini ponderado na raiz):** *Trabalha* 0,238 · *Frequência* 0,361 · *Turno* 0,438. Começa-se por **Trabalha** (menor Gini).

## Cálculos

| Item | Resposta |
|---|---|
| Distância euclidiana entre (1, 2) e (4, 6) | √(3² + 4²) = **5** |
| Distância Manhattan | 3 + 4 = **7** |
| Gini da raiz no Iris (50/50/50) | 0,667 |
| Gini ponderado após `petal length ≤ 2,45` | (50÷150) × 0 + (100÷150) × 0,5 = 0,333 |
| Gini da raiz das 12 fichas (7 não, 5 sim) | 0,486 |
| Flor nova (5,05; 1,65) no Iris | k = 1 e k = 3: versicolor · k = 5 e k = 15: virginica |

## Referências do Breast Cancer (114 exemplos de teste)

| Item | Resposta |
|---|---|
| k-NN com escala (treino / teste) | k = 1: 1,000 / 0,930 · k = 5: 0,978 / 0,956 · k = 51: 0,954 / 0,947 |
| k = 5 sem escala × com escala (teste) | 0,912 × 0,956 |
| Recall maligno do k-NN (k = 5, com escala) | 0,905 (38 de 42) |
| Profundidade 1 e sem limite (treino / teste) | 0,930 / 0,877 e 1,000 / 0,930 |
| Variável mais importante (profundidade 3) | `worst perimeter`: 0,820 |
| Comparação | Logística 0,965 > k-NN 0,956 > árvore sem limite 0,930 > árvore prof. 3 0,904 > baseline 0,632 |

Com 114 exemplos de teste, diferenças de 1 ou 2 pontos percentuais **não são conclusivas**. No k-NN o treino cai de 1,000 para 0,954 quando k sobe; na árvore o treino sobe até 1,000 e o teste oscila entre 0,877 e 0,930.

## Rubrica (10 pontos)
Segundo modelo **3** · tabela **3** · três linhas de interpretação **3** · cuidados técnicos **1**.
