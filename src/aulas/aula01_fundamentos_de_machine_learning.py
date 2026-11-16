# %% [markdown]
# # Aula 01 — Fundamentos de Machine Learning: conceito, relação com IA e tipos de problemas
#
# **Fase do projeto:** Abertura do projeto integrador – apresentação do ciclo de um projeto de ML
#
# Código de apoio da aula (apostila, capítulo 1). Execute célula por célula.
# Usa apenas bases que acompanham o scikit-learn, sem download.

# %% Exemplo 1.1
import pandas as pd
from sklearn.datasets import load_iris

iris = load_iris(as_frame=True)
df = iris.frame                 # DataFrame com as features e a coluna 'target'

print(df.shape)                 # (150, 5) -> 150 amostras e 5 colunas
print(df.head())                # primeiras linhas
print(df['target'].value_counts())   # quantas amostras por classe

X = df.drop(columns='target')   # features (entradas)
y = df['target']                # target (o que queremos prever)

# %% Exemplo 1.2
import matplotlib.pyplot as plt

plt.scatter(X['petal length (cm)'], X['petal width (cm)'], c=y)
plt.xlabel('Comprimento da pétala (cm)')
plt.ylabel('Largura da pétala (cm)')
plt.title('Iris: cada cor é uma espécie')
plt.show()
