# %% [markdown]
# # Gabarito de código — Aula 08
#
# **USO EXCLUSIVO DO PROFESSOR.** Trechos de referência das respostas. Execute após as células da aula `src/aulas/aula08_modelos_supervisionados_iii.py` (usam variáveis definidas nela).

# %% Referência 8.1
for prof in [1, 2, 3, 4, 5, None]:
    arv = DecisionTreeClassifier(max_depth=prof, random_state=42)
    arv.fit(X_treino, y_treino)
    print(prof, round(arv.score(X_treino, y_treino), 3), round(arv.score(X_teste, y_teste), 3))
