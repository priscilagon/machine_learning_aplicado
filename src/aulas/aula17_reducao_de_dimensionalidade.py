# %% [markdown]
# # Aula 17 — Redução de dimensionalidade: PCA (aplicação) e t-SNE (noção)
#
# **Fase do projeto:** Projeto Não Supervisionado – Fase NS4: visualização com PCA e entrega do projeto
#
# Código de apoio da aula (apostila, capítulo 17). Execute célula por célula.
# Usa apenas bases que acompanham o scikit-learn, sem download.

# %% Exemplo 17.1
import numpy as np
import matplotlib.pyplot as plt
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler
from sklearn.datasets import load_iris

X, y = load_iris(return_X_y=True, as_frame=True)
X_esc = StandardScaler().fit_transform(X)

pca = PCA().fit(X_esc)
print(pca.explained_variance_ratio_)             # variância explicada por componente
print(np.cumsum(pca.explained_variance_ratio_))  # variância acumulada

pca2 = PCA(n_components=2)
Z = pca2.fit_transform(X_esc)                    # dados projetados em 2D
print(pca2.components_)                          # cargas de cada componente

plt.scatter(Z[:, 0], Z[:, 1], c=y)
plt.xlabel('PC1'); plt.ylabel('PC2'); plt.show()

# %% Exemplo 17.2
from sklearn.manifold import TSNE

T = TSNE(n_components=2, perplexity=30, random_state=42).fit_transform(X_esc)
plt.scatter(T[:, 0], T[:, 1], c=y)
plt.show()
