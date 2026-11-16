# %% [markdown]
# # Aula 16 — Aprendizado não supervisionado III: agrupamento hierárquico e DBSCAN (noção)
#
# **Fase do projeto:** Projeto Não Supervisionado – Fase NS3: comparação de algoritmos de agrupamento
#
# Código de apoio da aula (apostila, capítulo 16). Execute célula por célula.
# Usa apenas bases que acompanham o scikit-learn, sem download.

# %% Preparação (não faz parte da apostila; deixa este arquivo executável sozinho)
from sklearn.datasets import load_iris
from sklearn.preprocessing import StandardScaler
X, y = load_iris(return_X_y=True, as_frame=True)
X_esc = StandardScaler().fit_transform(X)

# %% Exemplo 16.1
from scipy.cluster.hierarchy import linkage, dendrogram, fcluster
from sklearn.cluster import AgglomerativeClustering
import matplotlib.pyplot as plt

Z = linkage(X_esc, method='ward')          # matriz de uniões
dendrogram(Z, truncate_mode='lastp', p=20) # dendrograma resumido
plt.ylabel('distância de união'); plt.show()

rotulos = fcluster(Z, t=3, criterion='maxclust')       # cortar em 3 clusters
# Alternativa direta, no scikit-learn:
ag = AgglomerativeClustering(n_clusters=3, linkage='ward')
rotulos2 = ag.fit_predict(X_esc)

# %% Exemplo 16.2
from sklearn.cluster import DBSCAN
from sklearn.datasets import make_moons

Xm, ym = make_moons(n_samples=300, noise=0.05, random_state=42)
db = DBSCAN(eps=0.2, min_samples=5).fit(Xm)
print(set(db.labels_))              # {0, 1}; o rótulo -1 indicaria ruído
print((db.labels_ == -1).sum())     # quantidade de pontos de ruído
