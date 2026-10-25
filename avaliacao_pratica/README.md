# Avaliação prática individual — Modelos supervisionados (Aula 10)

**Componente:** Machine Learning Aplicado · **Turma:** Técnico em IA · **Tipo:** somativa (P1), **individual** · **Duração sugerida:** 3 horas · **Valor:** 10 pontos

## O que você vai fazer

Você vai resolver, do início ao fim, um problema de **classificação** com uma base que **não foi usada nas aulas**: a base *Wine* do scikit-learn (178 vinhos, 13 medidas químicas, 3 classes de cultivo). O objetivo é prever o cultivo (`target`) a partir das medidas.

Abra o notebook [`avaliacao_pratica.ipynb`](avaliacao_pratica.ipynb) e complete as células marcadas com `TODO`. A base é carregada para você com:

```python
from sklearn.datasets import load_wine
X, y = load_wine(return_X_y=True, as_frame=True)
```

## Tarefas e pontuação

| Nº | Tarefa | Pontos |
|----|--------|:------:|
| 1 | **Explorar os dados:** tamanho, tipos, ausentes, distribuição das classes e duas observações relevantes para a modelagem. | 1,0 |
| 2 | **Dividir e preparar:** separar treino (80%) e teste (20%) de forma estratificada e reprodutível, e organizar o pré-processamento em `Pipeline`, **sem vazamento de dados**. | 2,0 |
| 3 | **Modelar:** treinar um *baseline* (`DummyClassifier`) e **dois modelos** estudados no curso (por exemplo k-NN, árvore, Random Forest, SVM ou regressão logística). | 2,0 |
| 4 | **Avaliar:** validação cruzada (5 folds) **apenas no treino**, com média e desvio; depois, no teste, o modelo escolhido com matriz de confusão e `classification_report`. | 2,5 |
| 5 | **Justificar:** em 5 a 8 linhas, explicar por que escolheu esse modelo e essa métrica, citando números. | 1,5 |
| 6 | **Interpretar:** mostrar as variáveis mais importantes (importância por permutação ou `feature_importances_`) e citar **uma limitação** do seu resultado. | 1,0 |
| | **Total** | **10,0** |

A rubrica detalhada está em [`rubrica.md`](rubrica.md). Leia antes de começar.

## Regras

- Trabalho **individual**. Consulta à apostila e à documentação do scikit-learn é permitida; copiar o código de colegas, não.
- Fixe a semente (`random_state=42`) em todo lugar que sorteia.
- O conjunto de **teste só pode ser usado uma vez**, no final da tarefa 4, para o modelo que você escolheu.
- O notebook deve **executar do início ao fim** (*Kernel → Restart & Run All*) sem erros antes da entrega.
- Entrega: faça *commit* do notebook já executado no seu repositório pessoal e envie o link (ou o arquivo `.ipynb`) conforme a orientação do professor.

## Checklist antes de entregar

- [ ] Executei o notebook inteiro, do zero, sem erros.
- [ ] O escalonador (e qualquer transformação) é ajustado **só no treino**.
- [ ] Usei o teste uma única vez.
- [ ] Comparei os modelos com a mesma validação cruzada e com o baseline.
- [ ] Escrevi a justificativa citando números.
