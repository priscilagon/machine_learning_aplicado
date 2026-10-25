# %% [markdown]
# # Gabarito de código — Aula 16
#
# **USO EXCLUSIVO DO PROFESSOR.** Trechos de referência das respostas. Execute após as células da aula `src/aulas/aula16_aprendizado_nao_supervisionado_iii.py` (usam variáveis definidas nela).

# %% Referência 16.1
from sklearn.metrics import adjusted_rand_score
from sklearn.cluster import KMeans, DBSCAN, AgglomerativeClustering

print('K-Means ', adjusted_rand_score(ym, KMeans(2, n_init=10, random_state=42).fit_predict(Xm)))
print('Ward    ', adjusted_rand_score(ym, AgglomerativeClustering(2, linkage='ward').fit_predict(Xm)))
print('Single  ', adjusted_rand_score(ym, AgglomerativeClustering(2, linkage='single').fit_predict(Xm)))
print('DBSCAN  ', adjusted_rand_score(ym, DBSCAN(eps=0.2, min_samples=5).fit_predict(Xm)))
