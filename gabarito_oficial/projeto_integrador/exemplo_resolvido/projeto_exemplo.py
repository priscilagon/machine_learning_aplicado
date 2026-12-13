# %% [markdown]
# # PROJETO INTEGRADOR — EXEMPLO RESOLVIDO (gabarito oficial)
# **Uso exclusivo do professor.** Mostra, do início ao fim, o que uma equipe nota 10 entrega nas 10 entregas.
# Problema: apoiar a triagem de exames de mama indicando se uma amostra é **maligna** (base Breast Cancer
# Wisconsin Diagnostic, distribuída com o scikit-learn). Uso didático; não é ferramenta de diagnóstico.
#
# Uso:  python projeto_exemplo.py [pasta_de_saida]     (padrão: ./saida)
# Reaproveita o código de apoio do modelo de projeto (`projeto_integrador/src/projeto_ml`).

# %% 0. Configuração
import json
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parents[2] / "projeto_integrador" / "src"))
from projeto_ml.avaliacao import registrar_experimento, resumo_validacao_cruzada  # noqa: E402
from projeto_ml.config import SEED  # noqa: E402
from projeto_ml.preprocessamento import montar_preprocessador  # noqa: E402

SAIDA = Path(sys.argv[1]) if len(sys.argv) > 1 else AQUI / "saida"
FIG = SAIDA / "figuras"
FIG.mkdir(parents=True, exist_ok=True)
EXPERIMENTOS = SAIDA / "04_tabela_de_experimentos.csv"
EXPERIMENTOS.unlink(missing_ok=True)
RESULTADOS = {}


def salvar(nome):
    plt.tight_layout()
    plt.savefig(FIG / nome, dpi=120)
    plt.close()


# %% 1. Dados e Canvas (entregas 1 e 2)
from sklearn.datasets import load_breast_cancer

bruto = load_breast_cancer(as_frame=True)
df = bruto.frame.copy()
df["maligno"] = 1 - df["target"]          # no scikit-learn, 0 = maligno; invertemos para o positivo ser a classe de interesse
df = df.drop(columns="target")
X = df.drop(columns="maligno")
y = df["maligno"]
print("formato:", df.shape, "| ausentes:", int(df.isna().sum().sum()), "| duplicadas:", int(df.duplicated().sum()))
RESULTADOS["linhas"], RESULTADOS["colunas_features"] = len(df), X.shape[1]
RESULTADOS["malignos"], RESULTADOS["benignos"] = int(y.sum()), int((1 - y).sum())
RESULTADOS["baseline_acuracia_total"] = round(float(1 - y.mean()), 3)

# %% 2. Análise exploratória (entrega 3): estatísticas, qualidade e 4+ gráficos
print(X.describe().T[["mean", "std", "min", "max"]].round(2).head(6))
correl = X.corr()
pares_altos = int(((correl.abs() > 0.9).sum().sum() - X.shape[1]) / 2)
RESULTADOS["pares_correlacao_acima_0_9"] = pares_altos

plt.figure(figsize=(4.5, 3.5))
y.map({0: "benigno", 1: "maligno"}).value_counts().plot.bar(color=["#4c72b0", "#dd8452"])
plt.title("Distribuição da classe (569 exames)"); plt.ylabel("exames"); plt.xticks(rotation=0)
salvar("01_distribuicao_alvo.png")

fig, eixos = plt.subplots(1, 3, figsize=(10, 3.4))
for eixo, col in zip(eixos, ["worst perimeter", "mean concave points", "mean texture"]):
    eixo.boxplot([X.loc[y == 0, col], X.loc[y == 1, col]])
    eixo.set_xticklabels(["benigno", "maligno"])
    eixo.set_title(col)
salvar("02_boxplots_por_classe.png")

plt.figure(figsize=(5.5, 4.5))
top = X.corrwith(y).abs().sort_values(ascending=False).head(10).index
plt.imshow(X[top].corr(), cmap="coolwarm", vmin=-1, vmax=1)
plt.xticks(range(10), top, rotation=90, fontsize=7); plt.yticks(range(10), top, fontsize=7)
plt.colorbar(label="correlação"); plt.title("Correlação entre as 10 variáveis mais ligadas ao alvo")
salvar("03_correlacao_top10.png")

