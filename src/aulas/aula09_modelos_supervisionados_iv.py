# %% [markdown]
# # Aula 09 — Modelos supervisionados IV: Random Forest
#
# **Fase do projeto:** Fase 4 do projeto – Modelagem (conjunto de árvores: Random Forest)
#
# Código de apoio da aula (apostila, capítulo 9). Execute célula por célula.
# Usa apenas bases que acompanham o scikit-learn, sem download.

# %% Exemplo 9.1
import pandas as pd
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.tree import DecisionTreeClassifier

X, y = load_breast_cancer(return_X_y=True, as_frame=True)
X_treino, X_teste, y_treino, y_teste = train_test_split(
    X, y, test_size=0.2, stratify=y, random_state=42)

arvore = DecisionTreeClassifier(random_state=42).fit(X_treino, y_treino)
floresta = RandomForestClassifier(n_estimators=200, oob_score=True, random_state=42)
floresta.fit(X_treino, y_treino)

print('Árvore  - teste:', arvore.score(X_teste, y_teste))
print('Floresta - teste:', floresta.score(X_teste, y_teste))
print('Floresta - OOB  :', floresta.oob_score_)

imp = pd.Series(floresta.feature_importances_, index=X.columns)
print(imp.sort_values(ascending=False).head(5))
