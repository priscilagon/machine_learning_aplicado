# Gabarito — Aula 12

## Quiz formativo

| Questão | Resposta | Por quê |
|---|:-:|---|
| Q1 | **C** | Colunas de maior escala dominam a variância e os componentes |
| Q2 | **A** | Combinações das colunas originais, ordenadas pela variância explicada |
| Q3 | **D** | ≈ 95% da variância em 10 de 30 dimensões |
| Q4 | **B** | Visualizar vizinhanças; eixos e distâncias entre grupos não têm significado |
| Q5 | **C** | Ajustar só no treino, no `Pipeline` (senão há vazamento) |

## Tabela de experimentos de referência (Breast Cancer, Regressão Logística)

| Pré-processamento | Componentes | Teste | Observação |
|---|:-:|:-:|---|
| StandardScaler | 30 (sem PCA) | 0,965 | Referência |
| StandardScaler + PCA | 2 | 0,947 | 63,2% da variância |
| StandardScaler + PCA | 5 | 0,974 | 84,7% da variância |
| StandardScaler + PCA | 10 | 0,974 | 95,2% da variância |

## Ficha de interpretação (exemplo preenchido)

| Campo | Exemplo (Breast Cancer) |
|---|---|
| Gráfico 2D | Benigno e maligno se separam bem em PC1, com sobreposição no meio |
| Variância explicada | PC1 44,3% e PC2 19,0% (63,2%); 10 componentes: 95,2% |
| Cargas | PC1 dominado por variáveis de forma (*concave points* e *concavity*) |
| Efeito no modelo | Logística: 0,965 sem PCA; 0,974 com 5 componentes (diferença de 1 exemplo) |
| Cuidados | PCA ajustado só no treino; diferença pequena não é conclusiva |

## Rubrica sugerida (10 pontos)
Gráfico e variância explicada com números **3** · cargas interpretadas **2** · comparação com e sem PCA na mesma divisão **3** · cuidados e limitação (PCA só no treino) **2**.
