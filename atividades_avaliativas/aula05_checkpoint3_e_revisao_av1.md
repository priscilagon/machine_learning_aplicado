# Aula 5 — Checkpoint 3 (notebook de pré-processamento) e revisão para a AV1

**Tipo:** formativa — Checkpoint 3 · **AV1:** avaliação escrita individual (Aulas 1 a 5) · **Valor do checkpoint:** 10 pontos

## Parte A — Enquete rápida (verdadeiro ou falso)
Veja as seis afirmações no slide da enquete e justifique as falsas com uma frase. (O gabarito está na versão do professor.)

## Parte B — Revisão para a AV1 (6 questões-modelo)

**Q1 · Tipos de problema.** Prever o preço de venda de um imóvel em Manaus é um problema de: A) Classificação B) Regressão C) Agrupamento D) Associação

**Q2 · Variáveis.** Qual variável é categórica ordinal? A) Turno (matutino ou noturno) B) CEP do estudante C) Escolaridade (fundamental, médio, superior) D) Altura em centímetros

**Q3 · Outliers.** Com Q1 = 15 e Q3 = 18,75, qual é o limite superior pela regra do IQR (1,5 × IQR)? A) 18,75 B) 9,375 C) 22,5 D) 24,375

**Q4 · Escala.** Qual algoritmo **não** é sensível à escala das variáveis? A) Árvore de decisão B) k-NN C) SVM D) K-Means

**Q5 · Vazamento.** Qual procedimento evita o vazamento de dados? A) Ajustar o escalador com todos os dados e depois dividir B) Ajustar o escalador só no treino e aplicar no teste C) Ajustar o escalador no teste e aplicar no treino D) Não usar escalador

**Q6 · Encoding.** Para codificar turno (matutino, noturno, vespertino) sem criar ordem falsa, usa-se: A) OrdinalEncoder B) Trocar por 1, 2 e 3 C) OneHotEncoder D) A média do turno

*Formato da AV1, tempo e materiais permitidos seguem o combinado com a docente.*

## Parte C — Checkpoint 3: notebook de pré-processamento (por equipe)
Entregue `notebooks/02_preprocessamento.ipynb` com: pipeline de imputação, escala e codificação; divisão treino/validação/teste estratificada com `random_state` fixo; verificação de que o teste não foi usado no ajuste; dados tratados em `data/processed`; diário de transformações. Depois, **revisão entre equipes**: cada equipe lê o notebook de outra e preenche a tabela abaixo.

| Critério | Sinal de acerto | Sinal de problema |
|---|---|---|
| Integridade | Arquivos em `data/processed` e notebook que executa sem erro | Caminho absoluto, célula fora de ordem |
| Consistência | Categorias padronizadas; tipos corretos | “noturno” e “Noturno” juntos |
| Rastreabilidade | Diário com o quê, por quê e quantos | Transformação sem registro |
| Vazamento | `fit` apenas no treino; `Pipeline` | `fit_transform` no conjunto inteiro |
| Reprodutibilidade | `random_state` fixo; `stratify` | Divisão diferente a cada execução |

## Pontuação formativa da prática (10)
Pipeline correto 4 · sem vazamento 3 · diário 2 · salvo e versionado 1.
