# Notebooks para o Google Colab e o VS Code

Esta pasta reúne os notebooks `.ipynb` do componente. Todos funcionam no **Google Colab** (sem instalar nada) e no **VS Code/Jupyter** (com `pip install -r ../requirements.txt`).

| Pasta | Caso e dados | Aulas | Abrir |
|---|---|:-:|---|
| [`iris/`](iris/README.md) | **Base Iris** (real, Fisher 1936), modelo de implementação completo | 1 a 20 | [![Abrir no Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/SEU-USUARIO-OU-ORG/ml-aplicado-cetam/blob/main/notebooks/iris/ML_Aplicado_Iris_Completo_Aulas_1_a_20.ipynb) |
| [`provedor_ficticio/`](provedor_ficticio/README.md) | Provedor de internet **fictício** (cancelamento, consumo e perfis) | 1 a 20 | [![Abrir no Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/SEU-USUARIO-OU-ORG/ml-aplicado-cetam/blob/main/notebooks/provedor_ficticio/ML_Aplicado_Projeto_Completo_Aulas_1_a_20.ipynb) |
| [`ciclo_1_a_6/`](ciclo_1_a_6/README.md) | Demonstração curta do **ciclo de ML** (etapas 1 a 6), também em `.py` | 1 a 6 | [![Abrir no Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/SEU-USUARIO-OU-ORG/ml-aplicado-cetam/blob/main/notebooks/ciclo_1_a_6/ciclo_ml_1_a_6.ipynb) |

Outros notebooks do repositório:

| Onde | Para quê |
|---|---|
| [`../avaliacao_pratica/avaliacao_pratica.ipynb`](../avaliacao_pratica/README.md) | Avaliação prática individual (Aula 10) |
| [`../projeto_integrador/notebooks/`](../projeto_integrador/README.md) | Modelo do projeto em equipe (01 exploração → 05 não supervisionado) |
| [`../src/aulas/`](../src/aulas) | Código de apoio de cada aula, em arquivos `.py` com células `# %%` |

## Como executar

1. **Colab:** use o botão *Abrir no Colab* (veja a seção sobre os links em [`../README.md`](../README.md)) ou *Arquivo > Fazer upload de notebook*.
2. *Ambiente de execução > Executar tudo*. As aulas dependem das anteriores: execute em ordem.
3. **VS Code:** crie o ambiente (`python -m venv .venv`), instale `pip install -r ../requirements.txt` e abra o `.ipynb`.

Os notebooks já vêm **executados** (as saídas aparecem na visualização do GitHub); executar de novo reproduz os mesmos números (semente 42). Pequenas diferenças são possíveis com outras versões das bibliotecas.

## Dados

| Arquivo | Natureza |
|---|---|
| [`iris/iris.csv`](iris/iris.csv) | Real (Fisher, 1936; UCI), 150 flores |
| [`provedor_ficticio/assinantes_internet_ficticio.csv`](provedor_ficticio/assinantes_internet_ficticio.csv) | **Sintética** (fictícia) |
| [`ciclo_1_a_6/clientes_internet_ficticio.csv`](ciclo_1_a_6/clientes_internet_ficticio.csv) | **Sintética** (fictícia) |
