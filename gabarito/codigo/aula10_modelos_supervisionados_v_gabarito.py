# %% [markdown]
# # Gabarito de código — Aula 10
#
# **USO EXCLUSIVO DO PROFESSOR.** Trechos de referência das respostas. Execute após as células da aula `src/aulas/aula10_modelos_supervisionados_v.py` (usam variáveis definidas nela).

# %% Referência 10.1
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, recall_score

modelos = {
    'Logística': make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000)),
    'Random Forest': RandomForestClassifier(n_estimators=200, random_state=42),
    'SVM': make_pipeline(StandardScaler(), SVC(kernel='rbf', C=1.0, random_state=42)),
}
for nome, m in modelos.items():
    m.fit(X_treino, y_treino)
    y_pred = m.predict(X_teste)
    print(nome,
          'acc:', round(accuracy_score(y_teste, y_pred), 3),
          'recall maligno:', round(recall_score(y_teste, y_pred, pos_label=0), 3))
