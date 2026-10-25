"""Conferências do gabarito. São ignoradas na versão do estudante (que não tem a pasta gabarito)."""
import csv
import os
import subprocess
import sys
from collections import Counter
from pathlib import Path

import pytest

GAB = Path(__file__).resolve().parents[1] / "gabarito"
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


def test_solucao_avaliacao_pratica_executa():
    env = {**os.environ, "MPLBACKEND": "Agg"}
    r = subprocess.run([sys.executable, "-W", "ignore", str(GAB / "avaliacao_pratica" / "solucao.py")],
                       env=env, capture_output=True, text=True, timeout=300)
    assert r.returncode == 0, r.stderr[-1500:]
