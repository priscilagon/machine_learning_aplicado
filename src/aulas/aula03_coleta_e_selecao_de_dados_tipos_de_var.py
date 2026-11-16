# %% [markdown]
# # Aula 03 — Coleta e seleção de dados, tipos de variáveis e exploração inicial com pandas
#
# **Fase do projeto:** Fase 2 do projeto – Coleta/seleção de dados e análise exploratória inicial
#
# Código de apoio da aula (apostila, capítulo 3). Execute célula por célula.
# Usa apenas bases que acompanham o scikit-learn, sem download.

# %% Preparação (não faz parte da apostila; deixa este arquivo executável sozinho)
from pathlib import Path
_aqui = Path(__file__).resolve().parent if "__file__" in globals() else Path.cwd()
CAMINHO_DADOS = next(p / "data/exemplo/dados.csv" for p in [_aqui, *_aqui.parents] if (p / "data/exemplo/dados.csv").exists())

# %% Exemplo 3.1
import pandas as pd

df = pd.read_csv(CAMINHO_DADOS)       # na apostila: pd.read_csv('dados.csv')
# Arquivos brasileiros costumam exigir parâmetros extras:
# df = pd.read_csv('dados.csv', sep=';', decimal=',', encoding='latin-1')

df.shape          # (linhas, colunas)
df.head()         # primeiras linhas
df.info()         # tipos de cada coluna e contagem de valores não nulos
df.describe()     # estatísticas das colunas numéricas
df['cidade'].value_counts()   # contagem de cada categoria
df.isna().sum()   # valores ausentes por coluna

# %% Exemplo 3.2
import matplotlib.pyplot as plt
import seaborn as sns

sns.histplot(df['renda'])            # distribuição de uma variável numérica
plt.show()
sns.boxplot(x='comprou', y='renda', data=df)   # compara a renda entre as classes
plt.show()
sns.countplot(x='cidade', data=df)   # frequência de cada categoria
plt.show()
