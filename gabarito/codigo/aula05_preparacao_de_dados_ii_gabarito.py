# %% [markdown]
# # Gabarito de código — Aula 05
#
# **USO EXCLUSIVO DO PROFESSOR.** Trechos de referência das respostas. Execute após as células da aula `src/aulas/aula05_preparacao_de_dados_ii.py` (usam variáveis definidas nela).

# %% Preparação (o gabarito do exercício usa só as variáveis numéricas)
X = X[['idade', 'renda']]

# %% Referência 5.1
X_treino, X_teste, y_treino, y_teste = train_test_split(
    X, y, test_size=0.2, stratify=y, random_state=42)

scaler = StandardScaler()
X_treino_esc = scaler.fit_transform(X_treino)   # aprende só no treino
X_teste_esc = scaler.transform(X_teste)         # apenas aplica no teste
