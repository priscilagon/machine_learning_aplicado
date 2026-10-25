# %% [markdown]
# # Aula 05 — Preparação de dados II: normalização/padronização, encoding e separação treino/validação/teste
#
# **Fase do projeto:** Fase 3 do projeto – Pré-processamento (parte 2: escala, encoding e divisão dos dados)
#
# Código de apoio da aula (apostila, capítulo 5). Execute célula por célula.
# Usa apenas bases que acompanham o scikit-learn, sem download.

# %% Preparação (não faz parte da apostila; deixa este arquivo executável sozinho)
from pathlib import Path
_aqui = Path(__file__).resolve().parent if "__file__" in globals() else Path.cwd()
CAMINHO_DADOS = next(p / "data/exemplo/dados.csv" for p in [_aqui, *_aqui.parents] if (p / "data/exemplo/dados.csv").exists())
import pandas as pd
df = pd.read_csv(CAMINHO_DADOS).dropna()   # na aula 4 você trata os ausentes; aqui usamos só as linhas completas
X, y = df[["idade", "renda", "cidade"]], df["comprou"]

# %% Exemplo 5.1
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression

# 70% treino; 30% restante dividido em 15% validação e 15% teste
X_treino, X_temp, y_treino, y_temp = train_test_split(
    X, y, test_size=0.30, stratify=y, random_state=42)
X_val, X_teste, y_val, y_teste = train_test_split(
    X_temp, y_temp, test_size=0.50, stratify=y_temp, random_state=42)

prep = ColumnTransformer([
    ('num', StandardScaler(), ['idade', 'renda']),
    ('cat', OneHotEncoder(handle_unknown='ignore'), ['cidade'])
])

modelo = Pipeline([
    ('prep', prep),
    ('clf', LogisticRegression(max_iter=1000))
])

modelo.fit(X_treino, y_treino)            # tudo aprendido só no treino
print(modelo.score(X_val, y_val))         # acurácia na validação

# %% [markdown]
# ## Atividade da aula (para o estudante resolver)
# O código abaixo contém um erro metodológico. Identifique-o, explique o problema e escreva a versão corrigida.
#
# Código dado (contém o problema):
#
#     from sklearn.preprocessing import StandardScaler
#     from sklearn.model_selection import train_test_split
#     
#     scaler = StandardScaler()
#     X_esc = scaler.fit_transform(X)
#     X_treino, X_teste, y_treino, y_teste = train_test_split(X_esc, y, test_size=0.2)
