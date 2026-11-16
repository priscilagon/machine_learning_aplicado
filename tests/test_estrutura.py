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
    assert len(notebooks) >= 9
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


def _notebooks_colab():
    return sorted((RAIZ / "notebooks").rglob("*.ipynb"))


def test_notebooks_do_colab_sem_erros_salvos():
    """Os notebooks de notebooks/ foram executados e não guardam saída de erro."""
    nbs = _notebooks_colab()
    assert len(nbs) == 3
    for caminho in nbs:
        nb = nbformat.read(caminho, as_version=4)
        codigo = [c for c in nb.cells if c.cell_type == "code"]
        assert len(codigo) >= 10, caminho
        erros = [o for c in codigo for o in c.get("outputs", []) if o.get("output_type") == "error"]
        assert not erros, f"{caminho.name}: saída de erro salva"
        if caminho.parent.name != "ciclo_1_a_6":  # o ciclo curto é entregue sem saídas, para rodar no Colab
            assert any(c.get("outputs") for c in codigo), f"{caminho.name}: sem saídas salvas"


def test_notebook_iris_tem_csv_e_20_aulas():
    pasta = RAIZ / "notebooks" / "iris"
    nb = nbformat.read(pasta / "ML_Aplicado_Iris_Completo_Aulas_1_a_20.ipynb", as_version=4)
    texto = "\n".join(c.source for c in nb.cells if c.cell_type == "markdown")
    for n in range(1, 21):
        assert f"Aula {n:02d}" in texto or f"Aula {n} " in texto or f"AULA {n:02d}" in texto, f"Aula {n} ausente"
    df = pd.read_csv(pasta / "iris.csv")
    assert len(df) == 150 and df.shape[1] == 5


def test_questoes_do_notebook_iris():
    pasta = RAIZ / "atividades_avaliativas" / "notebook_iris"
    assert (pasta / "README.md").exists()
    questoes = sorted(pasta.glob("questao*.md"))
    assert [q.name[7:9] for q in questoes] == [f"{i:02d}" for i in range(1, 21)]


def test_botoes_do_colab_apontam_para_arquivos_que_existem():
    import re
    achados = 0
    for md in RAIZ.rglob("*.md"):
        if any(p in {".git", ".venv"} for p in md.parts):
            continue
        for caminho in re.findall(r"colab\.research\.google\.com/github/[^/\s)]+/[^/\s)]+/blob/[^/\s)]+/([^\s)]+\.ipynb)", md.read_text(encoding="utf8")):
            achados += 1
            assert (RAIZ / caminho).exists(), f"{md.name}: {caminho}"
    assert achados >= 4


def test_definir_repositorio(tmp_path):
    import shutil
    from definir_repositorio import definir
    shutil.copytree(RAIZ / "notebooks", tmp_path / "notebooks", ignore=shutil.ignore_patterns("*.ipynb", "*.csv"))
    alterados = definir("escola/curso-ml", tmp_path)
    assert alterados
    for md in tmp_path.rglob("*.md"):
        t = md.read_text(encoding="utf8")
        assert "SEU-USUARIO" not in t
        assert "colab.research.google.com/github/" not in t or "github/escola/curso-ml/blob/" in t
    assert definir("escola/curso-ml", tmp_path) == []  # repetir não muda nada


def test_arvore_do_repositorio_em_dia():
    from gerar_arvore import SAIDA, gerar
    assert SAIDA.read_text(encoding="utf8") == gerar(), "rode: python scripts/gerar_arvore.py"
