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


def test_base_da_avaliacao_pratica():
    """Base fictícia da prova (Aula 10): 602 linhas, 2 duplicadas, 3 mensalidades de 899, 4 grafias em minúsculas."""
    df = pd.read_csv(RAIZ / "avaliacao_pratica" / "dados" / "academia_cancelamento.csv")
    assert df.shape == (602, 8) and int(df.duplicated().sum()) == 2
    assert int((df["mensalidade"] > 500).sum()) == 3
    assert int((df["plano"].str[0].str.islower()).sum()) == 4
    assert df[["idade", "visitas_mes", "distancia_km"]].isna().sum().tolist() == [12, 36, 30]


def test_atividades_avaliativas_e_avaliacao_pratica_existem():
    assert (RAIZ / "atividades_avaliativas" / "README.md").exists()
    assert len(list((RAIZ / "atividades_avaliativas").glob("aula*.md"))) == 12
    for nome in ("README.md", "rubrica.md", "avaliacao_pratica.ipynb"):
        assert (RAIZ / "avaliacao_pratica" / nome).exists()
        assert (RAIZ / "avaliacao_pratica" / "segunda_chamada" / nome).exists()
