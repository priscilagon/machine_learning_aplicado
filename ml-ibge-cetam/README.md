# Machine Learning com Dados Abertos do IBGE

Repositório da disciplina **Matemática e Estatística Aplicada à IA — módulo de Machine Learning** (Curso Técnico em Inteligência Artificial, CETAM · Manaus/AM).
Professora: **Priscila Gonçalves**.

Os alunos percorrem as 20 aulas construindo um **projeto integrador** sobre o catálogo de dados abertos do IBGE (`conjunto-dados.csv`, 422 conjuntos de dados): preveem a **popularidade** de cada conjunto (supervisionado) e descobrem **perfis** (não supervisionado).

## Comece por aqui
| Quem | O que fazer |
|---|---|
| **Aluno** | 1) Leia [`docs/como-usar.md`](docs/como-usar.md) · 2) abra o [guia completo](notebooks/00_guia_completo/Guia_Completo_Machine_Learning_IBGE.ipynb) no Colab · 3) faça as [atividades](notebooks/) · 4) monte o [projeto integrador](projeto-integrador/README.md) |
| **Professora** | Pasta [`professor/`](professor/README.md): gabaritos, rubricas, plano de aulas e como publicar |

## Estrutura
```
.
├── README.md
├── data/raw/conjunto-dados.csv        # dados abertos do IBGE (separador ";")
├── docs/
│   ├── como-usar.md                   # Colab, Git e fluxo de trabalho
│   ├── plano-das-20-aulas.md          # mapa aula x fase x produto
│   ├── glossario.md
│   └── conceitos/aula_01.md … aula_20.md
├── notebooks/
│   ├── 00_guia_completo/              # guia de referência (20 aulas + algoritmos + Canvas)
│   ├── 01_atividade_parte1_aulas_01-10/
│   └── 02_atividade_parte2_aulas_11-20/
├── projeto-integrador/
│   ├── canvas/  proposta-nao-supervisionado/  relatorio/  apresentacao/
│   ├── rubrica.md  checklist-reprodutibilidade.md  cronograma.md
│   └── modelo-repositorio-do-aluno/   # template que cada aluno copia
├── professor/                         # gabaritos e material restrito
└── .github/                           # modelos de issue/PR e verificação automática
```

## As 20 aulas
| Aula | Tema | Fase |
|---|---|---|
| 01 | [Fundamentos de Machine Learning](docs/conceitos/aula_01.md) | Abertura |
| 02 | [Etapas de um projeto de ML: problema, variáveis e critérios de sucesso](docs/conceitos/aula_02.md) | Fase 1 — Definição do problema |
| 03 | [Coleta e seleção de dados, tipos de variáveis e exploração inicial (EDA)](docs/conceitos/aula_03.md) | Fase 2 — Coleta e exploração |
| 04 | [Preparação de dados I: dados faltantes e outliers](docs/conceitos/aula_04.md) | Fase 3 — Pré-processamento |
| 05 | [Preparação de dados II: escala, encoding e divisão treino/validação/teste](docs/conceitos/aula_05.md) | Fase 3 — Pré-processamento |
| 06 | [Modelos supervisionados I: Regressão Linear](docs/conceitos/aula_06.md) | Fase 4 — Modelagem |
| 07 | [Modelos supervisionados II: Regressão Logística](docs/conceitos/aula_07.md) | Fase 4 — Modelagem |
| 08 | [Modelos supervisionados III: k-NN e Árvores de Decisão](docs/conceitos/aula_08.md) | Fase 4 — Modelagem |
| 09 | [Modelos supervisionados IV: Random Forest](docs/conceitos/aula_09.md) | Fase 4 — Modelagem |
| 10 | [Modelos supervisionados V: SVM (Support Vector Machine)](docs/conceitos/aula_10.md) | Fase 4 — Modelagem |
| 11 | [Avaliação e validação I: métricas de classificação](docs/conceitos/aula_11.md) | Fase 5 — Avaliação |
| 12 | [Avaliação e validação II: métricas de regressão e validação cruzada](docs/conceitos/aula_12.md) | Fase 5 — Avaliação |
| 13 | [Overfitting, underfitting, regularização e Laboratório de Avaliação](docs/conceitos/aula_13.md) | Fase 5 — Avaliação |
| 14 | [Aprendizado não supervisionado I: K-Means](docs/conceitos/aula_14.md) | Projeto não supervisionado |
| 15 | [Escolha de k e interpretação de clusters](docs/conceitos/aula_15.md) | Projeto não supervisionado |
| 16 | [Agrupamento hierárquico e DBSCAN (noção)](docs/conceitos/aula_16.md) | Projeto não supervisionado |
| 17 | [Redução de dimensionalidade: PCA (aplicação) e t-SNE (noção)](docs/conceitos/aula_17.md) | Projeto não supervisionado |
| 18 | [Boas práticas e reprodutibilidade: notebooks, seed, rastreio, Git/GitHub e interpretabilidade](docs/conceitos/aula_18.md) | Fase 6 — Documentação |
| 19 | [Comunicação de resultados para públicos diferentes](docs/conceitos/aula_19.md) | Fase 6 — Comunicação |
| 20 | [Apresentação final, avaliação final e encerramento](docs/conceitos/aula_20.md) | Fase 6 — Entrega final |

## Abrir no Google Colab
Depois de publicar no GitHub, use o link (troque `USUARIO` e `REPOSITORIO`):
```
https://colab.research.google.com/github/USUARIO/REPOSITORIO/blob/main/notebooks/00_guia_completo/Guia_Completo_Machine_Learning_IBGE.ipynb
```
No Colab, execute a célula 0.3 e envie o `conjunto-dados.csv` (ou baixe de `data/raw/`).

## Licença e dados
Material didático: uso educacional (defina a licença que preferir em `LICENSE`, por exemplo CC BY 4.0). Os dados são do catálogo de dados abertos do IBGE.