plt.figure(figsize=(5, 3.5))
plt.hist([X.loc[y == 0, "mean radius"], X.loc[y == 1, "mean radius"]], bins=20,
         label=["benigno", "maligno"], color=["#4c72b0", "#dd8452"])
plt.legend(); plt.xlabel("mean radius"); plt.title("Distribuição do raio médio por classe")
salvar("04_histograma_raio.png")

# %% 3. Divisão e pré-processamento sem vazamento (entrega 4)
from sklearn.model_selection import train_test_split

X_treino, X_teste, y_treino, y_teste = train_test_split(X, y, test_size=0.2, stratify=y, random_state=SEED)
RESULTADOS["treino"], RESULTADOS["teste"] = len(X_treino), len(X_teste)
RESULTADOS["malignos_no_teste"] = int(y_teste.sum())
NUM = list(X.columns)
prep = lambda: montar_preprocessador(NUM, [])          # imputa (mediana) e padroniza, dentro do Pipeline  # noqa: E731

# %% 4. Baseline e comparação de modelos (entrega 5) + validação cruzada (entrega 6)
from sklearn.dummy import DummyClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.svm import SVC

candidatos = {
    "Baseline (classe majoritária)": ("strategy=most_frequent", DummyClassifier(strategy="most_frequent")),
    "Regressão Logística": ("max_iter=1000", LogisticRegression(max_iter=1000)),
    "Random Forest": ("n_estimators=200", RandomForestClassifier(n_estimators=200, random_state=SEED)),
    "SVC RBF": ("C=1", SVC(kernel="rbf", C=1, probability=True, random_state=SEED)),
}
cv_tabela = {}
for nome, (hp, clf) in candidatos.items():
    pipe = Pipeline([("prep", prep()), ("clf", clf)])
    cv = resumo_validacao_cruzada(pipe, X_treino, y_treino, scoring="f1")
    cv_tabela[nome] = cv
    registrar_experimento(nome, hp, "F1 (classe maligno)", cv["media"], cv["desvio"],
                          observacoes="comparação inicial, mesma divisão e métrica", responsavel="equipe",
                          caminho=EXPERIMENTOS)
    print(f"{nome:32s} F1 cv = {cv['media']:.3f} ± {cv['desvio']:.3f}")
RESULTADOS["cv_inicial"] = {k: {"media": round(v["media"], 3), "desvio": round(v["desvio"], 3)} for k, v in cv_tabela.items()}

# %% 5. Overfitting e ajuste de hiperparâmetros (entrega 7)
from sklearn.model_selection import GridSearchCV, StratifiedKFold
from sklearn.tree import DecisionTreeClassifier

profundidades = list(range(1, 11))
tr, va = [], []
for d in profundidades:
    arvore = Pipeline([("prep", prep()), ("clf", DecisionTreeClassifier(max_depth=d, random_state=SEED))])
    tr.append(arvore.fit(X_treino, y_treino).score(X_treino, y_treino))
    va.append(resumo_validacao_cruzada(arvore, X_treino, y_treino, scoring="accuracy")["media"])
plt.figure(figsize=(5.5, 3.6))
plt.plot(profundidades, tr, "o-", label="treino"); plt.plot(profundidades, va, "s-", label="validação cruzada")
plt.xlabel("max_depth da árvore"); plt.ylabel("acurácia"); plt.legend(); plt.title("Diagnóstico de overfitting")
salvar("05_curva_profundidade.png")
RESULTADOS["arvore_treino_prof10"], RESULTADOS["arvore_cv_prof10"] = round(tr[-1], 3), round(va[-1], 3)

grade = {"clf__n_estimators": [100, 300], "clf__max_depth": [3, 5, None], "clf__min_samples_leaf": [1, 3]}
busca = GridSearchCV(Pipeline([("prep", prep()), ("clf", RandomForestClassifier(random_state=SEED))]), grade,
                     scoring="f1", cv=StratifiedKFold(5, shuffle=True, random_state=SEED))
