# Machine Learning Aplicado — CETAM · Técnico em Inteligência Artificial

Repositório do componente curricular **Machine Learning Aplicado** (60 horas, 20 aulas de 3 horas): código-fonte das aulas, **notebooks para o Google Colab**, atividades avaliativas, avaliações, avaliação prática, projeto integrador e material de estudo.

<!-- PROFESSOR:INICIO -->
> 🔒 **Este é o repositório COMPLETO do professor (contém o gabarito).** Mantenha-o **privado**. Para a turma, gere a versão do estudante com `python scripts/exportar.py aluno` — passo a passo em [`docs/professor/publicar-no-github.md`](docs/professor/publicar-no-github.md).
<!-- PROFESSOR:FIM -->

## Estrutura

```
ml-aplicado-cetam/
├── README.md                      ← esta página
├── LICENSE                        ← licença do código (preencher o titular)
├── requirements.txt               ← bibliotecas do curso
├── pytest.ini
├── data/
│   └── exemplo/dados.csv          ← base sintética das aulas 3, 4 e 5 (gerada por scripts/gerar_dados_exemplo.py)
├── src/
│   └── aulas/                     ← CÓDIGO-FONTE: um arquivo por aula (aula01_… a aula18_…)
├── notebooks/                     ← NOTEBOOKS PARA O GOOGLE COLAB (Aulas 1 a 20)
│   ├── iris/                      ← projeto completo com a base Iris (modelo de implementação) + iris.csv
│   ├── provedor_ficticio/         ← projeto completo com o caso fictício do provedor de internet + CSV
│   └── ciclo_1_a_6/               ← demonstração curta do ciclo de ML (.ipynb e .py)
├── docs/
│   ├── cronograma.md              ← 20 aulas: tema, fase, avaliação, código, entrega e questão do notebook
│   ├── fluxo-git.md               ← como a equipe usa Git/GitHub (branches, commits, PR)
│   └── estrutura-do-repositorio.md ← árvore completa e comentada (gerada por scripts/gerar_arvore.py)
├── avaliacoes/                    ← AVALIAÇÕES: Banco 1, Banco 2 e as 20 questões do notebook Iris (cadernos do estudante, .docx)
├── atividades_avaliativas/        ← ATIVIDADES AVALIATIVAS: enunciado e rubrica de cada aula (1 a 12)
│   └── notebook_iris/             ← 20 questões, uma por aula (1 a 20), baseadas no notebook Iris
├── avaliacao_pratica/             ← AVALIAÇÃO PRÁTICA (Aula 10): enunciado, base de dados, notebook e rubrica
│   ├── dados/                     ← academia_cancelamento.csv (base fictícia da prova)
│   └── segunda_chamada/           ← versão alternativa (base Wine)
├── projeto_integrador/            ← PROJETO INTEGRADOR: modelo completo para cada equipe
│   ├── README.md, EQUIPE.md, rubrica_projeto_final.md
│   ├── docs/                      ← canvas, dicionário, diário, experimentos, LGPD, checklists
│   ├── notebooks/                 ← 01 exploração → 05 não supervisionado
│   ├── src/projeto_ml/            ← config, dados, pré-processamento, avaliação
│   ├── tests/  data/  reports/
├── scripts/                       ← gerar_dados_exemplo, verificar_links, gerar_arvore, definir_repositorio
├── tests/                         ← testes automáticos (CI)
└── .github/                       ← CI, modelo de pull request e de issue
```

| Pasta | Para quê |
|---|---|
| `src/aulas/` | Código de apoio de cada aula, pronto para executar |
| `notebooks/` | Os **notebooks do Colab**: Iris (modelo de implementação), provedor fictício e ciclo 1 a 6 |
| `avaliacoes/` | Cadernos do estudante: **Banco 1** e **Banco 2** (30 objetivas, 30 discursivas, 30 pesquisas, 10 do projeto) e **20 questões** do notebook Iris |
| `atividades_avaliativas/` | O que será pedido em cada aula e como será avaliado (inclui as 20 questões do notebook Iris) |
| `avaliacao_pratica/` | Prova prática individual da Aula 10 (cancelamentos numa academia fictícia) |
| `projeto_integrador/` | Modelo do projeto em equipe (Aulas 2 a 20) |
| `docs/` | Cronograma, fluxo de trabalho com Git e árvore do repositório |

