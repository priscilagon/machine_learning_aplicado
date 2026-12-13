# Notebooks para o Google Colab e o VS Code

Todos funcionam no **Google Colab** (sem instalar nada) e no **VS Code/Jupyter** (`pip install -r ../requirements.txt`).

| Pasta | Caso e dados | Aulas | Abrir |
|---|---|:-:|---|
| [`iris/`](iris/README.md) | **Iris** (real, Fisher 1936): modelo de implementação completo | 1–20 | [![Abrir no Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/priscilagon/machine_learning_aplicado/blob/main/notebooks/iris/ML_Aplicado_Iris_Completo_Aulas_1_a_20.ipynb) |
| [`provedor_ficticio/`](provedor_ficticio/README.md) | Provedor de internet **fictício** (cancelamento, consumo, perfis) | 1–20 | [![Abrir no Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/priscilagon/machine_learning_aplicado/blob/main/notebooks/provedor_ficticio/ML_Aplicado_Projeto_Completo_Aulas_1_a_20.ipynb) |
| [`ibge/`](ibge/README.md) | Catálogo de **dados abertos do IBGE** (422 conjuntos) | 1–20 | [![Abrir no Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/priscilagon/machine_learning_aplicado/blob/main/notebooks/ibge/ML_Aplicado_IBGE_Completo_Aulas_1_a_20.ipynb) |
| [`ciclo_1_a_6/iris/`](ciclo_1_a_6/README.md) | **Ciclo de ML, etapas 1 a 6** (Iris) com exercícios "SUA VEZ" | 1–6 | [![Abrir no Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/priscilagon/machine_learning_aplicado/blob/main/notebooks/ciclo_1_a_6/iris/ciclo_ml_1_a_6_iris_ALUNO.ipynb) |
| [`ciclo_1_a_6/provedor/`](ciclo_1_a_6/provedor/README.md) | Ciclo de ML, etapas 1 a 6 (provedor fictício), também em `.py` | 1–6 | [![Abrir no Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/priscilagon/machine_learning_aplicado/blob/main/notebooks/ciclo_1_a_6/provedor/ciclo_ml_1_a_6.ipynb) |

Outros notebooks do repositório:

| Onde | Para quê |
|---|---|
| [`../atividades_avaliativas/ibge/`](../atividades_avaliativas/ibge/README.md) | Atividades do projeto IBGE (partes 1 e 2) |
| [`../avaliacao_pratica/avaliacao_pratica.ipynb`](../avaliacao_pratica/README.md) | Avaliação prática individual (Aula 10) |
| [`../projeto_integrador/notebooks/`](../projeto_integrador/README.md) | Modelo do projeto em equipe (01 exploração → 05 não supervisionado) |
| [`../src/aulas/`](../src/aulas) | Código de apoio de cada aula, em `.py` com células `# %%` |

## Como executar

1. **Colab:** botão *Abrir no Colab* ou *Arquivo > Fazer upload de notebook*.
2. *Ambiente de execução > Executar tudo* (as aulas dependem das anteriores).
3. **VS Code:** `python -m venv .venv`, `pip install -r ../requirements.txt` e abra o `.ipynb`.

Os notebooks **completos** (Iris, provedor e IBGE) já vêm **executados**; executar de novo reproduz os mesmos números (semente 42). Pequenas diferenças são possíveis com outras versões das bibliotecas.

## Dados

| Arquivo | Natureza |
|---|---|
| [`iris/iris.csv`](iris/iris.csv) | Real (Fisher, 1936; UCI), 150 flores (também embutido nos notebooks Iris) |
| [`provedor_ficticio/assinantes_internet_ficticio.csv`](provedor_ficticio/assinantes_internet_ficticio.csv) | **Sintética** |
| [`ciclo_1_a_6/provedor/clientes_internet_ficticio.csv`](ciclo_1_a_6/provedor/clientes_internet_ficticio.csv) | **Sintética** |
| [`../data/ibge/conjunto-dados.csv`](../data/ibge/conjunto-dados.csv) | Dados abertos do IBGE (separador `;`) |

<!-- PROFESSOR:INICIO -->
## Para a professora

O ciclo 1–6 com Iris tem **gabarito final em Python** em [`../gabarito_oficial/notebooks/`](../gabarito_oficial/notebooks/README.md).
<!-- PROFESSOR:FIM -->
