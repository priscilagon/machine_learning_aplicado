# %% [markdown]
# # Ciclo de vida de um projeto de Machine Learning: etapas 1 a 6
#
# **Componente:** Machine Learning Aplicado · CETAM · Técnico em Inteligência Artificial
#
# **Caso de demonstração (FICTÍCIO):** um provedor de internet de Manaus quer
# **prever quais clientes têm maior chance de cancelar** o serviço, para que a equipe
# de retenção priorize o contato. Todos os dados deste arquivo são **sintéticos**:
# não existem pessoas, clientes ou empresa reais.
#
# | Etapa | O que fazemos | Onde está |
# |:-:|---|---|
# | 1 | Definição do problema (Canvas, métrica, baseline) | Seção 1 |
# | 2 | Coleta e exploração dos dados (dicionário, qualidade, EDA, LGPD) | Seção 2 |
# | 3 | Pré-processamento (limpeza, divisão, *pipeline* sem vazamento) | Seção 3 |
# | 4 | Modelagem (baseline, modelos, validação cruzada, ajuste) | Seção 4 |
# | 5 | Avaliação (teste uma única vez, erros, importância) | Seção 5 |
# | 6 | Comunicação (resumo, limitações, modelo salvo, referências) | Seção 6 |
#
# ## Como executar
#
# **Google Colab:** abra o arquivo `.ipynb` em <https://colab.research.google.com>
# (*Arquivo > Fazer upload*), clique em *Ambiente de execução > Executar tudo*.
# Se quiser usar o CSV pronto, envie `clientes_internet_ficticio.csv` pelo painel de
# arquivos (ícone de pasta); se ele não estiver lá, o código o **gera** sozinho.
#
# **VS Code:** instale a extensão *Python* (e *Jupyter*), crie o ambiente
# (`python -m venv .venv`), instale as bibliotecas (`pip install -r requirements.txt`),
# abra este `.py` e use *Run Cell* em cada bloco `# %%`, ou execute tudo com
# `python ciclo_ml_1_a_6.py`.
#
# As etapas seguem o ciclo de ML do curso e a ideia de fases do CRISP-DM
# (Chapman et al., 2000). As referências completas estão no final.

# %%
# ---------------------------------------------------------------
# 0. PREPARAÇÃO DO AMBIENTE
# ---------------------------------------------------------------
# No Colab, as bibliotecas abaixo já vêm instaladas. Se faltar alguma, descomente:
# !pip install -q numpy pandas scikit-learn matplotlib joblib

import sys
import platform
import warnings
from datetime import date
from pathlib import Path

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import sklearn
import joblib

from sklearn.base import BaseEstimator, TransformerMixin, clone
from sklearn.compose import ColumnTransformer
from sklearn.dummy import DummyClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.inspection import permutation_importance
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (ConfusionMatrixDisplay,
                             accuracy_score, classification_report,
                             confusion_matrix, f1_score, precision_score,
                             recall_score, roc_auc_score, roc_curve)
from sklearn.model_selection import (GridSearchCV, StratifiedKFold,
                                     cross_val_predict, cross_validate,
                                     train_test_split)
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.tree import DecisionTreeClassifier

warnings.filterwarnings("ignore")

try:                      # em notebook (Colab/Jupyter) mostra tabelas formatadas
    from IPython.display import display
except ImportError:       # no terminal, imprime como texto
    display = print


pd.set_option("display.width", 200)
pd.set_option("display.max_columns", 30)


def br(x, casas=3):
    """Formata número no padrão brasileiro (vírgula decimal)."""
    return f"{x:.{casas}f}".replace(".", ",")


SEED = 42                 # semente única: o resultado pode ser repetido
np.random.seed(SEED)

try:                      # pasta onde este arquivo está (VS Code / terminal)
    PASTA = Path(__file__).resolve().parent
except NameError:         # Colab / Jupyter: pasta de trabalho atual
    PASTA = Path.cwd()
SAIDA = PASTA / "saida"   # figuras, tabelas e modelo salvos aqui
SAIDA.mkdir(exist_ok=True)
ARQ_CSV = PASTA / "clientes_internet_ficticio.csv"

plt.rcParams.update({"figure.dpi": 110, "axes.spines.top": False,
                     "axes.spines.right": False})
AZUL, LARANJA, VERDE, CINZA = "#1058A0", "#E07B00", "#087030", "#8A93A6"

print(f"Python {platform.python_version()} · pandas {pd.__version__} · "
      f"numpy {np.__version__} · scikit-learn {sklearn.__version__}")
print("Pasta de trabalho:", PASTA)

# %% [markdown]
# ---
# ## Etapa 1 · Definição do problema
#
# Antes de qualquer código de modelo, escrevemos **qual decisão** o projeto apoia e
# **como saberemos se deu certo**. O critério de sucesso é definido **antes** de ver
# os resultados (para não "ajustar a meta" ao que saiu).

