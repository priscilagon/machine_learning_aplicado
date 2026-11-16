# %% [markdown]
# # Gabarito de código — Aula 18
#
# **USO EXCLUSIVO DO PROFESSOR.** Trechos de referência das respostas. Execute após as células da aula `src/aulas/aula18_boas_praticas_e_reprodutibilidade.py` (usam variáveis definidas nela).

# %% Referência 18.1
from sklearn.ensemble import RandomForestClassifier
from sklearn.inspection import permutation_importance
import pandas as pd

rf = RandomForestClassifier(n_estimators=200, random_state=42).fit(X_treino, y_treino)
r = permutation_importance(rf, X_teste, y_teste, n_repeats=10, random_state=42)
print(pd.Series(r.importances_mean, index=X.columns).sort_values(ascending=False).head())
print(pd.Series(rf.feature_importances_, index=X.columns).sort_values(ascending=False).head())
