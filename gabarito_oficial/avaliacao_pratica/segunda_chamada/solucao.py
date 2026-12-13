# %% [markdown]
# # SOLUÇÃO DE REFERÊNCIA — Avaliação Prática (Aula 10)
# **Uso exclusivo do professor.** Outras soluções corretas devem ser aceitas.

# %% 1. Carregar e explorar
import numpy as np
import pandas as pd
from sklearn.datasets import load_wine

SEED = 42
X, y = load_wine(return_X_y=True, as_frame=True)
print(X.shape, "| classes:", y.value_counts().sort_index().to_dict())
print("Ausentes:", int(X.isna().sum().sum()))
print(X.describe().T[["mean", "std", "min", "max"]].round(2).head(5))
# Observações esperadas: 178 amostras, 13 variáveis numéricas, sem ausentes;
# classes razoavelmente equilibradas (59/71/48); escalas muito diferentes (ex.: proline x hue).

# %% 2. Divisão e pré-processamento (sem vazamento)
from sklearn.model_selection import train_test_split, StratifiedKFold, cross_val_score
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

X_treino, X_teste, y_treino, y_teste = train_test_split(
    X, y, test_size=0.2, stratify=y, random_state=SEED)
print(X_treino.shape, X_teste.shape)

# %% 3. Baseline e dois modelos (cada um em Pipeline com StandardScaler)
from sklearn.dummy import DummyClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC
from sklearn.linear_model import LogisticRegression

modelos = {
    "Baseline (classe majoritária)": DummyClassifier(strategy="most_frequent"),
    "k-NN (k=5)": Pipeline([("esc", StandardScaler()), ("clf", KNeighborsClassifier(n_neighbors=5))]),
    "Random Forest": Pipeline([("esc", StandardScaler()), ("clf", RandomForestClassifier(n_estimators=200, random_state=SEED))]),
    "SVM (RBF)": Pipeline([("esc", StandardScaler()), ("clf", SVC(kernel="rbf", C=1.0, random_state=SEED))]),
    "Regressão Logística": Pipeline([("esc", StandardScaler()), ("clf", LogisticRegression(max_iter=1000, random_state=SEED))]),
}

# %% 4. Validação cruzada (5 folds estratificados) apenas no treino
cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=SEED)
linhas = []
for nome, m in modelos.items():
    s = cross_val_score(m, X_treino, y_treino, cv=cv, scoring="accuracy")
    linhas.append((nome, s.mean(), s.std()))
tabela = pd.DataFrame(linhas, columns=["modelo", "acc_media", "acc_desvio"]).round(3)
print(tabela.to_string(index=False))

# %% 4b. Modelo final no teste (uma única vez)
from sklearn.metrics import confusion_matrix, classification_report
escolhido = "SVM (RBF)"       # exemplo: qualquer modelo bem justificado é aceito
modelo_final = modelos[escolhido].fit(X_treino, y_treino)
y_prev = modelo_final.predict(X_teste)
print(confusion_matrix(y_teste, y_prev))
print(classification_report(y_teste, y_prev, digits=3))

# %% 6. Interpretação: importância por permutação
from sklearn.inspection import permutation_importance
r = permutation_importance(modelo_final, X_teste, y_teste, n_repeats=20, random_state=SEED)
imp = pd.Series(r.importances_mean, index=X.columns).sort_values(ascending=False)
print(imp.head(5).round(3))
