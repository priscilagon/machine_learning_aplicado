# %% [markdown]
# # Aula 04 — Preparação de dados I: dados faltantes e outliers
#
# **Fase do projeto:** Fase 3 do projeto – Pré-processamento (parte 1: dados faltantes e outliers)
#
# Código de apoio da aula (apostila, capítulo 4). Execute célula por célula.
# Usa apenas bases que acompanham o scikit-learn, sem download.

# %% Preparação (não faz parte da apostila; deixa este arquivo executável sozinho)
from pathlib import Path
_aqui = Path(__file__).resolve().parent if "__file__" in globals() else Path.cwd()
CAMINHO_DADOS = next(p / "data/exemplo/dados.csv" for p in [_aqui, *_aqui.parents] if (p / "data/exemplo/dados.csv").exists())
import pandas as pd
from sklearn.model_selection import train_test_split
df = pd.read_csv(CAMINHO_DADOS)
X_treino, X_teste = train_test_split(df.drop(columns="comprou"), test_size=0.2, random_state=42)
X_treino, X_teste = X_treino.copy(), X_teste.copy()

# %% Exemplo 4.1
df.isna().sum()              # quantidade de ausentes por coluna
(df.isna().mean() * 100)     # percentual de ausentes por coluna

# %% Exemplo 4.2
from sklearn.impute import SimpleImputer

imp = SimpleImputer(strategy='median')            # 'mean', 'median' ou 'most_frequent'
imp.fit(X_treino[['idade', 'renda']])             # aprende a mediana SOMENTE no treino
X_treino[['idade', 'renda']] = imp.transform(X_treino[['idade', 'renda']])
X_teste[['idade', 'renda']]  = imp.transform(X_teste[['idade', 'renda']])

# %% Exemplo 4.3
q1, q3 = df['renda'].quantile([0.25, 0.75])
iqr = q3 - q1
limite_inf = q1 - 1.5 * iqr
limite_sup = q3 + 1.5 * iqr

outliers = df[(df['renda'] < limite_inf) | (df['renda'] > limite_sup)]
print(len(outliers), 'possíveis outliers')
