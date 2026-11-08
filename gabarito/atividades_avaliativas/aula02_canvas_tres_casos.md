# Gabarito — Aula 2: Canvas dos três casos

| Campo | Caso A · Evasão escolar | Caso B · Vendas da loja | Caso C · Clínica |
|---|---|---|---|
| **Tipo** | Classificação binária (supervisionado) | Regressão (supervisionado) | Agrupamento (não supervisionado) |
| **Alvo** | Evadiu até o fim do semestre (sim ou não) | Unidades vendidas por produto na próxima semana | Não há |
| **Features** | Frequência, notas parciais, entregas e turno; **não usar a situação final** | Vendas anteriores, preço, promoção, feriado e mês | Idade, frequência de consultas, procedimentos e intervalo entre visitas (**padronizadas**) |
| **Critério de sucesso** | Recall ≥ 80% na classe *evadiu*, no teste, com precisão ≥ 50% | Erro percentual médio ≤ 10% no conjunto de teste (últimas semanas) | k escolhido por cotovelo e silhueta; cada grupo com perfil em uma frase e uma ação |
| **Baseline** | Prever sempre “permanece”: acerta muito e detecta zero evasões | Repetir as vendas da semana anterior | Segmentar apenas por faixa etária |
| **Riscos** | Estigmatizar estudantes, viés por turno ou bairro, dados de menores (LGPD) | Ruptura ou excesso de estoque; mudanças de padrão e sazonalidade | Dados de saúde são sensíveis (LGPD, art. 11); rótulos estereotipados; uso para excluir |

**Atenção ao vazamento (caso A):** a situação final do estudante e qualquer dado coletado **depois** do momento da previsão não podem ser features.
**No caso B**, a divisão treino/teste deve respeitar o tempo (treinar no passado, testar nas últimas semanas).

## Revisão relâmpago

1 · **V** · 2 · **F** (prever o dólar é regressão) · 3 · **F** (agrupamento é não supervisionado) · 4 · **V** · 5 · **V**

## Pontuação (rubrica do Checkpoint 1)

Clareza 2 · tipo e alvo 2 · critério mensurável + baseline 2 · ética/LGPD 2 · organização da equipe 2. Aceite formulações diferentes, desde que o critério tenha **métrica, valor e conjunto de avaliação**.
