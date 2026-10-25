# %% [markdown]
# # Aula 07 — Modelos supervisionados II: Regressão Logística
#
# **Fase do projeto:** Fase 4 do projeto – Modelagem (classificação)
#
# Código de apoio da aula (apostila, capítulo 7). Execute célula por célula.
# Usa apenas bases que acompanham o scikit-learn, sem download.

# %% Exemplo 7.1
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

X, y = load_breast_cancer(return_X_y=True, as_frame=True)
X_treino, X_teste, y_treino, y_teste = train_test_split(
    X, y, test_size=0.2, stratify=y, random_state=42)

modelo = make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000))
modelo.fit(X_treino, y_treino)

y_pred = modelo.predict(X_teste)                  # classe (limiar 0,5)
proba = modelo.predict_proba(X_teste)[:, 1]       # probabilidade da classe 1
print(accuracy_score(y_teste, y_pred))

# Mudando o limiar para 0,9
y_pred_09 = (proba >= 0.9).astype(int)
print(accuracy_score(y_teste, y_pred_09))
