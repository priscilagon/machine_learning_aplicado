"""Configurações centrais do projeto: semente e caminhos."""
from pathlib import Path

SEED = 42  # use esta semente em TUDO que sorteia (train_test_split, modelos, KMeans...)

RAIZ = Path(__file__).resolve().parents[2]
DADOS_BRUTOS = RAIZ / "data" / "raw"
DADOS_TRATADOS = RAIZ / "data" / "processed"
FIGURAS = RAIZ / "reports" / "figures"
EXPERIMENTOS = RAIZ / "docs" / "04_tabela_de_experimentos.csv"
