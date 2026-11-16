"""Testes de fumaça do código de apoio. Rode com: pytest"""
import csv

import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline

from projeto_ml.avaliacao import CAMPOS, registrar_experimento, resumo_validacao_cruzada
from projeto_ml.config import SEED
from projeto_ml.preprocessamento import montar_preprocessador


def _base(n=120):
    rng = np.random.default_rng(SEED)
    df = pd.DataFrame({
        "idade": rng.normal(35, 8, n),
        "renda": rng.normal(3000, 600, n),
        "cidade": rng.choice(["A", "B", "C"], n),
    })
    df.loc[::10, "idade"] = np.nan
    df.loc[5::17, "cidade"] = np.nan
    y = (df["renda"].fillna(3000) + rng.normal(0, 400, n) > 3000).astype(int)
    return df, y


def test_pipeline_lida_com_ausentes_e_categorias():
    X, y = _base()
    modelo = Pipeline([("prep", montar_preprocessador(["idade", "renda"], ["cidade"])),
                       ("clf", LogisticRegression(max_iter=1000))])
    r = resumo_validacao_cruzada(modelo, X, y)
    assert 0.5 < r["media"] <= 1.0 and r["desvio"] >= 0


def test_registro_de_experimentos(tmp_path):
    destino = tmp_path / "exp.csv"
    assert registrar_experimento("Baseline", "most_frequent", "acuracia", 0.5, 0.01, caminho=destino) == 1
    assert registrar_experimento("k-NN", "k=5", "acuracia", 0.8, 0.03, caminho=destino) == 2
    linhas = list(csv.DictReader(open(destino, encoding="utf8")))
    assert [l["id"] for l in linhas] == ["1", "2"] and list(linhas[0].keys()) == CAMPOS
