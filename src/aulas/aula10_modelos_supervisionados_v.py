# %% [markdown]
# # Aula 10 — Modelos supervisionados V: SVM (noção/aplicação) e avaliação prática individual
#
# **Fase do projeto:** Fase 4 do projeto – Consolidação da modelagem supervisionada
#
# Código de apoio da aula (apostila, capítulo 10). Execute célula por célula.
# Usa apenas bases que acompanham o scikit-learn, sem download.

# %% Exemplo 10.1
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC

X, y = load_breast_cancer(return_X_y=True, as_frame=True)
X_treino, X_teste, y_treino, y_teste = train_test_split(
    X, y, test_size=0.2, stratify=y, random_state=42)

for C in (0.01, 1, 100):
    svm = make_pipeline(StandardScaler(), SVC(kernel='rbf', C=C))
    svm.fit(X_treino, y_treino)
    print(C, round(svm.score(X_treino, y_treino), 3), round(svm.score(X_teste, y_teste), 3))
