"""Avaliação e registro de experimentos."""
import csv
from datetime import date

from sklearn.model_selection import KFold, StratifiedKFold, cross_val_score

from .config import EXPERIMENTOS, SEED

CAMPOS = ["id", "data", "modelo", "hiperparametros", "validacao", "metrica_principal",
          "media_cv", "desvio_cv", "teste", "observacoes", "responsavel"]


def resumo_validacao_cruzada(modelo, X, y, scoring="accuracy", n_splits=5, estratificada=True, seed=SEED):
    """Retorna {'media': ..., 'desvio': ...} da validação cruzada (use SÓ dados de treino)."""
    cv_cls = StratifiedKFold if estratificada else KFold
    cv = cv_cls(n_splits=n_splits, shuffle=True, random_state=seed)
    notas = cross_val_score(modelo, X, y, cv=cv, scoring=scoring)
    return {"media": float(notas.mean()), "desvio": float(notas.std())}


def registrar_experimento(modelo, hiperparametros, metrica_principal, media_cv, desvio_cv,
                          teste="", observacoes="", responsavel="", validacao="5-fold estratificada",
                          caminho=EXPERIMENTOS):
    """Acrescenta uma linha à tabela de experimentos (CSV) e devolve o id do experimento."""
    caminho = __import__("pathlib").Path(caminho)
    existe = caminho.exists() and caminho.stat().st_size > 0
    linhas = list(csv.DictReader(open(caminho, encoding="utf8"))) if existe else []
    novo_id = len(linhas) + 1
    with open(caminho, "a", newline="", encoding="utf8") as f:
        escritor = csv.DictWriter(f, fieldnames=CAMPOS)
        if not existe:
            escritor.writeheader()
        escritor.writerow({
            "id": novo_id, "data": date.today().isoformat(), "modelo": modelo,
            "hiperparametros": hiperparametros, "validacao": validacao,
            "metrica_principal": metrica_principal, "media_cv": round(media_cv, 4),
            "desvio_cv": round(desvio_cv, 4), "teste": teste, "observacoes": observacoes,
            "responsavel": responsavel,
        })
    return novo_id