busca.fit(X_treino, y_treino)
rf_ajustada = busca.best_estimator_
melhor = busca.best_index_
RESULTADOS["rf_melhores_parametros"] = {k.replace("clf__", ""): v for k, v in busca.best_params_.items()}
RESULTADOS["rf_cv_antes"] = round(cv_tabela["Random Forest"]["media"], 3)
RESULTADOS["rf_cv_depois"] = round(float(busca.cv_results_["mean_test_score"][melhor]), 3)
registrar_experimento("Random Forest ajustada", json.dumps(RESULTADOS["rf_melhores_parametros"]), "F1 (classe maligno)",
                      float(busca.cv_results_["mean_test_score"][melhor]), float(busca.cv_results_["std_test_score"][melhor]),
                      observacoes="GridSearchCV 12 combinações, 5-fold, só no treino", responsavel="equipe",
                      caminho=EXPERIMENTOS)

# %% 6. Escolha do modelo final e limiar, SÓ com dados de treino (entrega 6)
from sklearn.metrics import (classification_report, confusion_matrix, f1_score, precision_score, recall_score)
from sklearn.model_selection import cross_val_predict

RESULTADOS["modelo_final"] = "Regressão Logística"   # simples, interpretável, F1 de validação no nível dos melhores
final = Pipeline([("prep", prep()), ("clf", LogisticRegression(max_iter=1000))])
proba_cv = cross_val_predict(final, X_treino, y_treino, cv=StratifiedKFold(5, shuffle=True, random_state=SEED),
                             method="predict_proba")[:, 1]
limiar = 0.5
for t in np.arange(0.5, 0.04, -0.05):        # maior limiar que ainda cumpre recall >= 0,95 na validação
    if recall_score(y_treino, proba_cv >= t) >= 0.95:
        limiar = round(float(t), 2); break
RESULTADOS["limiar_escolhido_em_validacao"] = limiar
RESULTADOS["cv_recall_no_limiar"] = round(float(recall_score(y_treino, proba_cv >= limiar)), 3)
RESULTADOS["cv_precisao_no_limiar"] = round(float(precision_score(y_treino, proba_cv >= limiar)), 3)

# %% 7. Teste usado uma única vez (entregas 6, 7 e 8)
final.fit(X_treino, y_treino)
proba_teste = final.predict_proba(X_teste)[:, 1]
previsto = (proba_teste >= limiar).astype(int)
vn, fp, fn, vp = confusion_matrix(y_teste, previsto).ravel()
RESULTADOS["teste_modelo_final"] = {
    "limiar": limiar, "acuracia": round(float((previsto == y_teste).mean()), 3),
    "precisao": round(float(precision_score(y_teste, previsto)), 3), "recall": round(float(recall_score(y_teste, previsto)), 3),
    "f1": round(float(f1_score(y_teste, previsto)), 3), "VN": int(vn), "FP": int(fp), "FN": int(fn), "VP": int(vp)}
base = DummyClassifier(strategy="most_frequent").fit(X_treino, y_treino)
RESULTADOS["teste_baseline_acuracia"] = round(float(base.score(X_teste, y_teste)), 3)
print(classification_report(y_teste, previsto, target_names=["benigno", "maligno"], digits=3))
registrar_experimento("Regressão Logística (final)", f"max_iter=1000; limiar={limiar}", "recall (classe maligno)",
                      RESULTADOS["cv_recall_no_limiar"], 0.0, teste=RESULTADOS["teste_modelo_final"]["recall"],
                      observacoes="limiar escolhido por validação cruzada; teste usado uma vez", responsavel="equipe",
                      caminho=EXPERIMENTOS)

plt.figure(figsize=(3.8, 3.4))
plt.imshow([[vn, fp], [fn, vp]], cmap="Blues")
for (i, j), v in np.ndenumerate([[vn, fp], [fn, vp]]):
    plt.text(j, i, v, ha="center", va="center", fontsize=14)
plt.xticks([0, 1], ["prev. benigno", "prev. maligno"], fontsize=8); plt.yticks([0, 1], ["real benigno", "real maligno"], fontsize=8)
plt.title(f"Matriz de confusão no teste (limiar {limiar})", fontsize=9)
salvar("06_matriz_confusao.png")

