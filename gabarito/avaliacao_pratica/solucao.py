# %% [markdown]
# # SOLUÇÃO DE REFERÊNCIA — Avaliação prática (Aula 10): cancelamento na academia
# **Uso exclusivo do professor.** Outras soluções corretas devem ser aceitas.
# Os valores esperados batem com o slide 37 do deck da Aula 10 (120 exemplos de teste, `random_state=42`).

# %% 1. Carregar e diagnosticar
from pathlib import Path

import numpy as np
import pandas as pd

SEED = 42
CAMINHO = Path(__file__).resolve().parents[2] / "avaliacao_pratica" / "dados" / "academia_cancelamento.csv"
df = pd.read_csv(CAMINHO)
print("formato:", df.shape, "| duplicadas:", int(df.duplicated().sum()))
print("ausentes:", df.isna().sum().to_dict())
print("plano:", df["plano"].value_counts().to_dict())
print(df[["idade", "meses_matricula", "visitas_mes", "distancia_km", "mensalidade"]].describe().loc[["min", "max"]].round(1))
# Problemas esperados: 2 linhas duplicadas; 4 'plano' em minúsculas; ausentes em idade (12),
# visitas_mes (36) e distancia_km (30); 3 mensalidades de 899,0 (as demais: 89,9 / 149,9 / 199,9).

# %% 2. Limpeza que não aprende dos dados (pode ser feita antes de dividir)
df = df.drop_duplicates().copy()                      # 602 -> 600
df["plano"] = df["plano"].str.capitalize()            # 'premium' -> 'Premium'
df.loc[df["mensalidade"] > 500, "mensalidade"] = np.nan   # valor absurdo vira ausente (imputado no Pipeline)
print("únicos:", len(df), "| planos:", df["plano"].value_counts().to_dict(),
      "| cancelamentos:", int(df["cancelou"].sum()), f"({df['cancelou'].mean():.1%})")

# %% 3. Dividir ANTES de qualquer ajuste aprendido
from sklearn.model_selection import train_test_split

X = df.drop(columns="cancelou")
y = df["cancelou"]
X_treino, X_teste, y_treino, y_teste = train_test_split(
    X, y, test_size=0.2, stratify=y, random_state=SEED)
print("treino:", X_treino.shape, "| teste:", X_teste.shape, "| cancelamentos no teste:", int(y_teste.sum()))

# %% 4. Pré-processamento em Pipeline (imputar, escalar, codificar: ajustados só no treino)
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

NUM = ["idade", "meses_matricula", "visitas_mes", "distancia_km", "mensalidade"]
CAT = ["plano", "horario"]


def preprocessador(escalar=True):
    passos = [("imputar", SimpleImputer(strategy="median"))]
    if escalar:
        passos.append(("escala", StandardScaler()))
    return ColumnTransformer([
        ("num", Pipeline(passos), NUM),
        ("cat", OneHotEncoder(handle_unknown="ignore"), CAT),
    ])


# %% 5. Baseline e dois (ou três) modelos, na mesma divisão
from sklearn.dummy import DummyClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.svm import SVC

modelos = {
    "Dummy (baseline)": Pipeline([("pre", preprocessador()), ("m", DummyClassifier(strategy="most_frequent"))]),
    "Regressão Logística": Pipeline([("pre", preprocessador()), ("m", LogisticRegression(max_iter=1000))]),
    "Random Forest (200)": Pipeline([("pre", preprocessador(escalar=False)),
                                     ("m", RandomForestClassifier(n_estimators=200, random_state=SEED))]),
    "SVC RBF (C=1)": Pipeline([("pre", preprocessador()), ("m", SVC(kernel="rbf", C=1))]),
}

# %% 6. Medir no teste (usado uma única vez)
from sklearn.metrics import accuracy_score, confusion_matrix, f1_score, precision_score, recall_score

linhas = []
for nome, modelo in modelos.items():
    modelo.fit(X_treino, y_treino)
    previsto = modelo.predict(X_teste)
    vn, fp, fn, vp = confusion_matrix(y_teste, previsto).ravel()
    linhas.append({
        "modelo": nome,
        "treino": modelo.score(X_treino, y_treino),
        "acuracia": accuracy_score(y_teste, previsto),
        "precisao": precision_score(y_teste, previsto, zero_division=0),
        "recall": recall_score(y_teste, previsto),
        "f1": f1_score(y_teste, previsto),
        "VN": vn, "FP": fp, "FN": fn, "VP": vp,
    })
resultado = pd.DataFrame(linhas).set_index("modelo")
print(resultado.round(3).to_string())

# %% 7. Conferência com os valores de referência (tolerância para versões diferentes do scikit-learn)
ref = {  # modelo: (acurácia, precisão, recall, F1)
    "Dummy (baseline)": (0.692, 0.0, 0.0, 0.0),
    "Regressão Logística": (0.800, 0.741, 0.541, 0.625),
    "Random Forest (200)": (0.750, 0.667, 0.378, 0.483),
    "SVC RBF (C=1)": (0.792, 0.833, 0.405, 0.545),
}
assert len(df) == 600 and len(X_treino) == 480 and len(X_teste) == 120 and int(y_teste.sum()) == 37
for nome, valores in ref.items():
    obtido = resultado.loc[nome, ["acuracia", "precisao", "recall", "f1"]].to_numpy(dtype=float)
    assert np.allclose(obtido, valores, atol=0.04), (nome, obtido, valores)
assert resultado.loc["Random Forest (200)", "treino"] == 1.0   # sobreajuste: treino perfeito, teste mais baixo
print("\nConferência com o slide 37 da Aula 10: ok")

# %% 8. Importância das variáveis (floresta) e texto-modelo de interpretação
floresta = modelos["Random Forest (200)"]
nomes = floresta[:-1].get_feature_names_out()
importancia = pd.Series(floresta[-1].feature_importances_, index=nomes).sort_values(ascending=False)
print(importancia.head(5).round(3).to_string())

TEXTO_MODELO = """
Escolho a regressão logística: teve o maior F1 (0,625), com precisão 0,741 e recall 0,541, contra 0,483
da floresta (que acerta 100% no treino e só 75% no teste: sobreajuste) e 0,545 do SVC. O baseline que
sempre diz "permanece" acerta 69,2%, mas detecta zero cancelamentos; por isso a acurácia (0,800) sozinha
engana. Ainda assim a logística deixa passar 17 dos 37 cancelamentos do teste (recall 0,541). Limitação:
só 120 exemplos de teste e uma única divisão; diferenças de 2 a 3 exemplos não são conclusivas, e os
dados são fictícios.
"""
print(TEXTO_MODELO.strip())