# %%
canvas = {
    "Pergunta de negócio": "Quais clientes têm maior chance de cancelar nos próximos meses?",
    "Decisão apoiada": "Priorizar quem recebe uma oferta de retenção (a equipe liga primeiro "
                       "para os de maior risco).",
    "Tipo de problema": "Classificação binária (cancelou = 1; não cancelou = 0).",
    "Variável-alvo": "cancelou",
    "Classe de interesse": "cancelou = 1 (a classe rara: o erro mais caro é NÃO enxergá-la).",
    "Critério de sucesso (definido antes)": "Recall >= 0,70 e precisão >= 0,50 para 'cancelou', no teste.",
    "Baseline": "Prever sempre 'não cancelou' (acerta muito, mas detecta zero cancelamentos).",
    "Riscos": "Falso negativo: perder um cliente que poderia ser retido. "
              "Falso positivo: oferecer desconto a quem ficaria de qualquer jeito. "
              "Uso indevido: negar atendimento a quem tem 'risco alto'.",
}
META_RECALL, META_PRECISAO = 0.70, 0.50

for chave, valor in canvas.items():
    print(f"- {chave}: {valor}")

# %% [markdown]
# ---
# ## Etapa 2 · Coleta e exploração dos dados
#
# **Fonte:** base **fictícia**, gerada por código (semente 42). Licença: uso didático livre.
# A função abaixo cria a base; ela também injeta, de propósito, problemas comuns de
# qualidade (ausentes, valores impossíveis, extremos e linhas repetidas) para você
# praticar a limpeza. Se o CSV já estiver na pasta, ele é lido em vez de gerado.

# %%
def gerar_dados_ficticios(n=1000, seed=SEED):
    """Gera a base fictícia de clientes de um provedor de internet (Manaus)."""
    rng = np.random.default_rng(seed)
    zona = rng.choice(["Centro-Sul", "Norte", "Leste", "Oeste", "Sul"], n,
                      p=[.22, .28, .18, .20, .12])
    plano = rng.choice(["Básico", "Intermediário", "Premium"], n, p=[.45, .35, .20])
    contrato = rng.choice(["Mensal", "Anual"], n, p=[.62, .38])
    pagto = rng.choice(["Boleto", "Cartão", "Pix", "Débito automático"], n,
                       p=[.30, .25, .30, .15])
    idade = np.clip(rng.normal(39, 13, n), 18, 80).round().astype(int)
    tempo = np.clip(rng.gamma(2.0, 12.0, n), 1, 72).round().astype(int)
    preco = {"Básico": 79.9, "Intermediário": 119.9, "Premium": 199.9}
    mens = np.array([preco[p] for p in plano]) + rng.choice([0, 0, 0, 10, -10], n)
    fator = np.where(plano == "Premium", 1.5, np.where(plano == "Intermediário", 1.15, 1.0))
    consumo = rng.lognormal(5.0, 0.55, n) * fator
    chamados = rng.poisson(0.8 + 0.8 * (zona == "Norte") + 0.3 * (plano == "Básico"), n)
    atrasos = np.clip(rng.poisson(0.35 + 0.5 * (pagto == "Boleto"), n), 0, 6)
    nota = np.clip(np.round(8.0 - 0.55 * chamados - 0.35 * atrasos + rng.normal(0, 1.4, n)), 1, 10)

    # A chance de cancelar depende destas variáveis (relação criada por nós)
    z = (-3.4 + 1.6 * (1.7 * (contrato == "Mensal") - 0.05 * tempo + 0.55 * chamados
                       + 0.70 * atrasos - 0.50 * (nota - 7) + 0.004 * (mens - 120)
                       + 0.45 * (plano == "Premium") * (chamados >= 2)
                       - 0.36 * (pagto == "Débito automático"))
         + rng.normal(0, 0.4, n))
    cancelou = (rng.random(n) < 1 / (1 + np.exp(-z))).astype(int)

    df = pd.DataFrame({
        "id_cliente": [f"CLI{i:04d}" for i in range(1, n + 1)],
        "idade": idade, "zona": zona, "plano": plano, "contrato": contrato,
        "forma_pagamento": pagto, "tempo_cliente_meses": tempo,
        "mensalidade_reais": mens.round(2), "consumo_gb": consumo.round(1),
        "chamados_suporte_6m": chamados, "atrasos_pagamento_12m": atrasos,
        "nota_satisfacao": nota, "cancelou": cancelou})

    # --- problemas de qualidade injetados de propósito ---
    df["nota_satisfacao"] = df["nota_satisfacao"].astype(float)
    df.loc[rng.choice(n, int(0.07 * n), replace=False), "nota_satisfacao"] = np.nan   # ausentes
    df.loc[rng.choice(n, int(0.02 * n), replace=False), "forma_pagamento"] = np.nan   # ausentes
    df.loc[rng.choice(n, 4, replace=False), "idade"] = [0, 150, 999, 230]             # impossíveis
    df.loc[rng.choice(n, 3, replace=False), "consumo_gb"] = [5200.0, 7800.0, 9999.0]  # extremos
    repetidas = df.sample(12, random_state=seed)                                      # duplicadas
    return pd.concat([df, repetidas], ignore_index=True)