## Como começar (estudante)

### Opção 1: Google Colab (sem instalar nada)

Abra o notebook do projeto completo e execute todas as células em ordem (*Ambiente de execução > Executar tudo*):

[![Abrir o notebook Iris no Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/SEU-USUARIO-OU-ORG/ml-aplicado-cetam/blob/main/notebooks/iris/ML_Aplicado_Iris_Completo_Aulas_1_a_20.ipynb)

> Se o botão não abrir, baixe o `.ipynb` da pasta [`notebooks/`](notebooks/README.md) e use *Arquivo > Fazer upload de notebook* no Colab.
<!-- PROFESSOR:INICIO -->
> **Professor:** os botões usam o marcador `SEU-USUARIO-OU-ORG`. Depois de publicar, rode `python scripts/definir_repositorio.py DONO/REPOSITORIO` (e, na cópia do estudante, `python scripts/definir_repositorio.py DONO/REPOSITORIO-aluno ../ml-aplicado-cetam-aluno`). Veja [`docs/professor/publicar-no-github.md`](docs/professor/publicar-no-github.md).
<!-- PROFESSOR:FIM -->

Todos os notebooks estão em [`notebooks/`](notebooks/README.md).

### Opção 2: computador (VS Code ou Jupyter)

```bash
git clone <URL-DO-REPOSITORIO>
cd ml-aplicado-cetam
python -m venv .venv
source .venv/bin/activate            # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

Abra `src/aulas/aula01_…py` no **VS Code** (as células `# %%` rodam como notebook) ou no **Jupyter** (com a extensão *jupytext*), ou execute pelo terminal:

```bash
python src/aulas/aula06_modelos_supervisionados_i.py
```

Os exemplos de `src/aulas/` usam bases que acompanham o scikit-learn (Iris, Diabetes, Breast Cancer) ou a base sintética `data/exemplo/dados.csv`; **não há download**.

## Mapa do curso

| Fase | Aulas | Código | Entrega no projeto |
|---|---|---|---|
| Fundamentos e definição do problema | 1–2 | `aula01_…` · notebook Iris, Aulas 1 e 2 | Canvas |
| Dados e exploração | 3 | `aula03_…` · notebook Iris, Aula 3 | Dicionário e EDA |
| Pré-processamento | 4–5 | `aula04_…`, `aula05_…` | Pipeline sem vazamento |
| Modelos supervisionados | 6–10 | `aula06_…` a `aula10_…` | Baseline + 2 modelos · **Avaliação prática (Aula 10)** |
| Avaliação e validação | 11–13 | `aula11_…` a `aula13_…` | Validação cruzada, ajuste, modelo final |
| Não supervisionado | 14–17 | `aula14_…` a `aula17_…` | K-Means + PCA |
| Boas práticas e comunicação | 18–20 | `aula18_…` · notebook Iris, Aulas 18 a 20 | Repositório, relatório, apresentação |

Detalhes aula a aula em [`docs/cronograma.md`](docs/cronograma.md). A árvore completa e comentada está em [`docs/estrutura-do-repositorio.md`](docs/estrutura-do-repositorio.md).

## Avaliações

| Instrumento | Onde |
|---|---|
| Atividades avaliativas das Aulas 1 a 12 | [`atividades_avaliativas/`](atividades_avaliativas/README.md) |
| **20 questões do notebook Iris** (uma por aula) | [`atividades_avaliativas/notebook_iris/`](atividades_avaliativas/notebook_iris/README.md) · caderno em `.docx` em [`avaliacoes/`](avaliacoes/README.md) |
| Bancos de questões 1 e 2 | [`avaliacoes/`](avaliacoes/README.md) |
| Avaliação prática individual (Aula 10) | [`avaliacao_pratica/`](avaliacao_pratica/README.md) |
| Projeto integrador (equipe) | [`projeto_integrador/`](projeto_integrador/README.md) · critérios em [`rubrica_projeto_final.md`](projeto_integrador/rubrica_projeto_final.md) |

## Projeto integrador em equipe

Cada equipe cria **o seu próprio repositório** a partir do modelo (*Use this template*) e segue o [`projeto_integrador/README.md`](projeto_integrador/README.md). O fluxo de trabalho está em [`docs/fluxo-git.md`](docs/fluxo-git.md) e os critérios em [`projeto_integrador/rubrica_projeto_final.md`](projeto_integrador/rubrica_projeto_final.md). O **Canvas de proposta de projeto** (13 blocos) está na Célula 2.4 do [notebook Iris](notebooks/iris/README.md).

## Testes

```bash
pytest -q
```

Executa todos os arquivos de `src/aulas/`, confere links, notebooks (válidos e sem erros de execução), as bases de dados e as 20 questões do notebook Iris; no repositório completo, também executa as soluções das avaliações práticas e o exemplo resolvido do projeto integrador, conferindo os valores de referência. O mesmo teste roda automaticamente no GitHub a cada *push* (`.github/workflows/ci.yml`).

<!-- PROFESSOR:INICIO -->
## Para o professor

Além do que é mostrado acima, este repositório completo tem:

```
├── gabarito/                      ← GABARITO OFICIAL
│   ├── material/                  ← apostila com gabarito; cadernos do professor (Banco 1 e Banco 2);
│   │                                guia do professor do notebook Iris (procedimentos + 20 questões)
│   ├── objetivas_gabarito.csv, objetivas_gabarito_banco2.csv
│   ├── rubrica_projeto_final.csv, rubrica_projeto_final_banco2.csv, notebook_iris_pontuacao.csv
│   ├── codigo/                    ← respostas em código das atividades
│   ├── atividades_avaliativas/    ← gabarito de cada atividade (Aulas 1 a 12)
│   │   └── notebook_iris/         ← gabarito das 20 questões do notebook Iris
│   ├── avaliacao_pratica/         ← solução executável, valores de referência, rubrica com níveis
│   │   └── segunda_chamada/       ← gabarito da versão alternativa (Wine)
│   └── projeto_integrador/        ← guia de correção, EXEMPLO RESOLVIDO executável e ficha de notas
├── slides/                        ← decks das Aulas 1 a 20 (40 slides, com gabarito)
├── docs/professor/                ← plano de ensino e guia de publicação
└── scripts/exportar.py            ← gera a versão do estudante e o modelo de equipe
```

1. **Publicar** (repositório privado completo, versão do estudante e modelo do projeto): [`docs/professor/publicar-no-github.md`](docs/professor/publicar-no-github.md).
2. **Gabarito e critérios:** [`gabarito/README.md`](gabarito/README.md) (atividades, avaliação prática e projeto integrador com exemplo resolvido). **Slides:** [`slides/README.md`](slides/README.md).
3. **Estudar a estrutura do projeto completo:** o [Guia do professor do notebook Iris](gabarito/material/ML_Aplicado_Iris_Guia_do_Professor_Procedimentos_e_Gabarito.docx) descreve os procedimentos de cada aula no notebook, com resultados-chave, cuidados e sugestão de condução.
4. **Plano de ensino (procedimentos didáticos por aula):** [`docs/professor/plano-de-ensino/`](docs/professor/plano-de-ensino/Procedimentos_Didaticos_Machine_Learning_Aplicado.docx).
5. Depois de editar qualquer coisa, gere de novo as cópias derivadas com `python scripts/exportar.py aluno` e `python scripts/exportar.py template-projeto`, e atualize a árvore com `python scripts/gerar_arvore.py`.

**Antes de publicar:** preencha o titular em `LICENSE` e confirme com a coordenação a licença do conteúdo textual.
<!-- PROFESSOR:FIM -->
