# Rubrica — Avaliação prática (10 pontos)

Aplique o percentual do nível a cada critério (ex.: critério de 2,0 pontos em nível *Bom* = 1,5).

| Critério | Pontos | Excelente (100%) | Parcial (50%) | Insuficiente (25% ou 0) |
|---|:--:|---|---|---|
| **1. Exploração** | 1,0 | Dimensões, tipos, ausentes e classes verificados; duas observações úteis para a modelagem (ex.: escalas diferentes, classes razoavelmente equilibradas). | Verificações incompletas ou observações genéricas. | Sem exploração ou sem interpretação. |
| **2. Divisão e pré-processamento sem vazamento** | 2,0 | Divisão estratificada com `random_state`; escala dentro de `Pipeline`, ajustada só no treino. | Divisão correta, mas escala feita fora do `Pipeline` sem vazamento evidente, ou sem estratificar. | Escalonador ajustado antes de dividir (vazamento) ou ausência de divisão. |
| **3. Baseline e dois modelos** | 2,0 | Baseline e dois modelos adequados ao problema, com hiperparâmetros registrados. | Apenas um modelo além do baseline, ou sem baseline. | Modelos inadequados ou sem execução. |
| **4. Avaliação** | 2,5 | Validação cruzada (média e desvio) só no treino; teste usado uma vez, com matriz de confusão e relatório de classificação. | Validação cruzada ou teste, mas não ambos; ou métricas sem leitura. | Avaliação apenas no treino, ou teste usado para escolher o modelo. |
| **5. Justificativa** | 1,5 | Escolha do modelo e da métrica fundamentada em números e no custo do erro. | Justificativa correta, mas sem números. | Sem justificativa ou incoerente com os resultados. |
| **6. Interpretação e limitação** | 1,0 | Variáveis importantes identificadas e limitação concreta (ex.: base pequena, uma única divisão, dados de uma região). | Apenas uma das duas partes. | Ausente. |

## Pontos de atenção

- **Vazamento de dados** (`fit_transform` na base inteira) reduz os critérios 2 e 4 e deve ser comentado com o estudante.
- **Uso do teste para decidir** o modelo invalida o critério 4.
- Aceite qualquer combinação de modelos coerente.
