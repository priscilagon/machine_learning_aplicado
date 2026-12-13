"""Confere a estrutura do repositório: links, notebooks, bases, espelho enunciado x gabarito e duplicatas."""
import hashlib
import re
import sys
from pathlib import Path

import nbformat
import pandas as pd

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "scripts"))
from verificar_links import links_quebrados  # noqa: E402

TEM_GABARITO = (RAIZ / "gabarito_oficial").exists()
IGNORAR = {".git", ".venv", "venv", "__pycache__", ".pytest_cache", ".ipynb_checkpoints"}


def _arquivos():
    return [p for p in RAIZ.rglob("*") if p.is_file() and not (set(p.relative_to(RAIZ).parts) & IGNORAR)]


def test_links_markdown():
    assert links_quebrados(RAIZ) == []


def test_notebooks_validos():
    notebooks = list(RAIZ.rglob("*.ipynb"))
    assert len(notebooks) >= 14
    for nb in notebooks:
        nbformat.validate(nbformat.read(nb, as_version=4))


def test_nenhum_arquivo_grande_duplicado():
    """Cada arquivo com mais de 20 kB existe uma única vez (evita cópias soltas pelo repositório)."""
    vistos = {}
    for p in _arquivos():
        if p.stat().st_size > 20_000:
            h = hashlib.md5(p.read_bytes()).hexdigest()
            assert h not in vistos, f"duplicado: {p.relative_to(RAIZ)} == {vistos[h]}"
            vistos[h] = p.relative_to(RAIZ)


def test_pastas_e_documentos_principais():
    for rel in ("README.md", "LICENSE", "CONTRIBUTING.md", "CHANGELOG.md", "CITATION.cff", ".github/CODEOWNERS",
                "docs/README.md", "docs/guias/guia-do-estudante.md", "docs/guias/guia-de-avaliacao.md",
                "docs/guias/convencoes.md", "docs/guias/fluxo-git.md", "docs/guias/estrutura-do-repositorio.md",
                "docs/anotacoes/README.md", "docs/anotacoes/cronograma.md", "docs/anotacoes/glossario.md",
                "docs/anotacoes/plano-das-20-aulas.md", "notebooks/README.md", "projetos_referencia/README.md"):
        assert (RAIZ / rel).exists(), rel


def test_anotacoes_das_20_aulas():
    nomes = sorted(p.name for p in (RAIZ / "docs" / "anotacoes").glob("aula_*.md"))
    assert nomes == [f"aula_{i:02d}.md" for i in range(1, 21)]


def test_base_de_exemplo():
    df = pd.read_csv(RAIZ / "data" / "exemplo" / "dados.csv")
    assert list(df.columns) == ["idade", "renda", "cidade", "comprou"] and len(df) == 200
    assert df[["idade", "renda"]].isna().any().all()


def test_base_ibge():
    df = pd.read_csv(RAIZ / "data" / "ibge" / "conjunto-dados.csv", sep=";")
    assert len(df) == 422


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


def test_atividades_ibge_e_duplas_do_estudante():
    base = RAIZ / "atividades_avaliativas"
    assert (base / "ibge" / "parte1_aulas_01-10" / "atividade_ml_ibge_ALUNO.ipynb").exists()
    assert (base / "ibge" / "parte2_aulas_11-20" / "atividade_ml_ibge_PARTE2_ALUNO.ipynb").exists()
    assert (base / "duplas_iris" / "ML_Aplicado_Atividade_Pratica_Duplas_Iris_Aluno.docx").exists()


def _notebooks_colab():
    return sorted((RAIZ / "notebooks").rglob("*.ipynb"))