if ARQ_CSV.exists():
    df_bruto = pd.read_csv(ARQ_CSV)
    print(f"CSV lido: {ARQ_CSV.name}")
else:
    df_bruto = gerar_dados_ficticios()
    df_bruto.to_csv(ARQ_CSV, index=False, encoding="utf-8")
    print(f"CSV gerado e salvo: {ARQ_CSV.name}")

print("Formato (linhas, colunas):", df_bruto.shape)
display(df_bruto.head())

# %%
# Dicionário de dados: o que significa cada coluna
dicionario = pd.DataFrame([
    ("id_cliente", "texto", "Código fictício do cliente (identificador; NÃO entra no modelo)"),
    ("idade", "inteiro (anos)", "Idade do titular; esperado entre 18 e 100"),
    ("zona", "categoria", "Zona da cidade: Centro-Sul, Norte, Leste, Oeste, Sul"),
    ("plano", "categoria", "Básico, Intermediário ou Premium"),
    ("contrato", "categoria", "Mensal (sem fidelidade) ou Anual (com fidelidade)"),
    ("forma_pagamento", "categoria", "Boleto, Cartão, Pix ou Débito automático"),
    ("tempo_cliente_meses", "inteiro (meses)", "Há quanto tempo é cliente"),
    ("mensalidade_reais", "decimal (R$)", "Valor mensal do plano"),
    ("consumo_gb", "decimal (GB)", "Consumo mensal médio de dados"),
    ("chamados_suporte_6m", "inteiro", "Chamados abertos no suporte nos últimos 6 meses"),
    ("atrasos_pagamento_12m", "inteiro", "Faturas pagas com atraso nos últimos 12 meses"),
    ("nota_satisfacao", "decimal (1 a 10)", "Nota da última pesquisa de satisfação (pode faltar)"),
    ("cancelou", "0 ou 1", "ALVO: 1 = cancelou o serviço; 0 = continua cliente"),
], columns=["coluna", "tipo", "significado"])
dicionario.to_csv(SAIDA / "dicionario_de_dados.csv", index=False)
display(dicionario)

# %%
# Qualidade dos dados: ausentes, duplicadas, valores impossíveis e extremos
print("Linhas duplicadas (mesmo id_cliente):", int(df_bruto.duplicated("id_cliente").sum()))
print("\nValores ausentes por coluna:")
print(df_bruto.isna().sum()[lambda s: s > 0].to_string())
print("\nIdades fora de 16 a 100 anos:", sorted(df_bruto.loc[~df_bruto["idade"].between(16, 100), "idade"]))
q1, q3 = df_bruto["consumo_gb"].quantile([.25, .75])
lim_sup = q3 + 1.5 * (q3 - q1)
print(f"Consumo acima do limite do boxplot ({lim_sup:.0f} GB):",
      int((df_bruto["consumo_gb"] > lim_sup).sum()), "clientes")
print("\nResumo estatístico (colunas numéricas):")
display(df_bruto.describe().T.round(2))

# %%
# Exploração (EDA): o que os dados mostram sobre quem cancela?
base = df_bruto.drop_duplicates("id_cliente")
taxa = base["cancelou"].mean()
print(f"Taxa de cancelamento: {taxa:.1%} ({int(base['cancelou'].sum())} de {len(base)} clientes)")
print(f"Baseline (prever sempre 'não cancelou') acerta {1 - taxa:.1%} e detecta 0 cancelamentos.")

fig, ax = plt.subplots(2, 2, figsize=(11, 7.5))
t_contrato = base.groupby("contrato")["cancelou"].mean().mul(100)
ax[0, 0].bar(t_contrato.index, t_contrato.values, color=[AZUL, LARANJA])
ax[0, 0].set_title("Quem tem contrato mensal cancela mais", loc="left", fontsize=11, fontweight="bold")
ax[0, 0].set_ylabel("Cancelamento (%)")
for i, v in enumerate(t_contrato.values):
    ax[0, 0].text(i, v + 0.5, f"{v:.1f}%".replace(".", ","), ha="center")

t_cham = base.groupby(base["chamados_suporte_6m"].clip(upper=4))["cancelou"].mean().mul(100)
ax[0, 1].plot(t_cham.index, t_cham.values, marker="o", color=AZUL)
ax[0, 1].set_title("Mais chamados no suporte, mais cancelamentos", loc="left", fontsize=11, fontweight="bold")
ax[0, 1].set_xticks(t_cham.index)
ax[0, 1].set_xlabel("Chamados em 6 meses (4 = 4 ou mais)")
ax[0, 1].set_ylabel("Cancelamento (%)")

