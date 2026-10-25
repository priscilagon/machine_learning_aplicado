# %% [markdown]
# # Aula 06 — Modelos supervisionados I: Regressão Linear
#
# **Fase do projeto:** Fase 4 do projeto – Modelagem (modelo de referência e regressão)
#
# Código de apoio da aula (apostila, capítulo 6). Execute célula por célula.
# Usa apenas bases que acompanham o scikit-learn, sem download.

# %% Exemplo 6.1
import numpy as np
from sklearn.datasets import load_diabetes
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.dummy import DummyRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

X, y = load_diabetes(return_X_y=True, as_frame=True)
X_treino, X_teste, y_treino, y_teste = train_test_split(
    X, y, test_size=0.2, random_state=42)

modelo = LinearRegression().fit(X_treino, y_treino)
y_pred = modelo.predict(X_teste)

print('intercepto:', modelo.intercept_)
print('coeficientes:', modelo.coef_)
print('MAE :', mean_absolute_error(y_teste, y_pred))
print('RMSE:', np.sqrt(mean_squared_error(y_teste, y_pred)))
print('R²  :', r2_score(y_teste, y_pred))

# baseline: prever sempre a média do treino
base = DummyRegressor(strategy='mean').fit(X_treino, y_treino)
print('R² baseline:', r2_score(y_teste, base.predict(X_teste)))