# %% 8. Interpretação e análise de erros (entrega 8)
coef = pd.Series(final[-1].coef_[0], index=NUM).abs().sort_values(ascending=False)
RESULTADOS["coef_top5"] = [c for c in coef.head(5).index]
plt.figure(figsize=(6, 3.6))
coef.head(10)[::-1].plot.barh(color="#4c72b0"); plt.xlabel("|coeficiente| (variáveis padronizadas)")
plt.title("10 variáveis de maior peso na regressão logística")
salvar("07_importancia_coeficientes.png")
erros = X_teste[(previsto != y_teste.to_numpy())]
RESULTADOS["erros_teste"] = {"falsos_negativos": int(fn), "falsos_positivos": int(fp)}
if len(erros):
    RESULTADOS["erros_indices"] = [int(i) for i in erros.index]
    RESULTADOS["fn_media_worst_perimeter"] = round(float(X_teste.loc[(previsto == 0) & (y_teste == 1), "worst perimeter"].mean()), 1) if fn else None
    RESULTADOS["media_worst_perimeter_malignos"] = round(float(X.loc[y == 1, "worst perimeter"].mean()), 1)
    RESULTADOS["media_worst_perimeter_benignos"] = round(float(X.loc[y == 0, "worst perimeter"].mean()), 1)

# %% 9. Agrupamento com K-Means e PCA (entrega 9) — sem usar o alvo
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
from sklearn.metrics import silhouette_score
from sklearn.preprocessing import StandardScaler

Z = StandardScaler().fit_transform(X)
ks = list(range(2, 9))
inercia, silueta = [], []
for k in ks:
    km = KMeans(n_clusters=k, n_init=10, random_state=SEED).fit(Z)
    inercia.append(km.inertia_); silueta.append(silhouette_score(Z, km.labels_))
fig, (a, b) = plt.subplots(1, 2, figsize=(9, 3.4))
a.plot(ks, inercia, "o-"); a.set_title("Cotovelo (inércia)"); a.set_xlabel("k")
b.plot(ks, silueta, "s-", color="#dd8452"); b.set_title("Silhueta média"); b.set_xlabel("k")
salvar("08_cotovelo_e_silhueta.png")
K = 2
RESULTADOS["silhueta_por_k"] = {int(k): round(float(s), 3) for k, s in zip(ks, silueta)}
km = KMeans(n_clusters=K, n_init=10, random_state=SEED).fit(Z)
pca = PCA(n_components=2, random_state=SEED).fit(Z)
P = pca.transform(Z)
RESULTADOS["pca_variancia_pc1_pc2"] = [round(float(v), 3) for v in pca.explained_variance_ratio_]
plt.figure(figsize=(5.2, 4))
plt.scatter(P[:, 0], P[:, 1], c=km.labels_, cmap="coolwarm", s=12)
plt.xlabel(f"PC1 ({pca.explained_variance_ratio_[0]:.1%})"); plt.ylabel(f"PC2 ({pca.explained_variance_ratio_[1]:.1%})")
plt.title(f"K-Means (k={K}) no plano das 2 primeiras componentes")
salvar("09_pca_clusters.png")
perfil = X.assign(cluster=km.labels_).groupby("cluster")[["mean radius", "mean texture", "mean concave points", "worst perimeter"]].mean().round(2)
tamanho = pd.Series(km.labels_).value_counts().sort_index()
cruz = pd.crosstab(km.labels_, y.map({0: "benigno", 1: "maligno"}))
RESULTADOS["clusters"] = {int(c): {"tamanho": int(tamanho[c]), **perfil.loc[c].to_dict(),
                                   "malignos": int(cruz.loc[c, "maligno"]), "benignos": int(cruz.loc[c, "benigno"])} for c in perfil.index}
print(perfil, cruz, sep="\n")

# %% 10. Resultados salvos
(SAIDA / "resultados.json").write_text(json.dumps(RESULTADOS, ensure_ascii=False, indent=2), encoding="utf8")
print("\nSaída gravada em", SAIDA)
print(json.dumps(RESULTADOS, ensure_ascii=False, indent=2))