ax[1, 0].hist(np.log10(base["consumo_gb"]), bins=30, color=AZUL, alpha=.85)
ax[1, 0].set_title("Consumo é assimétrico, com extremos", loc="left", fontsize=11, fontweight="bold")
ax[1, 0].set_xlabel("log10 do consumo (GB)")
ax[1, 0].set_ylabel("Clientes")

dados_box = [base.loc[base["cancelou"] == k, "tempo_cliente_meses"] for k in (0, 1)]
ax[1, 1].boxplot(dados_box, patch_artist=True,
                 boxprops=dict(facecolor="#CFE0F2"), medianprops=dict(color=LARANJA))
ax[1, 1].set_xticks([1, 2])
ax[1, 1].set_xticklabels(["Continuou", "Cancelou"])
ax[1, 1].set_title("Quem cancela tem menos tempo de casa", loc="left", fontsize=11, fontweight="bold")
ax[1, 1].set_ylabel("Tempo de cliente (meses)")
plt.tight_layout()
plt.savefig(SAIDA / "01_exploracao.png", bbox_inches="tight")
plt.show()

# %% [markdown]
# **LGPD (Lei 13.709/2018) neste caso:** a base é fictícia e não tem nome, CPF,
# endereço ou telefone; o `id_cliente` também é inventado. Em um caso **real**, esta
# análise seria obrigatória: *quais dados pessoais existem? qual a finalidade? há base
# legal? quem acessa?* Prefira dados anonimizados e use só o que o projeto precisa
# (princípio da minimização).

# %% [markdown]
# ---
# ## Etapa 3 · Pré-processamento
#
# Regras desta etapa:
# 1. Limpezas **fixas** (duplicadas, valores impossíveis) podem ser feitas antes da divisão.
# 2. A **divisão treino/teste vem antes** de qualquer cálculo aprendido dos dados
#    (mediana, média, limites de extremos). Assim, o teste não "vaza" para o treino.
# 3. Tudo o que é aprendido fica dentro de um **`Pipeline`**, ajustado só no treino.

# %%
# 3.1 Limpezas fixas e diário de transformações
diario = []
df = df_bruto.copy()

antes = len(df)
df = df.drop_duplicates("id_cliente", keep="first")
diario.append(("Linhas duplicadas", f"Removidas {antes - len(df)} linhas repetidas (mesmo id_cliente)",
               "Duplicata infla o peso de um mesmo cliente"))

invalidas = ~df["idade"].between(16, 100)
df.loc[invalidas, "idade"] = np.nan
diario.append(("Idade impossível", f"{int(invalidas.sum())} valores fora de 16-100 viraram ausentes",
               "Erro de digitação; o imputador resolve depois"))

diario.append(("Ausentes", "Numéricas: mediana; categóricas: moda (aprendidas só no treino)",
               "Evitar descartar linhas e evitar vazamento"))
diario.append(("Extremos de consumo", "Limitados por regra do boxplot (1,5 x IQR), limites aprendidos só no treino",
               "Poucos valores absurdos distorcem a escala"))
diario.append(("Escala", "Padronização (média 0 e desvio 1) das numéricas",
               "Necessária para regressão logística; inofensiva para árvores"))
diario.append(("Categorias", "One-hot encoding (categoria nova no futuro é ignorada)",
               "Modelos precisam de números"))
diario.append(("Identificador", "id_cliente fica de fora das variáveis do modelo",
               "Não tem valor preditivo; evita memorização"))

diario = pd.DataFrame(diario, columns=["problema", "tratamento", "justificativa"])
diario.to_csv(SAIDA / "diario_de_transformacoes.csv", index=False)
print("Linhas após a limpeza fixa:", len(df))
display(diario)

# %%
# 3.2 Divisão treino/teste ESTRATIFICADA (mantém a mesma taxa de cancelamento)
ALVO = "cancelou"
NUM = ["idade", "tempo_cliente_meses", "mensalidade_reais", "consumo_gb",
       "chamados_suporte_6m", "atrasos_pagamento_12m", "nota_satisfacao"]
CAT = ["zona", "plano", "contrato", "forma_pagamento"]

X = df[NUM + CAT]
y = df[ALVO]
X_treino, X_teste, y_treino, y_teste = train_test_split(
    X, y, test_size=0.20, stratify=y, random_state=SEED)

print(f"Treino: {len(X_treino)} clientes ({y_treino.mean():.1%} cancelaram)")
print(f"Teste : {len(X_teste)} clientes ({y_teste.mean():.1%} cancelaram)  <- só será usado no final")


# %%
# 3.3 Transformador próprio: limita extremos com limites aprendidos no TREINO
class LimitaExtremos(BaseEstimator, TransformerMixin):
    """Winsorização pela regra do boxplot: [Q1 - k*IQR, Q3 + k*IQR]."""

    def __init__(self, k=1.5):
        self.k = k

    def fit(self, X, y=None):
        X = np.asarray(X, dtype=float)
        q1, q3 = np.nanpercentile(X, [25, 75], axis=0)
        self.inf_, self.sup_ = q1 - self.k * (q3 - q1), q3 + self.k * (q3 - q1)
        self.n_features_in_ = X.shape[1]
        return self

    def transform(self, X):
        return np.clip(np.asarray(X, dtype=float), self.inf_, self.sup_)

    def get_feature_names_out(self, input_features=None):
        return np.asarray(input_features, dtype=object)


