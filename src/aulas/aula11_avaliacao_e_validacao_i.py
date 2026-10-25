# %% [markdown]
# # Aula 11 — Avaliação e validação I: métricas de classificação
#
# **Fase do projeto:** Fase 5 do projeto – Avaliação dos modelos (métricas de classificação)
#
# Código de apoio da aula (apostila, capítulo 11). Execute célula por célula.
# Usa apenas bases que acompanham o scikit-learn, sem download.

# %% Exemplo 11.1
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (confusion_matrix, ConfusionMatrixDisplay,
                             classification_report)
import matplotlib.pyplot as plt

X, y = load_breast_cancer(return_X_y=True, as_frame=True)
X_treino, X_teste, y_treino, y_teste = train_test_split(
    X, y, test_size=0.2, stratify=y, random_state=42)

modelo = make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000))
modelo.fit(X_treino, y_treino)
y_pred = modelo.predict(X_teste)

print(confusion_matrix(y_teste, y_pred))
print(classification_report(y_teste, y_pred, target_names=['maligno', 'benigno']))
ConfusionMatrixDisplay.from_predictions(y_teste, y_pred, display_labels=['maligno', 'benigno'])
plt.show()
