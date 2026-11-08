# Machine Learning Aplicado — CETAM · Técnico em Inteligência Artificial

Repositório do componente curricular **Machine Learning Aplicado** (60 horas, 20 aulas de 3 horas): código-fonte das aulas, avaliações, avaliação prática, projeto integrador e material de estudo.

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
├── docs/
│   ├── cronograma.md              ← 20 aulas: tema, fase, avaliação, código e entrega
│   └── fluxo-git.md               ← como a equipe usa Git/GitHub (branches, commits, PR)
├── avaliacoes/                    ← AVALIAÇÕES: caderno do estudante (.docx)
├── atividades_avaliativas/        ← ATIVIDADES AVALIATIVAS: enunciado e rubrica de cada aula (1 a 12)
├── avaliacao_pratica/             ← AVALIAÇÃO PRÁTICA (Aula 10): enunciado, base de dados, notebook e rubrica
│   ├── dados/                     ← academia_cancelamento.csv (base fictícia da prova)
│   └── segunda_chamada/           ← versão alternativa (base Wine)
├── projeto_integrador/            ← PROJETO INTEGRADOR: modelo completo para cada equipe
│   ├── README.md, EQUIPE.md, rubrica_projeto_final.md
│   ├── docs/                      ← canvas, dicionário, diário, experimentos, LGPD, checklists
│   ├── notebooks/                 ← 01 exploração → 05 não supervisionado
│   ├── src/projeto_ml/            ← config, dados, pré-processamento, avaliação
│   ├── tests/  data/  reports/
├── scripts/                       ← gerar_dados_exemplo, verificar_links
├── tests/                         ← testes automáticos (CI)
└── .github/                       ← CI, modelo de pull request e de issue
```

| Pasta | Para quê |
|---|---|
| `src/aulas/` | Código de apoio de cada aula, pronto para executar |
| `avaliacoes/` | Caderno do estudante (30 objetivas, 30 discursivas, 30 pesquisas, 10 do projeto) |
| `atividades_avaliativas/` | O que será pedido em cada aula e como será avaliado |
| `avaliacao_pratica/` | Prova prática individual da Aula 10 (cancelamentos numa academia fictícia) |
| `projeto_integrador/` | Modelo do projeto em equipe (Aulas 2 a 20) |
| `docs/` | Cronograma e fluxo de trabalho com Git |

## Como começar (estudante)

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

Todos os exemplos usam bases que acompanham o scikit-learn (Iris, Diabetes, Breast Cancer) ou a base sintética `data/exemplo/dados.csv`; **não há download**.

## Mapa do curso

| Fase | Aulas | Código | Entrega no projeto |
|---|---|---|---|
| Fundamentos e definição do problema | 1–2 | `aula01_…` | Canvas |
| Dados e exploração | 3 | `aula03_…` | Dicionário e EDA |
| Pré-processamento | 4–5 | `aula04_…`, `aula05_…` | Pipeline sem vazamento |
| Modelos supervisionados | 6–10 | `aula06_…` a `aula10_…` | Baseline + 2 modelos · **Avaliação prática (Aula 10)** |
| Avaliação e validação | 11–13 | `aula11_…` a `aula13_…` | Validação cruzada, ajuste, modelo final |
| Não supervisionado | 14–17 | `aula14_…` a `aula17_…` | K-Means + PCA |
| Boas práticas e comunicação | 18–20 | `aula18_…` | Repositório, relatório, apresentação |

Detalhes aula a aula em [`docs/cronograma.md`](docs/cronograma.md).

## Projeto integrador em equipe

Cada equipe cria **o seu próprio repositório** a partir do modelo (*Use this template*) e segue o [`projeto_integrador/README.md`](projeto_integrador/README.md). O fluxo de trabalho está em [`docs/fluxo-git.md`](docs/fluxo-git.md) e os critérios em [`projeto_integrador/rubrica_projeto_final.md`](projeto_integrador/rubrica_projeto_final.md).

## Testes

```bash
pytest -q
```

Executa todos os arquivos de `src/aulas/`, confere links, notebooks e as bases de dados; no repositório completo, também executa as soluções das avaliações práticas e o exemplo resolvido do projeto integrador, conferindo os valores de referência. O mesmo teste roda automaticamente no GitHub a cada *push* (`.github/workflows/ci.yml`).

<!-- PROFESSOR:INICIO -->
## Para o professor

Além do que é mostrado acima, este repositório completo tem:

```
├── gabarito/                      ← GABARITO OFICIAL
│   ├── material/                  ← apostila com gabarito e caderno do professor (.docx)
│   ├── objetivas_gabarito.csv, rubrica_projeto_final.csv
│   ├── codigo/                    ← respostas em código das atividades
│   ├── atividades_avaliativas/    ← gabarito de cada atividade (Aulas 1 a 12)
│   ├── avaliacao_pratica/         ← solução executável, valores de referência, rubrica com níveis
│   │   └── segunda_chamada/       ← gabarito da versão alternativa (Wine)
│   └── projeto_integrador/        ← guia de correção, EXEMPLO RESOLVIDO executável e ficha de notas
├── slides/                        ← decks das Aulas 1 a 12 (40 slides, com gabarito)
├── docs/professor/                ← plano de ensino e guia de publicação
└── scripts/exportar.py            ← gera a versão do estudante e o modelo de equipe
```

1. **Publicar** (repositório privado completo, versão do estudante e modelo do projeto): [`docs/professor/publicar-no-github.md`](docs/professor/publicar-no-github.md).
2. **Gabarito e critérios:** [`gabarito/README.md`](gabarito/README.md) (atividades, avaliação prática e projeto integrador com exemplo resolvido). **Slides:** [`slides/README.md`](slides/README.md).
3. **Plano de ensino (procedimentos didáticos por aula):** [`docs/professor/plano-de-ensino/`](docs/professor/plano-de-ensino/Procedimentos_Didaticos_Machine_Learning_Aplicado.docx).
4. Depois de editar qualquer coisa, gere de novo as cópias derivadas com `python scripts/exportar.py aluno` e `python scripts/exportar.py template-projeto`.

**Antes de publicar:** preencha o titular em `LICENSE` e confirme com a coordenação a licença do conteúdo textual.
<!-- PROFESSOR:FIM -->