prep_num = Pipeline([("imputador", SimpleImputer(strategy="median")),
                     ("extremos", LimitaExtremos(k=1.5)),
                     ("escala", StandardScaler())])
prep_cat = Pipeline([("imputador", SimpleImputer(strategy="most_frequent")),
                     ("codificador", OneHotEncoder(handle_unknown="ignore", sparse_output=False))])
preprocessador = ColumnTransformer([("num", prep_num, NUM), ("cat", prep_cat, CAT)])

# Ajuste SOMENTE no treino: veja o que foi "aprendido"
prep_demo = clone(preprocessador).fit(X_treino)
aprendido = pd.DataFrame({
    "mediana_treino": prep_demo.named_transformers_["num"]["imputador"].statistics_,
    "limite_inferior": prep_demo.named_transformers_["num"]["extremos"].inf_,
    "limite_superior": prep_demo.named_transformers_["num"]["extremos"].sup_,
}, index=NUM).round(2)
print("Estatísticas aprendidas só com o treino (o teste não participou):")
print(aprendido)
print("\nCategorias codificadas:", list(prep_demo.get_feature_names_out())[len(NUM):])

# %% [markdown]
# ---
# ## Etapa 4 · Modelagem
#
# Comparamos **o baseline** e alguns modelos por **validação cruzada estratificada de
# 5 dobras, usando só o treino**. A métrica principal é o **F1 da classe "cancelou"**
# (equilibra recall e precisão); acompanhamos também recall, precisão e AUC.
# O **teste fica guardado** para a Etapa 5.

# %%
cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=SEED)
metricas = {"f1": "f1", "recall": "recall", "precisao": "precision", "auc": "roc_auc"}


def montar(modelo):
    """Pré-processador + modelo no mesmo Pipeline (evita vazamento na validação)."""
    return Pipeline([("prep", clone(preprocessador)), ("modelo", modelo)])


candidatos = [
    ("Baseline (sempre 'não cancelou')", "strategy=most_frequent", DummyClassifier(strategy="most_frequent")),
    ("Regressão Logística", "C=1,0", LogisticRegression(max_iter=1000, random_state=SEED)),
    ("Regressão Logística balanceada", "class_weight=balanced",
     LogisticRegression(max_iter=1000, class_weight="balanced", random_state=SEED)),
    ("Árvore de Decisão", "max_depth=4", DecisionTreeClassifier(max_depth=4, random_state=SEED)),
    ("Random Forest", "n_estimators=200",
     RandomForestClassifier(n_estimators=200, random_state=SEED, n_jobs=-1)),
]

linhas, pipelines = [], {}
for nome, params, modelo in candidatos:
    pipe = montar(modelo)
    r = cross_validate(pipe, X_treino, y_treino, cv=cv, scoring=metricas)
    pipelines[nome] = pipe
    linhas.append({"modelo": nome, "hiperparametros": params,
                   **{f"{m}_media": r[f"test_{m}"].mean() for m in metricas},
                   **{f"{m}_desvio": r[f"test_{m}"].std() for m in metricas}})

tabela = pd.DataFrame(linhas)
cols = ["modelo", "hiperparametros", "f1_media", "f1_desvio", "recall_media", "precisao_media", "auc_media"]
display(tabela[cols].round(3))

# %%
# 4.2 Ajuste de hiperparâmetros da Random Forest (busca em grade, só no treino)
grade = {"modelo__max_depth": [4, 6, None], "modelo__min_samples_leaf": [1, 5, 10]}
busca = GridSearchCV(montar(RandomForestClassifier(n_estimators=200, random_state=SEED, n_jobs=-1)),
                     grade, cv=cv, scoring="f1", refit=True)
busca.fit(X_treino, y_treino)
i = busca.best_index_
print(f"{len(busca.cv_results_['params'])} combinações testadas. Melhor: {busca.best_params_}")
print(f"F1 da Random Forest: antes {tabela.loc[tabela['modelo'] == 'Random Forest', 'f1_media'].iloc[0]:.3f}"
      f" -> depois {busca.best_score_:.3f}")
if abs(busca.best_score_ - tabela.loc[tabela["modelo"] == "Random Forest", "f1_media"].iloc[0]) < 1e-9:
    print("O ajuste não melhorou: os valores padrão já eram os melhores da grade (resultado também é informação).")

r = cross_validate(busca.best_estimator_, X_treino, y_treino, cv=cv, scoring=metricas)
nome_rf = "Random Forest ajustada"
pipelines[nome_rf] = busca.best_estimator_
tabela = pd.concat([tabela, pd.DataFrame([{
    "modelo": nome_rf, "hiperparametros": str(busca.best_params_).replace("modelo__", ""),
    **{f"{m}_media": r[f"test_{m}"].mean() for m in metricas},
    **{f"{m}_desvio": r[f"test_{m}"].std() for m in metricas}}])], ignore_index=True)

