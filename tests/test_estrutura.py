"""Confere a estrutura do repositório: links, notebooks e dados de exemplo."""
import sys
from pathlib import Path

import nbformat
import pandas as pd

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "scripts"))
from verificar_links import links_quebrados  # noqa: E402


def test_links_markdown():
    assert links_quebrados(RAIZ) == []


def test_notebooks_validos():
    notebooks = list(RAIZ.rglob("*.ipynb"))
    assert len(notebooks) >= 6
    for nb in notebooks:
        nbformat.validate(nbformat.read(nb, as_version=4))


def test_base_de_exemplo():
    df = pd.read_csv(RAIZ / "data" / "exemplo" / "dados.csv")
    assert list(df.columns) == ["idade", "renda", "cidade", "comprou"] and len(df) == 200
    assert df[["idade", "renda"]].isna().any().all()
