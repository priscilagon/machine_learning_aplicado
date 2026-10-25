# %% [markdown]
# # Aula 18 — Boas práticas e reprodutibilidade: notebooks, seed, rastreio de experimentos, Git/GitHub e interpretabilidade
#
# **Fase do projeto:** Fase 6 do projeto – Documentação e versionamento do projeto integrador
#
# Código de apoio da aula (apostila, capítulo 18). Execute célula por célula.
# Usa apenas bases que acompanham o scikit-learn, sem download.

# %% Preparação (não faz parte da apostila; deixa este arquivo executável sozinho)
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
X, y = load_breast_cancer(return_X_y=True, as_frame=True)
X_treino, X_teste, y_treino, y_teste = train_test_split(X, y, test_size=0.2, stratify=y, random_state=42)
modelo = RandomForestClassifier(n_estimators=50, random_state=42).fit(X_treino, y_treino)

# %% Exemplo 18.1
import numpy as np
SEED = 42
np.random.seed(SEED)

# Passe a semente para tudo que sorteia:
# train_test_split(..., random_state=SEED)
# RandomForestClassifier(..., random_state=SEED)
# KMeans(..., random_state=SEED)

# %% [markdown]
# ### Exemplo 18.2 — comandos Git
# Os comandos de terminal estão em `aula18_comandos_git.sh`.

# %% Exemplo 18.3
import pandas as pd
from sklearn.inspection import permutation_importance

r = permutation_importance(modelo, X_teste, y_teste, n_repeats=10, random_state=42)
imp = pd.Series(r.importances_mean, index=X_teste.columns).sort_values(ascending=False)
print(imp.head())
