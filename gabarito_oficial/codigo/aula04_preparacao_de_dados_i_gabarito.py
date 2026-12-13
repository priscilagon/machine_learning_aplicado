# %% [markdown]
# # Gabarito de código — Aula 04
#
# **USO EXCLUSIVO DO PROFESSOR.** Trechos de referência das respostas. Execute após as células da aula `src/aulas/aula04_preparacao_de_dados_i.py` (usam variáveis definidas nela).

# %% Referência 4.1
# (a) percentual de ausentes por coluna
print(df.isna().mean() * 100)

# (b) outliers de 'renda' pela regra do IQR
q1, q3 = df['renda'].quantile([0.25, 0.75])
iqr = q3 - q1
inf, sup = q1 - 1.5 * iqr, q3 + 1.5 * iqr
outliers = df[(df['renda'] < inf) | (df['renda'] > sup)]
print(outliers)