tabela.insert(0, "id", range(1, len(tabela) + 1))
tabela.insert(1, "data", date.today().isoformat())
tabela.to_csv(SAIDA / "tabela_de_experimentos.csv", index=False)
print("\nTabela de experimentos (validação cruzada no treino):")
display(tabela[["id", "modelo", "hiperparametros", "f1_media", "f1_desvio", "recall_media",
                "precisao_media", "auc_media"]].round(3))

# %%
# 4.3 Escolha do modelo final: maior F1 médio entre os modelos (exceto o baseline)
reais = tabela[~tabela["modelo"].str.startswith("Baseline")]
escolhido = reais.sort_values("f1_media", ascending=False).iloc[0]
modelo_final = pipelines[escolhido["modelo"]]
print(f"Modelo escolhido: {escolhido['modelo']}  (F1 CV = {escolhido['f1_media']:.3f} "
      f"± {escolhido['f1_desvio']:.3f})")

segundo = reais.sort_values("f1_media", ascending=False).iloc[1]
if escolhido["f1_media"] - segundo["f1_media"] < escolhido["f1_desvio"]:
    print(f"Atenção: a diferença para '{segundo['modelo']}' é menor que o desvio da validação "
          "cruzada. Na prática, os dois empatam; prefira o mais simples e interpretável.")

# %%
# 4.4 Limiar de decisão escolhido por VALIDAÇÃO CRUZADA no treino (não no teste)
proba_cv = cross_val_predict(modelo_final, X_treino, y_treino, cv=cv, method="predict_proba")[:, 1]
tab_lim = []
for lim in np.round(np.arange(0.10, 0.80, 0.05), 2):
    p = (proba_cv >= lim).astype(int)
    tab_lim.append({"limiar": lim, "recall": recall_score(y_treino, p),
                    "precisao": precision_score(y_treino, p, zero_division=0)})
tab_lim = pd.DataFrame(tab_lim)
ok = tab_lim[tab_lim["recall"] >= META_RECALL]
LIMIAR = float(ok["limiar"].max()) if len(ok) else 0.50   # maior limiar que ainda cumpre o recall
print(f"Limiar escolhido na validação cruzada: {LIMIAR:.2f}")
display(tab_lim.round(3).iloc[::2])

# %% [markdown]
# ---
# ## Etapa 5 · Avaliação
#
# Agora, **uma única vez**, usamos o conjunto de **teste**, que o modelo nunca viu.
# Comparamos o resultado com o **critério de sucesso** definido na Etapa 1 e dizemos a
# verdade, mesmo que a meta não tenha sido atingida.

# %%
modelo_final.fit(X_treino, y_treino)                 # ajuste final com todo o treino
proba_teste = modelo_final.predict_proba(X_teste)[:, 1]
pred_teste = (proba_teste >= LIMIAR).astype(int)

rec = recall_score(y_teste, pred_teste)
prec = precision_score(y_teste, pred_teste, zero_division=0)
f1 = f1_score(y_teste, pred_teste)
acc = accuracy_score(y_teste, pred_teste)
auc = roc_auc_score(y_teste, proba_teste)
acc_base = 1 - y_teste.mean()
vn, fp, fn, vp = confusion_matrix(y_teste, pred_teste).ravel()
n_pos = int(y_teste.sum())

print(f"Modelo: {escolhido['modelo']}  ·  limiar {LIMIAR:.2f}  ·  teste com {len(y_teste)} clientes ({n_pos} cancelamentos)")
print(f"Recall   : {rec:.3f}   (meta >= {META_RECALL:.2f})  ->  {'ATINGIU' if rec >= META_RECALL else 'NÃO atingiu'}")
print(f"Precisão : {prec:.3f}   (meta >= {META_PRECISAO:.2f})  ->  {'ATINGIU' if prec >= META_PRECISAO else 'NÃO atingiu'}")
print(f"F1 {f1:.3f} · acurácia {acc:.3f} (baseline {acc_base:.3f}) · AUC {auc:.3f}")
print(f"\nMatriz: achou {vp} de {n_pos} cancelamentos, deixou passar {fn}, {fp} alarmes falsos, {vn} acertos entre os que ficaram.")
print(f"Com só {n_pos} cancelamentos no teste, UM caso muda o recall em {100 / n_pos:.1f} pontos percentuais.")
print("\n", classification_report(y_teste, pred_teste, target_names=["continuou", "cancelou"], digits=3))

# %%
# Gráficos da avaliação: matriz de confusão e curva ROC
fig, ax = plt.subplots(1, 2, figsize=(11, 4.4))
ConfusionMatrixDisplay.from_predictions(
    y_teste, pred_teste, display_labels=["continuou", "cancelou"], cmap="Blues", ax=ax[0], colorbar=False)
