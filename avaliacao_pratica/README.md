# Avaliação prática individual — Cancelamento de matrículas numa academia (Aula 10)

**Componente:** Machine Learning Aplicado · **Turma:** Técnico em IA · **Tipo:** somativa (P1), **individual** · **Tempo sugerido:** 50 minutos (a combinar com a turma) · **Valor:** 10 pontos

## Situação

Uma academia fictícia quer identificar alunos com risco de **cancelar a matrícula**, para que a recepção faça contato antes. Você recebeu um registro histórico e deve construir, do início ao fim, um modelo de **classificação**: prever `cancelou` (1 = cancelou a matrícula, 0 = permaneceu).

> Os dados são **fictícios**, criados para esta prova. Não representam nenhuma academia real.

## Dados

Arquivo: [`dados/academia_cancelamento.csv`](dados/academia_cancelamento.csv) — 602 linhas e 8 colunas.

| Coluna | Tipo | Descrição |
|---|---|---|
| `idade` | número | Idade do aluno, em anos |
| `meses_matricula` | número | Tempo de matrícula, em meses |
| `visitas_mes` | número | Visitas à academia por mês |
| `distancia_km` | número | Distância entre a casa do aluno e a academia, em km |
| `plano` | categoria | `Basico`, `Premium` ou `Familia` |
| `horario` | categoria | Horário habitual: `Manha`, `Tarde` ou `Noite` |
| `mensalidade` | número | Valor da mensalidade, em reais |
| `cancelou` | **alvo** | 1 = cancelou a matrícula; 0 = permaneceu |

**Atenção:** a base tem problemas de qualidade. Descobri-los e tratá-los faz parte da prova.

## O que fazer

Abra o notebook [`avaliacao_pratica.ipynb`](avaliacao_pratica.ipynb), complete as células `TODO` e **escreva uma justificativa curta** para cada decisão.

1. **Preparar os dados** — diagnosticar e tratar o que estiver errado (duplicatas, grafias, ausentes, valores impossíveis), registrando cada decisão.
2. **Dividir e preparar sem vazamento** — separar treino e teste **antes** de qualquer ajuste aprendido (média, escala); organizar imputação, escala e codificação em `Pipeline`.
3. **Treinar** — um *baseline* (`DummyClassifier`) e **dois modelos** estudados no curso (por exemplo regressão logística, Random Forest, SVC ou k-NN).
4. **Medir** — precisão, recall e F1 da classe `cancelou` no teste, com matriz de confusão. Não use só a acurácia.
5. **Interpretar** — texto curto (5 a 8 linhas) com números: qual modelo escolheria, por quê, e **uma limitação** do resultado.

## Pontuação

A distribuição por critério está em [`rubrica.md`](rubrica.md): cinco critérios de 2 pontos.

## Regras

- Trabalho **individual**, sem comunicação com colegas.
- Consulta permitida: documentação do pandas e do scikit-learn, apostila, anotações e códigos das aulas anteriores.
- `random_state = 42` na divisão e em todos os modelos.
- Entregue o notebook **executado do início ao fim** (*Kernel → Restart & Run All*) com o texto de interpretação.

## Checklist antes de entregar

- [ ] Executei o notebook inteiro, do zero, sem erros.
- [ ] Tratei os problemas da base e escrevi o porquê de cada decisão.
- [ ] Dividi **antes** de escalar; o ajuste de média e escala usa só o treino (`Pipeline`).
- [ ] Comparei os dois modelos com o baseline, na mesma divisão.
- [ ] Informei precisão, recall e F1, não só a acurácia.
- [ ] Meu texto cita números e uma limitação.

## Segunda chamada

Quem faltar usa a versão alternativa, com a base Wine: [`segunda_chamada/`](segunda_chamada/README.md).
