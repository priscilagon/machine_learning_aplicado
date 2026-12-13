# %% [markdown]
# # Gabarito de código — Aula 15
#
# **USO EXCLUSIVO DO PROFESSOR.** Trechos de referência das respostas. Execute após as células da aula `src/aulas/aula15_aprendizado_nao_supervisionado_ii.py` (usam variáveis definidas nela).

# %% Referência 15.1
for k in range(2, 8):
    km = KMeans(n_clusters=k, n_init=10, random_state=42).fit(X_esc)
    print(k, round(km.inertia_, 1), round(silhouette_score(X_esc, km.labels_), 3))
