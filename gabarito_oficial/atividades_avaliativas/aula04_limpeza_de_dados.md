# Gabarito — Aula 4

## Parte A — Erros da tabela

| Onde | Problema | Impacto no modelo | Decisão sugerida |
|---|---|---|---|
| id 2 · idade −5 | Valor impossível | Distorce a idade média | Tornar ausente e imputar |
| id 3 · turno | Campo vazio | Linha incompleta | Imputar com a moda |
| id 4 · nota 150 | Fora da escala (0 a 10) | Média vai de 7,7 a 28,1 | Corrigir ou tornar ausente |
| id 4 · “noturno” | Grafia inconsistente | Vira outra categoria | Padronizar para “Noturno” |
| id 5 · nota | Campo vazio | Perde a linha ou o valor | Imputar com a mediana |
| id 6 · idade 220 | Valor impossível | Distorce a idade média | Tornar ausente e imputar |
| linha 8 = id 1 | Registro duplicado | Peso duplo no treino | Remover a repetição |

São **7 problemas** (a tabela tem 8 linhas).

## Parte B — Cálculos

| Item | Resultado |
|---|---|
| Quartis da série 12, 14, 15, 15, 16, 17, 18, 19, 20, 95 | Q1 = 15,0 · Q3 = 18,75 · IQR = 3,75 |
| Limites do IQR | Inferior 9,375 · Superior 24,375; o 95 é candidato a outlier |
| *z-score* do 95 | (95 − 24,1) ÷ 23,74 = 2,99; **não** ultrapassa 3 (o IQR o detecta, o z-score de corte 3 não) |
| Média × mediana | 24,1 × 16,5 |
| `dropna()` na tabela | 8 linhas viram 6 (perda de 25%) |
| Moda do turno e mediana da nota (após limpeza) | Noturno · 7,5 |
| Divisão do Wine com `test_size=0,2` | 142 de treino e 36 de teste |

## Parte C — Rubrica (10 pontos)

Diagnóstico **3** · decisões justificadas **3** · diário de transformações **2** · sem vazamento **2**.

Sinais de problema: `fillna(df.mean())` na base inteira antes da divisão (vazamento), remoção de outliers sem justificativa, ausência de `random_state`, caminhos absolutos que impedem a execução.
