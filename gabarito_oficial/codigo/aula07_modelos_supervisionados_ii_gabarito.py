# %% [markdown]
# # Gabarito de código — Aula 07
#
# **USO EXCLUSIVO DO PROFESSOR.** Trechos de referência das respostas. Execute após as células da aula `src/aulas/aula07_modelos_supervisionados_ii.py` (usam variáveis definidas nela).

# %% Referência 7.1
from sklearn.metrics import accuracy_score, recall_score

for limiar in (0.5, 0.7, 0.9):
    y_pred = (proba >= limiar).astype(int)
    print(limiar,
          'acurácia:', round(accuracy_score(y_teste, y_pred), 3),
          'recall:', round(recall_score(y_teste, y_pred), 3))
