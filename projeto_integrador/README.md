# Projeto integrador — Machine Learning Aplicado

> **Substitua este texto** pelo nome do projeto da sua equipe e por uma frase que explique o problema (ex.: *Prever a evasão no primeiro bimestre para apoiar a coordenação pedagógica*).

**Equipe:** veja [`EQUIPE.md`](EQUIPE.md) · **Componente:** Machine Learning Aplicado (Técnico em IA, CETAM) · **Status:** 🟡 em andamento

## 1. Problema

*(2 a 4 linhas: pergunta de negócio, tipo de problema, variável-alvo, métrica e critério de sucesso — resumo do [Canvas](docs/01_canvas_projeto_ml.md).)*

## 2. Dados

*(Fonte, licença, número de linhas e colunas, período. Detalhes em [`data/README.md`](data/README.md) e no [dicionário de dados](docs/02_dicionario_de_dados.md).)*

## 3. Resultados

| Modelo | Validação cruzada (média ± desvio) | Teste |
|---|---|---|
| Baseline | — | — |
| Modelo 1 | — | — |
| Modelo 2 | — | — |

*(Preencha ao final. Os experimentos completos ficam em [`docs/04_tabela_de_experimentos.csv`](docs/04_tabela_de_experimentos.csv).)*

## 4. Como reproduzir

```bash
git clone <URL-DESTE-REPOSITORIO>
cd <pasta-do-repositorio>
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
jupyter lab                        # abra a pasta notebooks/ e execute em ordem (01 a 05)
```

Todas as sementes estão em `src/projeto_ml/config.py` (`SEED = 42`). Para testar o código de apoio: `pytest`.

## 5. Estrutura

```
projeto_integrador/
├── README.md                 ← este arquivo (a "capa" do projeto)
├── EQUIPE.md                 ← integrantes, papéis e combinados
├── rubrica_projeto_final.md  ← o que será avaliado (10 entregas)
├── requirements.txt
├── data/
│   ├── raw/                  ← dados originais (NUNCA editar; não versionar dados pessoais)
│   ├── processed/            ← dados tratados gerados pelo código
│   └── README.md             ← fonte, licença e como obter os dados
├── docs/                     ← documentos do projeto (Canvas, dicionário, diário, experimentos...)
├── notebooks/                ← 01 exploração → 05 não supervisionado
├── src/projeto_ml/           ← funções reutilizáveis (config, dados, pré-processamento, avaliação)
├── tests/                    ← testes do código de apoio
└── reports/
    ├── relatorio.md          ← relatório final (modelo)
    ├── figures/              ← gráficos usados no relatório
    └── apresentacao/         ← slides e roteiro da apresentação (10 min)
```

## 6. Limitações e próximos passos

*(Escreva com honestidade: vieses, dados limitados, riscos de uso. Veja o checklist de ética em [`docs/05_lgpd_e_etica.md`](docs/05_lgpd_e_etica.md).)*