ax[0].set_title(f"Matriz de confusão no teste (limiar {LIMIAR:.2f})".replace(".", ","),
                loc="left", fontsize=11, fontweight="bold")
ax[0].set_xlabel("O que o modelo previu")
ax[0].set_ylabel("O que aconteceu")
fpr, tpr, _ = roc_curve(y_teste, proba_teste)
ax[1].plot(fpr, tpr, color=AZUL, lw=2, label=f"{escolhido['modelo']} (AUC = {auc:.2f})".replace(".", ","))
ax[1].plot([0, 1], [0, 1], ls="--", color=CINZA, label="Palpite aleatório")
ax[1].set_xlabel("Taxa de alarmes falsos")
ax[1].set_ylabel("Taxa de cancelamentos encontrados")
ax[1].legend(loc="lower right")
ax[1].set_title("Curva ROC no teste", loc="left", fontsize=11, fontweight="bold")
plt.tight_layout()
plt.savefig(SAIDA / "02_avaliacao.png", bbox_inches="tight")
plt.show()

# %%
# Interpretação: importância por permutação (queda do AUC ao embaralhar cada coluna, no teste)
perm = permutation_importance(modelo_final, X_teste, y_teste, scoring="roc_auc",
                              n_repeats=10, random_state=SEED)
imp = pd.Series(perm.importances_mean, index=X_teste.columns).sort_values()
desvio = pd.Series(perm.importances_std, index=X_teste.columns)[imp.index]

fig, ax = plt.subplots(figsize=(8, 4.6))
ax.barh(imp.index, imp.values, xerr=desvio.values, color=AZUL, alpha=.9, ecolor=CINZA)
ax.set_xlabel("Queda do AUC ao embaralhar a coluna")
ax.set_title("O que mais pesa na previsão (importância por permutação)", loc="left",
             fontsize=11, fontweight="bold")
plt.tight_layout()
plt.savefig(SAIDA / "03_importancia.png", bbox_inches="tight")
plt.show()
top3 = list(imp.sort_values(ascending=False).index[:3])
print("Variáveis que mais pesam:", ", ".join(top3))
print("Cuidado: importância mostra o que o MODELO usa; não prova que a variável CAUSA o cancelamento.")

# %%
# Análise de erros: quem o modelo deixou passar (falsos negativos)?
teste_df = X_teste.copy()
teste_df["real"], teste_df["previsto"], teste_df["prob_cancelar"] = y_teste.values, pred_teste, proba_teste.round(3)
fn_df = teste_df[(teste_df["real"] == 1) & (teste_df["previsto"] == 0)]
vp_df = teste_df[(teste_df["real"] == 1) & (teste_df["previsto"] == 1)]
cmp_cols = ["tempo_cliente_meses", "chamados_suporte_6m", "atrasos_pagamento_12m", "nota_satisfacao"]
comparacao = pd.DataFrame({"deixados_passar (FN)": fn_df[cmp_cols].mean(),
                           "achados (VP)": vp_df[cmp_cols].mean()}).round(2)
print(f"{len(fn_df)} cancelamentos passaram. Perfil médio comparado aos {len(vp_df)} que o modelo achou:")
print(comparacao)
print("\nContrato dos que passaram:", fn_df["contrato"].value_counts().to_dict())
print("\nExemplos de falsos negativos:")
display(fn_df.sort_values("prob_cancelar").head(5))

# %% [markdown]
# ---
# ## Etapa 6 · Comunicação
#
# Um bom resultado só ajuda se as pessoas certas o **entendem** e sabem **até onde ele
# vale**. Geramos abaixo um resumo de até 5 linhas para o **público não técnico**, com os
# números reais desta execução, e salvamos os arquivos do projeto.

# %%
atingiu = rec >= META_RECALL and prec >= META_PRECISAO
resumo = [
    f"Criamos um modelo que indica quais clientes têm maior chance de cancelar o serviço (dados fictícios).",
    f"Ele ajuda a decidir para quem a equipe de retenção deve ligar primeiro; não decide sozinho.",
    f"No teste, o modelo encontrou {vp} dos {n_pos} cancelamentos ({fn} passaram) e fez {fp} alarmes falsos.",
    (f"Atingimos a meta definida (achar pelo menos {META_RECALL:.0%} dos cancelamentos, com precisão mínima de {META_PRECISAO:.0%})."
     if atingiu else
     f"Não atingimos toda a meta (achar pelo menos {META_RECALL:.0%} dos cancelamentos, com precisão mínima de {META_PRECISAO:.0%})."),
    f"Recomendamos usar só como apoio e testar com dados reais mais recentes antes de qualquer uso; "
    f"o teste tem apenas {n_pos} cancelamentos, então os números podem variar.",
]
limites = [
    "Dados fictícios: o desempenho real pode ser bem diferente.",
    f"Teste pequeno: um cancelamento a mais ou a menos muda o recall em {br(100 / n_pos, 1)} pontos.",
    "Importância das variáveis não é causa: não use para afirmar 'por que' alguém cancela.",
    "Risco de uso indevido: não negar atendimento, crédito ou benefícios com base na pontuação de risco.",
    "Os dados envelhecem: monitorar o desempenho e retreinar periodicamente.",
]

