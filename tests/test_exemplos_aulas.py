"""Executa cada arquivo de aula em src/aulas (sem abrir janelas de gráfico)."""
import os
import subprocess
import sys
from pathlib import Path

import pytest

AULAS = sorted((Path(__file__).resolve().parents[1] / "src" / "aulas").glob("aula*.py"))


@pytest.mark.parametrize("arquivo", AULAS, ids=lambda p: p.stem)
def test_aula_executa(arquivo):
    env = {**os.environ, "MPLBACKEND": "Agg"}
    r = subprocess.run([sys.executable, "-W", "ignore", str(arquivo)], cwd=arquivo.parent,
                       env=env, capture_output=True, text=True, timeout=300)
    assert r.returncode == 0, r.stderr[-1500:]


def test_ha_arquivos_de_aula():
    assert len(AULAS) >= 17
