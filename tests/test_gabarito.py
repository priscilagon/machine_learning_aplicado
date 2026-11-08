"""Conferências do gabarito. São ignoradas na versão do estudante (que não tem a pasta gabarito)."""
import csv
import json
import os
import subprocess
import sys
from collections import Counter
from pathlib import Path

import pytest

RAIZ = Path(__file__).resolve().parents[1]
GAB = RAIZ / "gabarito"
pytestmark = pytest.mark.skipif(not GAB.exists(), reason="versão do estudante: sem gabarito")


def test_objetivas_balanceadas():
    linhas = list(csv.DictReader(open(GAB / "objetivas_gabarito.csv", encoding="utf8")))
    assert len(linhas) == 30
    assert Counter(l["resposta"] for l in linhas) == {k: 6 for k in "ABCDE"}


def test_rubrica_projeto_soma_10_por_questao():
    soma = Counter()
    for l in csv.DictReader(open(GAB / "rubrica_projeto_final.csv", encoding="utf8")):
        soma[l["questao"]] += float(l["pontos"])
    assert len(soma) == 10 and all(v == 10 for v in soma.values())


def _rodar(script, *args, timeout=600):
    env = {**os.environ, "MPLBACKEND": "Agg"}
    return subprocess.run([sys.executable, "-W", "ignore", str(script), *args],
                          env=env, capture_output=True, text=True, timeout=timeout)


def test_solucao_avaliacao_pratica_executa_e_bate_com_os_slides():
    """A solução usa asserts que conferem os valores do slide 37 da Aula 10 (120 de teste, 37 cancelamentos)."""
    r = _rodar(GAB / "avaliacao_pratica" / "solucao.py")
    assert r.returncode == 0, r.stderr[-1500:]
    assert "Conferência com o slide 37 da Aula 10: ok" in r.stdout


def test_solucao_segunda_chamada_executa():
    r = _rodar(GAB / "avaliacao_pratica" / "segunda_chamada" / "solucao.py")
    assert r.returncode == 0, r.stderr[-1500:]


def test_cada_atividade_tem_gabarito():
    atividades = {p.name for p in (RAIZ / "atividades_avaliativas").glob("aula*.md")}
    gabaritos = {p.name for p in (GAB / "atividades_avaliativas").glob("aula*.md")}
    assert len(atividades) == 12 and atividades == gabaritos


def test_guia_de_correcao_cobre_as_10_entregas():
    texto = (GAB / "projeto_integrador" / "guia_de_correcao.md").read_text(encoding="utf8")
    assert [f"## Entrega {i} " for i in range(1, 11)] == [f"## Entrega {i} " for i in range(1, 11) if f"## Entrega {i} " in texto]


def test_ficha_de_avaliacao_tem_10_entregas():
    with open(GAB / "projeto_integrador" / "ficha_de_avaliacao.csv", encoding="utf8") as f:
        cabecalho = next(csv.reader(f))
    assert len([c for c in cabecalho if c.startswith("e") and c[1:3].rstrip("_").isdigit()]) == 10


def test_exemplo_resolvido_do_projeto_executa(tmp_path):
    """Executa o projeto de referência de ponta a ponta e confere os números citados no relatório."""
    r = _rodar(GAB / "projeto_integrador" / "exemplo_resolvido" / "projeto_exemplo.py", str(tmp_path))
    assert r.returncode == 0, r.stderr[-1500:]
    res = json.loads((tmp_path / "resultados.json").read_text(encoding="utf8"))
    assert (res["linhas"], res["treino"], res["teste"], res["malignos_no_teste"]) == (569, 455, 114, 42)
    final = res["teste_modelo_final"]
    assert (final["VN"], final["FP"], final["FN"], final["VP"]) == (71, 1, 3, 39)
    assert abs(final["recall"] - 0.929) < 0.01 and abs(res["teste_baseline_acuracia"] - 0.632) < 0.01
    assert len(list((tmp_path / "figuras").glob("*.png"))) == 9
    assert len((tmp_path / "04_tabela_de_experimentos.csv").read_text(encoding="utf8").splitlines()) == 7


def test_versao_do_estudante_nao_vaza_gabarito(tmp_path):
    destino = tmp_path / "aluno"
    r = subprocess.run([sys.executable, str(RAIZ / "scripts" / "exportar.py"), "aluno", str(destino)],
                       capture_output=True, text=True, timeout=300)
    assert r.returncode == 0 and "quebrado" not in r.stdout, r.stdout + r.stderr
    assert not (destino / "gabarito").exists() and not (destino / "slides").exists()
    assert not (destino / "docs" / "professor").exists()
    assert (destino / "atividades_avaliativas").exists() and (destino / "avaliacao_pratica" / "dados").exists()
    for md in destino.rglob("*.md"):
        assert "PROFESSOR:INICIO" not in md.read_text(encoding="utf8"), md