texto = ["# Resumo para o público não técnico", ""]
texto += [f"{k}. {linha}" for k, linha in enumerate(resumo, 1)]
texto += ["", "## Limitações e riscos", ""] + [f"- {x}" for x in limites]
texto += ["", "## Números da execução (para a equipe técnica)", "",
          f"- Modelo: {escolhido['modelo']} · limiar {br(LIMIAR, 2)} · semente {SEED}",
          f"- Validação cruzada (treino): F1 {br(escolhido['f1_media'])} ± {br(escolhido['f1_desvio'])}",
          f"- Teste: recall {br(rec)} · precisão {br(prec)} · F1 {br(f1)} · AUC {br(auc)}",
          f"- Matriz no teste: VP {vp} · FN {fn} · FP {fp} · VN {vn}",
          f"- Bibliotecas: scikit-learn {sklearn.__version__} · pandas {pd.__version__} · numpy {np.__version__}"]
(SAIDA / "resumo_para_gestor.md").write_text("\n".join(texto), encoding="utf-8")
joblib.dump(modelo_final, SAIDA / "modelo_final.joblib")

print("\n".join(texto))

# %%
# Reprodutibilidade: como usar o modelo salvo com um cliente novo (fictício)
carregado = joblib.load(SAIDA / "modelo_final.joblib")
novo = pd.DataFrame([{"idade": 34, "tempo_cliente_meses": 8, "mensalidade_reais": 119.9, "consumo_gb": 180.0,
                      "chamados_suporte_6m": 1, "atrasos_pagamento_12m": 0, "nota_satisfacao": 6.0,
                      "zona": "Norte", "plano": "Intermediário", "contrato": "Mensal", "forma_pagamento": "Pix"}])
p_novo = carregado.predict_proba(novo)[0, 1]
print(f"Cliente novo (fictício): probabilidade de cancelar = {p_novo:.1%}  ->  "
      f"{'priorizar contato' if p_novo >= LIMIAR else 'sem prioridade'} (limiar {LIMIAR:.2f})")
print("\nArquivos salvos em:", SAIDA)
for arq in sorted(SAIDA.iterdir()):
    print(" -", arq.name)

# %% [markdown]
# ---
# ## Referências
#
# **Metodologia do ciclo de vida**
# - CHAPMAN, P. et al. **CRISP-DM 1.0: step-by-step data mining guide.** SPSS Inc., 2000.
# - GÉRON, A. **Hands-On Machine Learning with Scikit-Learn, Keras, and TensorFlow.**
#   3. ed. Sebastopol: O'Reilly Media, 2022. (Edição em português: *Mãos à obra:
#   aprendizado de máquina com Scikit-Learn, Keras & TensorFlow*, Alta Books.)
# - HASTIE, T.; TIBSHIRANI, R.; FRIEDMAN, J. **The Elements of Statistical Learning.**
#   2. ed. New York: Springer, 2009.
#
# **Bibliotecas Python**
# - PEDREGOSA, F. et al. Scikit-learn: machine learning in Python. **Journal of Machine
#   Learning Research**, v. 12, p. 2825-2830, 2011.
# - HARRIS, C. R. et al. Array programming with NumPy. **Nature**, v. 585, p. 357-362, 2020.
# - MCKINNEY, W. Data structures for statistical computing in Python. In: **Proceedings of
#   the 9th Python in Science Conference**, 2010. p. 56-61.
# - HUNTER, J. D. Matplotlib: a 2D graphics environment. **Computing in Science &
#   Engineering**, v. 9, n. 3, p. 90-95, 2007.
#
# **Documentação (conferir a versão instalada)**
# - Scikit-learn, *User Guide*: <https://scikit-learn.org/stable/user_guide.html>
# - Scikit-learn, *Pipelines and composite estimators*: <https://scikit-learn.org/stable/modules/compose.html>
# - Scikit-learn, *Cross-validation*: <https://scikit-learn.org/stable/modules/cross_validation.html>
# - Scikit-learn, *Metrics and scoring*: <https://scikit-learn.org/stable/modules/model_evaluation.html>
# - Scikit-learn, *Permutation feature importance*: <https://scikit-learn.org/stable/modules/permutation_importance.html>
# - Google Colaboratory: <https://colab.research.google.com>
#
# **Legislação**
# - BRASIL. **Lei nº 13.709, de 14 de agosto de 2018** (Lei Geral de Proteção de Dados Pessoais, LGPD).
#
# > **Aviso:** os dados deste material são **fictícios**, criados apenas para ensino.
# > Qualquer semelhança com clientes ou empresas reais é coincidência.
