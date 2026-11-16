# %% [markdown]
# # Aula 13 — Overfitting/underfitting, regularização (noção) e Laboratório de Avaliação e Comparação de Modelos
#
# **Fase do projeto:** Fase 5 do projeto – Seleção do modelo final e Laboratório de Avaliação e Comparação de Modelos
#
# Código de apoio da aula (apostila, capítulo 13). Execute célula por célula.
# Usa apenas bases que acompanham o scikit-learn, sem download.

# %% Preparação (não faz parte da apostila; deixa este arquivo executável sozinho)
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
X, y = load_breast_cancer(return_X_y=True, as_frame=True)
X_treino, X_teste, y_treino, y_teste = train_test_split(X, y, test_size=0.2, stratify=y, random_state=42)

# %% Exemplo 13.1
from sklearn.model_selection import GridSearchCV
from sklearn.tree import DecisionTreeClassifier

grade = {'max_depth': [2, 3, 5, None], 'min_samples_leaf': [1, 5, 10]}
busca = GridSearchCV(DecisionTreeClassifier(random_state=42), grade,
                     cv=5, scoring='accuracy')
busca.fit(X_treino, y_treino)         # usa apenas o treino (com validação cruzada)

print(busca.best_params_, busca.best_score_)
melhor = busca.best_estimator_        # modelo final reajustado com os melhores parâmetros
