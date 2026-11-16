# %% [markdown]
# # Aula 14 — Aprendizado não supervisionado I: K-Means
#
# **Fase do projeto:** Projeto Não Supervisionado – Fase NS1: objetivo de segmentação, preparação e primeiro agrupamento
#
# Código de apoio da aula (apostila, capítulo 14). Execute célula por célula.
# Usa apenas bases que acompanham o scikit-learn, sem download.

# %% Exemplo 14.1
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.datasets import load_iris
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

X, y = load_iris(return_X_y=True, as_frame=True)     # vamos IGNORAR y no agrupamento
X_esc = StandardScaler().fit_transform(X)

km = KMeans(n_clusters=3, n_init=10, random_state=42)
km.fit(X_esc)

print(km.labels_[:10])           # cluster de cada amostra
print(km.cluster_centers_)       # centroides (no espaço padronizado)
print(km.inertia_)               # soma dos quadrados das distâncias

plt.scatter(X_esc[:, 2], X_esc[:, 3], c=km.labels_)
plt.xlabel('petal length (padronizado)'); plt.ylabel('petal width (padronizado)')
plt.show()

# Apenas para estudo: comparar com as espécies reais
print(pd.crosstab(y, km.labels_))