def test_notebooks_do_colab_sem_erros_salvos():
    nbs = _notebooks_colab()
    assert len(nbs) == 6, [n.name for n in nbs]
    completos = {"ML_Aplicado_Iris_Completo_Aulas_1_a_20.ipynb", "ML_Aplicado_Projeto_Completo_Aulas_1_a_20.ipynb",
                 "ML_Aplicado_IBGE_Completo_Aulas_1_a_20.ipynb"}
    for caminho in nbs:
        nb = nbformat.read(caminho, as_version=4)
        codigo = [c for c in nb.cells if c.cell_type == "code"]
        assert len(codigo) >= 10, caminho
        erros = [o for c in codigo for o in c.get("outputs", []) if o.get("output_type") == "error"]
        assert not erros, f"{caminho.name}: saída de erro salva"
        if caminho.name in completos:
            assert any(c.get("outputs") for c in codigo), f"{caminho.name}: sem saídas salvas"
        else:
            assert not any(c.get("outputs") for c in codigo), f"{caminho.name}: deveria ir sem saídas"


def test_notebook_iris_tem_csv_e_20_aulas():
    pasta = RAIZ / "notebooks" / "iris"
    nb = nbformat.read(pasta / "ML_Aplicado_Iris_Completo_Aulas_1_a_20.ipynb", as_version=4)
    texto = "\n".join(c.source for c in nb.cells if c.cell_type == "markdown")
    for n in range(1, 21):
        assert f"Aula {n:02d}" in texto or f"Aula {n} " in texto or f"AULA {n:02d}" in texto, f"Aula {n} ausente"
    df = pd.read_csv(pasta / "iris.csv")
    assert len(df) == 150 and df.shape[1] == 5


def test_ciclo_iris_do_estudante_tem_exercicios_e_nao_vaza_resposta():
    nb = nbformat.read(RAIZ / "notebooks" / "ciclo_1_a_6" / "iris" / "ciclo_ml_1_a_6_iris_ALUNO.ipynb", as_version=4)
    texto = "\n".join(c.source for c in nb.cells)
    assert texto.count("### SUA VEZ") == 6
    assert "RESOLUÇÃO" not in texto and "GABARITO FINAL" not in texto and "ESPERADO" not in texto
    assert "def conferir(" in texto


def test_questoes_do_notebook_iris():
    pasta = RAIZ / "atividades_avaliativas" / "notebook_iris"
    assert (pasta / "README.md").exists()
    questoes = sorted(pasta.glob("questao*.md"))
    assert [q.name[7:9] for q in questoes] == [f"{i:02d}" for i in range(1, 21)]


def test_botoes_do_colab_apontam_para_arquivos_que_existem():
    """Vale para os .md e para as células dos notebooks."""
    padrao = re.compile(r"colab\.research\.google\.com/github/[^/\s)\"]+/[^/\s)\"]+/blob/[^/\s)\"]+/([^\s)\"]+\.ipynb)")
    achados = 0
    for arq in _arquivos():
        if arq.suffix not in {".md", ".ipynb"}:
            continue
        for caminho in padrao.findall(arq.read_text(encoding="utf8")):
            achados += 1
            assert (RAIZ / caminho).exists(), f"{arq.name}: {caminho}"
    assert achados >= 10


def test_definir_repositorio(tmp_path):
    import shutil
    from definir_repositorio import definir
    shutil.copytree(RAIZ / "notebooks", tmp_path / "notebooks", ignore=shutil.ignore_patterns("*.csv"))
    alterados = definir("escola/curso-ml", tmp_path)
    assert alterados and any(str(a).endswith(".ipynb") for a in alterados)
    for arq in list(tmp_path.rglob("*.md")) + list(tmp_path.rglob("*.ipynb")):
        t = arq.read_text(encoding="utf8")
        assert "colab.research.google.com/github/" not in t or "github/escola/curso-ml/blob/" in t
    assert definir("escola/curso-ml", tmp_path) == []  # repetir não muda nada


def test_arvore_do_repositorio_em_dia():
    from gerar_arvore import SAIDA, gerar
    assert SAIDA.read_text(encoding="utf8") == gerar(), "rode: python scripts/gerar_arvore.py"
