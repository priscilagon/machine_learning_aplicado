# Machine Learning Aplicado · CETAM · 60 h

**Repositório da Profa. Priscila Gonçalves** · Curso Técnico em Inteligência Artificial · CETAM, CEPT Unidade Galiléia, Manaus/AM · Turma 2026/1

[![CI](https://github.com/priscilagon/machine_learning_aplicado/actions/workflows/ci.yml/badge.svg)](https://github.com/priscilagon/machine_learning_aplicado/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/python-3.12%2B-1058A0)
![scikit-learn](https://img.shields.io/badge/scikit--learn-1.4%2B-E07B00)
![Licença](https://img.shields.io/badge/licen%C3%A7a-MIT-087030)

Tudo o que o componente **Machine Learning Aplicado** (20 aulas de 3 horas) usa em um só lugar: código-fonte das aulas, **notebooks para o Google Colab**, anotações de aula, guias, **atividades avaliativas**, **avaliações**, avaliação prática e projeto integrador.

<!-- PROFESSOR:INICIO -->
> 🔒 **Este é o repositório COMPLETO da professora (contém o gabarito oficial, os slides e o plano de ensino).** Mantenha-o **privado**. Para a turma, gere a versão do estudante com `python scripts/exportar.py aluno`; o passo a passo está em [`docs/professor/publicar-no-github.md`](docs/professor/publicar-no-github.md).
<!-- PROFESSOR:FIM -->

## Comece por aqui

| Quem | Primeiro passo | Depois |
|---|---|---|
| **Estudante** | Leia o [guia do estudante](docs/guias/guia-do-estudante.md) | Abra o [notebook Iris](notebooks/iris/README.md) no Colab e faça as [atividades](atividades_avaliativas/README.md) |
| **Equipe do projeto** | Crie o repositório da equipe a partir do [modelo](projeto_integrador/README.md) (*Use this template*) | Siga o [fluxo Git](docs/guias/fluxo-git.md) e a [rubrica](projeto_integrador/rubrica_projeto_final.md) |

<!-- PROFESSOR:INICIO -->
**Professora:** comece pelo [guia da professora](docs/professor/guia-do-professor.md); depois, o [gabarito oficial](gabarito_oficial/README.md) e [como publicar](docs/professor/publicar-no-github.md).
<!-- PROFESSOR:FIM -->

## O que tem aqui

```
machine_learning_aplicado/
├── README.md · LICENSE · CONTRIBUTING.md · CHANGELOG.md · CITATION.cff
├── docs/
│   ├── guias/               ← COMO usar e trabalhar: estudante, avaliação, convenções, Git, estrutura
│   └── anotacoes/           ← O QUE se estuda: anotações das 20 aulas, glossário, cronograma, plano
├── src/                     ← CÓDIGO-FONTE: aulas/ (um arquivo por aula) e ibge/ (consulta à API do IBGE)
├── notebooks/               ← NOTEBOOKS DO COLAB: iris/ · provedor_ficticio/ · ibge/ · ciclo_1_a_6/
├── data/                    ← bases de apoio: exemplo/ e ibge/
├── atividades_avaliativas/  ← ATIVIDADES AVALIATIVAS: Aulas 1–12, 20 questões do Iris, IBGE (partes 1 e 2), duplas
├── avaliacoes/              ← AVALIAÇÕES: Banco 1, Banco 2 e caderno das 20 questões (estudante)
├── avaliacao_pratica/       ← AVALIAÇÃO PRÁTICA (Aula 10): enunciado, base, notebook, rubrica, 2ª chamada
├── projeto_integrador/      ← MODELO do projeto em equipe (vira o repositório de cada equipe)
├── projetos_referencia/     ← projetos prontos para estudar: ibge/ e iris_entrega/
├── scripts/  tests/  .github/   ← ferramentas, testes automáticos e CI
```

A árvore completa e comentada está em [`docs/guias/estrutura-do-repositorio.md`](docs/guias/estrutura-do-repositorio.md). A regra que organiza tudo: **cada tipo de material tem uma pasta** (veja as [convenções](docs/guias/convencoes.md)).

## Notebooks (Google Colab)

| Notebook | Caso e dados | Aulas | Abrir |
|---|---|:-:|---|
| [`notebooks/iris/`](notebooks/iris/README.md) | **Iris** (Fisher, 1936): modelo de implementação completo | 1–20 | [![Abrir no Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/priscilagon/machine_learning_aplicado/blob/main/notebooks/iris/ML_Aplicado_Iris_Completo_Aulas_1_a_20.ipynb) |
| [`notebooks/provedor_ficticio/`](notebooks/provedor_ficticio/README.md) | Provedor de internet **fictício** | 1–20 | [![Abrir no Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/priscilagon/machine_learning_aplicado/blob/main/notebooks/provedor_ficticio/ML_Aplicado_Projeto_Completo_Aulas_1_a_20.ipynb) |
| [`notebooks/ibge/`](notebooks/ibge/README.md) | Catálogo de **dados abertos do IBGE** | 1–20 | [![Abrir no Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/priscilagon/machine_learning_aplicado/blob/main/notebooks/ibge/ML_Aplicado_IBGE_Completo_Aulas_1_a_20.ipynb) |
| [`notebooks/ciclo_1_a_6/iris/`](notebooks/ciclo_1_a_6/README.md) | **Ciclo de ML, etapas 1 a 6**, com exercícios "SUA VEZ" (Iris) | 1–6 | [![Abrir no Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/priscilagon/machine_learning_aplicado/blob/main/notebooks/ciclo_1_a_6/iris/ciclo_ml_1_a_6_iris_ALUNO.ipynb) |
| [`notebooks/ciclo_1_a_6/provedor/`](notebooks/ciclo_1_a_6/README.md) | Ciclo de ML, etapas 1 a 6, caso do provedor | 1–6 | [![Abrir no Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/priscilagon/machine_learning_aplicado/blob/main/notebooks/ciclo_1_a_6/provedor/ciclo_ml_1_a_6.ipynb) |

> Os botões funcionam depois que o repositório estiver publicado e acessível ao estudante. Se o botão não abrir, baixe o `.ipynb` e use *Arquivo > Fazer upload de notebook* no Colab.

## Mapa do curso

| Fase | Aulas | Anotações | Código | Entrega no projeto |
|---|:-:|---|---|---|
| Fundamentos e definição do problema | 1–2 | [aula 01](docs/anotacoes/aula_01.md), [02](docs/anotacoes/aula_02.md) | `src/aulas/aula01_…`, `aula02` (notebook) | Canvas |
| Dados e exploração | 3 | [aula 03](docs/anotacoes/aula_03.md) | `aula03_…` | Dicionário e EDA |
| Pré-processamento | 4–5 | [04](docs/anotacoes/aula_04.md), [05](docs/anotacoes/aula_05.md) | `aula04_…`, `aula05_…` | *Pipeline* sem vazamento |
| Modelos supervisionados | 6–10 | [06](docs/anotacoes/aula_06.md) a [10](docs/anotacoes/aula_10.md) | `aula06_…` a `aula10_…` | Baseline + 2 modelos · **avaliação prática (Aula 10)** |
| Avaliação e validação | 11–13 | [11](docs/anotacoes/aula_11.md) a [13](docs/anotacoes/aula_13.md) | `aula11_…` a `aula13_…` | Validação cruzada, ajuste, modelo final |
| Não supervisionado | 14–17 | [14](docs/anotacoes/aula_14.md) a [17](docs/anotacoes/aula_17.md) | `aula14_…` a `aula17_…` | K-Means + PCA |
| Boas práticas e comunicação | 18–20 | [18](docs/anotacoes/aula_18.md) a [20](docs/anotacoes/aula_20.md) | `aula18_…` | Repositório, relatório, apresentação |

Aula a aula, com atividade e entrega: [`docs/anotacoes/cronograma.md`](docs/anotacoes/cronograma.md).

## Atividades avaliativas e avaliações

| Instrumento | Onde |
|---|---|
| Atividades das Aulas 1 a 12 | [`atividades_avaliativas/`](atividades_avaliativas/README.md) |
| **20 questões do notebook Iris** (uma por aula) | [`atividades_avaliativas/notebook_iris/`](atividades_avaliativas/notebook_iris/README.md) · caderno em `.docx`/`.pdf` em [`avaliacoes/`](avaliacoes/README.md) |
| Atividades do projeto IBGE (partes 1 e 2) | [`atividades_avaliativas/ibge/`](atividades_avaliativas/ibge/README.md) |
| Atividade prática em **duplas** (Iris) | [`atividades_avaliativas/duplas_iris/`](atividades_avaliativas/duplas_iris/README.md) |
| Bancos de questões 1 e 2 | [`avaliacoes/`](avaliacoes/README.md) |
| Avaliação prática individual (Aula 10) | [`avaliacao_pratica/`](avaliacao_pratica/README.md) |
| Projeto integrador (equipe) | [`projeto_integrador/`](projeto_integrador/README.md) · [`rubrica_projeto_final.md`](projeto_integrador/rubrica_projeto_final.md) |

Como tudo se encaixa (quando, quanto vale, quem corrige): [`docs/guias/guia-de-avaliacao.md`](docs/guias/guia-de-avaliacao.md).

## Instalação no computador (opcional)

```bash
git clone https://github.com/priscilagon/machine_learning_aplicado.git
cd machine_learning_aplicado
python -m venv .venv
source .venv/bin/activate            # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python src/aulas/aula06_modelos_supervisionados_i.py
```

Os exemplos de `src/aulas/` usam bases que acompanham o scikit-learn (Iris, Diabetes, Breast Cancer) ou `data/exemplo/dados.csv`; **não há download**.

<!-- PROFESSOR:INICIO -->
## Para a professora

O gabarito de qualquer item fica no **mesmo caminho dentro de `gabarito_oficial/`**.

```
├── gabarito_oficial/
│   ├── atividades_avaliativas/   ← gabarito de cada atividade (Aulas 1–12, 20 questões Iris, IBGE, duplas)
│   ├── avaliacoes/               ← chaves das objetivas e rubricas do projeto final (CSV), Bancos 1 e 2
│   ├── avaliacao_pratica/        ← solução executável, valores de referência, 2ª chamada
│   ├── projeto_integrador/       ← guia de correção, exemplo resolvido executável, ficha de notas
│   ├── notebooks/                ← ciclo 1–6 (Iris) com gabarito final em Python
│   ├── codigo/                   ← respostas em código das atividades
│   └── documentos/               ← apostila, cadernos do professor, guias e gabaritos oficiais em .docx/.pdf
├── slides/                       ← 20 decks (40 slides cada, com gabarito)
└── docs/professor/               ← plano de ensino, guia do professor, publicação, migração do repositório antigo
```

1. **Publicar** (completo privado, versão do estudante e modelo de equipe): [`docs/professor/publicar-no-github.md`](docs/professor/publicar-no-github.md).
2. **Corrigir:** [`gabarito_oficial/README.md`](gabarito_oficial/README.md).
3. **Entender a mudança de estrutura** em relação ao repositório antigo: [`docs/professor/migracao-do-repositorio-antigo.md`](docs/professor/migracao-do-repositorio-antigo.md).
<!-- PROFESSOR:FIM -->

## Testes e CI

```bash
pytest -q
```

Executa os arquivos de `src/aulas/`, confere links, notebooks (válidos e sem erro salvo), bases de dados, botões do Colab, ausência de arquivos duplicados e a versão do estudante (sem vazamento do gabarito). O mesmo teste roda no GitHub a cada *push* (`.github/workflows/ci.yml`).

## Como citar

Veja [`CITATION.cff`](CITATION.cff): GONÇALVES, P. **Machine Learning Aplicado: material do componente (60 h).** Manaus: CETAM, 2026.

## Licença e dados

Código sob licença MIT ([`LICENSE`](LICENSE)); o titular dos direitos e a licença do texto didático devem ser confirmados com a coordenação. Dados: Iris (Fisher, 1936; UCI), catálogo de dados abertos do IBGE e bases **fictícias** (identificadas como tais). Nenhum dado pessoal é versionado ([`LGPD e ética`](projeto_integrador/docs/05_lgpd_e_etica.md)).
