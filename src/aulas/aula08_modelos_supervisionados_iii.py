# %% [markdown]
# # Aula 08 — Modelos supervisionados III: k-NN (noção) e Árvores de Decisão
#
# **Fase do projeto:** Fase 4 do projeto – Modelagem (segundo modelo: k-NN e árvore de decisão)
#
# Código de apoio da aula (apostila, capítulo 8). Execute célula por célula.
# Usa apenas bases que acompanham o scikit-learn, sem download.

# %% Exemplo 8.1
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.tree import DecisionTreeClassifier, plot_tree, export_text
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
import matplotlib.pyplot as plt

X, y = load_iris(return_X_y=True, as_frame=True)
X_treino, X_teste, y_treino, y_teste = train_test_split(
    X, y, test_size=0.3, stratify=y, random_state=42)

# k-NN com padronização
knn = make_pipeline(StandardScaler(), KNeighborsClassifier(n_neighbors=5))
knn.fit(X_treino, y_treino)
print('k-NN:', knn.score(X_teste, y_teste))

# Árvore de decisão
arvore = DecisionTreeClassifier(max_depth=3, random_state=42)
arvore.fit(X_treino, y_treino)
print('Árvore treino:', arvore.score(X_treino, y_treino))
print('Árvore teste :', arvore.score(X_teste, y_teste))

print(export_text(arvore, feature_names=list(X.columns)))   # regras em texto
plot_tree(arvore, feature_names=X.columns, class_names=['setosa', 'versicolor', 'virginica'], filled=True)
plt.show()
