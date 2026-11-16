# %% [markdown]
# # Aula 12 — Avaliação e validação II: métricas de regressão e validação cruzada
#
# **Fase do projeto:** Fase 5 do projeto – Avaliação dos modelos (métricas de regressão e validação cruzada)
#
# Código de apoio da aula (apostila, capítulo 12). Execute célula por célula.
# Usa apenas bases que acompanham o scikit-learn, sem download.

# %% Exemplo 12.1
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import StratifiedKFold, cross_val_score, cross_validate
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier

X, y = load_breast_cancer(return_X_y=True, as_frame=True)
cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)

modelos = {
    'Logística': make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000)),
    'Random Forest': RandomForestClassifier(n_estimators=100, random_state=42),
}
for nome, modelo in modelos.items():
    notas = cross_val_score(modelo, X, y, cv=cv, scoring='accuracy')
    print(nome, notas.round(3), 'média:', notas.mean().round(3), 'desvio:', notas.std().round(3))

# Várias métricas de uma vez
res = cross_validate(modelos['Logística'], X, y, cv=cv,
                     scoring=['accuracy', 'recall', 'f1'])
print(res['test_recall'].mean())
