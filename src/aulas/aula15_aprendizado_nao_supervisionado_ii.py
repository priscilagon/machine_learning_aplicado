# %% [markdown]
# # Aula 15 — Aprendizado não supervisionado II: escolha de k e interpretação de clusters
#
# **Fase do projeto:** Projeto Não Supervisionado – Fase NS2: escolha de k, interpretação e rotulagem dos clusters
#
# Código de apoio da aula (apostila, capítulo 15). Execute célula por célula.
# Usa apenas bases que acompanham o scikit-learn, sem download.

# %% Preparação (não faz parte da apostila; deixa este arquivo executável sozinho)
from sklearn.datasets import load_iris
from sklearn.preprocessing import StandardScaler
X, y = load_iris(return_X_y=True, as_frame=True)
X_esc = StandardScaler().fit_transform(X)
df = X.copy()

# %% Exemplo 15.1
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score

for k in range(2, 8):
    km = KMeans(n_clusters=k, n_init=10, random_state=42).fit(X_esc)
    print(k, round(km.inertia_, 1), round(silhouette_score(X_esc, km.labels_), 3))

# %% Exemplo 15.2
df['cluster'] = km.labels_
print(df['cluster'].value_counts())               # tamanho de cada grupo
print(df.groupby('cluster').mean(numeric_only=True))   # perfil médio de cada grupo
