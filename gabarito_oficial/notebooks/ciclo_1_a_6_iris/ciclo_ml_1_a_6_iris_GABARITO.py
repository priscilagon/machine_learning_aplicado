# -*- coding: utf-8 -*-
"""Ciclo de ML, etapas 1 a 6, com a base Iris (CETAM · Machine Learning Aplicado).
GABARITO FINAL em Python: executa o ciclo completo e o quadro de conferência.
Uso:  python ciclo_ml_1_a_6_iris_GABARITO.py   (cria a pasta saida_ciclo_iris/)
No VS Code, cada bloco "# %%" pode ser executado separadamente."""

import matplotlib
matplotlib.use("Agg")      # sem janela de gráficos no terminal (as figuras vão para a pasta de saída)

# %% [markdown]
# # Ciclo de vida de um projeto de Machine Learning: etapas 1 a 6 (base Iris)
#
# **Componente:** Machine Learning Aplicado · CETAM · Técnico em Inteligência Artificial
#
# **Caso de demonstração:** identificar a **espécie de uma flor de íris** (*setosa*, *versicolor* ou *virginica*)
# a partir de quatro medidas em centímetros (comprimento e largura da sépala e da pétala).
# É o mesmo ciclo de seis etapas do caso do provedor de internet, agora com a base **Iris**
# (Fisher, 1936; cópia do repositório UCI): 150 flores, 50 de cada espécie.
#
# **Versão do PROFESSOR, com GABARITO FINAL em Python.** Contém tudo do notebook do estudante, os exercícios **SUA VEZ resolvidos**, as respostas das perguntas de discussão (geradas com os números reais da execução) e o **Quadro de conferência** com testes automáticos (`assert`) no final.
#
# | Etapa | O que fazemos | Onde está |
# |:-:|---|---|
# | 1 | Definição do problema (Canvas, métrica, baseline) | Seção 1 |
# | 2 | Coleta e exploração dos dados (dicionário, qualidade, EDA, LGPD) | Seção 2 |
# | 3 | Pré-processamento (limpeza, divisão, *pipeline* sem vazamento) | Seção 3 |
# | 4 | Modelagem (baseline, modelos, validação cruzada, ajuste, limiar de confiança) | Seção 4 |
# | 5 | Avaliação (teste uma única vez, erros, importância) | Seção 5 |
# | 6 | Comunicação (resumo, limitações, modelo salvo, referências) | Seção 6 |
#
# ## Como executar
#
# **Google Colab:** abra <https://colab.research.google.com>, use *Arquivo > Fazer upload de notebook*
# e escolha este `.ipynb`; depois clique em *Ambiente de execução > Executar tudo*.
# Não precisa enviar nenhum arquivo: o `iris.csv` está **embutido** no código (Etapa 2) e é criado sozinho.
# Se você enviar o seu `iris.csv` pelo painel de arquivos (ícone de pasta), ele é lido no lugar do embutido.
#
# **VS Code / terminal:** `pip install numpy pandas scikit-learn matplotlib joblib`, abra o notebook
# (ou o `.py` com blocos `# %%`) e execute célula a célula.
#
# A **semente** `SEED = 42` fixa os sorteios: todas as pessoas obtêm os **mesmos números**.
# As etapas seguem o ciclo de ML do curso e a ideia de fases do CRISP-DM (Chapman et al., 2000).

# %%
# ---------------------------------------------------------------
# 0. PREPARAÇÃO DO AMBIENTE
# ---------------------------------------------------------------
# No Colab estas bibliotecas já vêm instaladas. Se faltar alguma, tire o "#" da linha abaixo:
# !pip install -q numpy pandas scikit-learn matplotlib joblib

import sys, platform, warnings
from datetime import date
from pathlib import Path

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import sklearn, joblib

from sklearn.base import BaseEstimator, TransformerMixin, clone
from sklearn.compose import ColumnTransformer
from sklearn.dummy import DummyClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.inspection import permutation_importance
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (ConfusionMatrixDisplay, accuracy_score, confusion_matrix, f1_score,
                             precision_recall_fscore_support, recall_score, roc_auc_score, roc_curve)
from sklearn.model_selection import (GridSearchCV, StratifiedKFold, cross_val_predict,
                                     cross_val_score, cross_validate, train_test_split)
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler, label_binarize
from sklearn.svm import SVC
from sklearn.tree import DecisionTreeClassifier

warnings.filterwarnings('ignore')

# Estamos em um notebook (Colab/Jupyter) ou rodando como script? Isso muda só a forma de mostrar tabelas.
try:
    from IPython import get_ipython
    from IPython.display import display as _display
    EM_NOTEBOOK = get_ipython() is not None and 'IPKernelApp' in get_ipython().config
except Exception:
    EM_NOTEBOOK = False

def display(obj):
    """Mostra tabelas formatadas no notebook; no terminal, imprime como texto."""
    _display(obj) if EM_NOTEBOOK else print(obj)

def _exibir(estilo, tabela, titulo=None):
    if EM_NOTEBOOK:
        display(estilo)
    else:
        if titulo:
            print(titulo)
        print(tabela.to_string(index=False)); print()

SEED = 42                       # semente fixa: o resultado pode ser repetido por qualquer pessoa
np.random.seed(SEED)
AZUL, LARANJA, VERDE, VERMELHO, CINZA = '#1058A0', '#E07B00', '#087030', '#B3261E', '#8A93A6'
COR_ESPECIE = {'setosa': AZUL, 'versicolor': LARANJA, 'virginica': VERDE}

plt.rcParams.update({'figure.dpi': 110, 'axes.spines.top': False, 'axes.spines.right': False,
                     'axes.grid': True, 'grid.alpha': 0.25, 'axes.axisbelow': True,
                     'axes.titleweight': 'bold', 'axes.titlesize': 11})
pd.set_option('display.width', 200)
pd.set_option('display.max_columns', 30)

SAIDA = Path('saida_ciclo_iris')          # pasta onde guardamos tabelas, figuras e o modelo
SAIDA.mkdir(exist_ok=True)

def mostrar(tabela, titulo=None, casas=3, numerar=True, numerar_colunas=True):
    """Exibe uma tabela ALINHADA e NUMERADA.
    - numerar=True        -> acrescenta a coluna 'nº' (1, 2, 3...) para identificar cada linha;
    - numerar_colunas=True-> escreve '1. nome', '2. nome'... no cabeçalho para identificar cada coluna (padrão: ligado);
    - números alinhados à direita, textos à esquerda, vírgula como separador decimal."""
    # 1) Series vira tabela de uma coluna
    t = tabela.to_frame(name=tabela.name if tabela.name is not None else 'valor') if isinstance(tabela, pd.Series) else tabela.copy()
    # 2) Cabeçalhos com dois níveis (ex.: resultado de agg) viram texto simples
    if isinstance(t.columns, pd.MultiIndex):
        t.columns = ['_'.join(str(p) for p in c if str(p) != '') for c in t.columns]
    # 3) Se o índice tem significado (nomes, categorias), ele vira a primeira coluna
    indice_com_nome = not isinstance(t.index, pd.RangeIndex)
    if indice_com_nome:
        t = t.reset_index()
        t = t.rename(columns={'index': 'item'})
    t.columns = [str(c) for c in t.columns]
    primeira_coluna = t.columns[0] if indice_com_nome else None
    # 4) Numeração de colunas e de linhas
    if numerar_colunas:
        t.columns = [f'{i}. {c}' for i, c in enumerate(t.columns, 1)]
        primeira_coluna = t.columns[0] if indice_com_nome else None
    if numerar:
        t.insert(0, 'nº', range(1, len(t) + 1))
    num_cols = [c for c in t.select_dtypes('number').columns if c != 'nº']
    txt_cols = [c for c in t.columns if c not in num_cols and c != 'nº']
    # 5) Formato dos números: colunas só com inteiros aparecem sem decimais (1.212); as demais, com 'casas' decimais (3,142)
    def _fmt(c, k):
        def f(v):
            if pd.isna(v):
                return '—'
            if abs(v) < 0.5 * 10 ** (-k):
                v = 0.0                                              # evita mostrar '-0,000'
            texto = f'{v:,.{k}f}'                                   # 1,234.50 (padrão inglês)
            return texto.replace(',', '#').replace('.', ',').replace('#', '.')   # 1.234,50 (padrão brasileiro)
        return f
    fmt = {}
    for c in num_cols:
        v = t[c].dropna()
        inteira = len(v) > 0 and bool((np.abs(v - np.round(v)) < 1e-9).all())
        fmt[c] = _fmt(c, 0 if inteira else casas)
    if numerar:
        fmt['nº'] = lambda v: str(int(v))
    # 6) Estilo: cabeçalho azul-marinho, linhas zebradas, números à direita
    est = (t.style.hide(axis='index')
             .format(formatter=fmt, na_rep='—', escape='html')      # escape: mostra < e > como texto, sem quebrar o HTML
             .set_properties(subset=txt_cols, **{'text-align': 'left'})
             .set_properties(subset=num_cols, **{'text-align': 'right', 'font-variant-numeric': 'tabular-nums'})
             .set_table_styles([
                 {'selector': 'th', 'props': [('background-color', '#202860'), ('color', 'white'), ('text-align', 'center'),
                                              ('padding', '6px 10px'), ('border', '1px solid #C9D0E2'), ('font-size', '13px')]},
                 {'selector': 'td', 'props': [('padding', '5px 10px'), ('border', '1px solid #C9D0E2'), ('color', '#1B2230'),
                                              ('white-space', 'normal'), ('vertical-align', 'top'), ('font-size', '13px')]},
                 {'selector': 'tbody tr:nth-child(even) td', 'props': [('background-color', '#F6F8FC')]},
                 {'selector': 'tbody tr:nth-child(odd) td', 'props': [('background-color', '#FFFFFF')]},
                 {'selector': '', 'props': [('border-collapse', 'collapse'), ('margin', '6px 0 14px 0')]},
                 {'selector': 'caption', 'props': [('caption-side', 'top'), ('text-align', 'left'), ('font-weight', 'bold'),
                                                   ('font-size', '14px'), ('color', '#202860'), ('padding', '4px 0')]}]))
    try:
        est = est.format_index(escape='html', axis=1)               # idem para os títulos das colunas
    except Exception:
        pass
    if numerar:
        est = est.set_properties(subset=['nº'], **{'text-align': 'center', 'font-weight': 'bold', 'color': '#5A6478',
                                                  'background-color': '#EEF1F8'})
    if primeira_coluna:
        est = est.set_properties(subset=[primeira_coluna], **{'font-weight': '600'})
    if titulo:
        est = est.set_caption(titulo)
    _exibir(est, t, titulo)

def br(x, casas=1):
    """Formata número com vírgula decimal (para textos e títulos)."""
    return f'{x:.{casas}f}'.replace('.', ',')


def ic_wilson(acertos, n, z=1.96):
    """Intervalo de confiança de 95% (Wilson) para uma proporção, como a acurácia."""
    p = acertos / n
    centro = (p + z**2 / (2 * n)) / (1 + z**2 / n)
    meia = z * np.sqrt(p * (1 - p) / n + z**2 / (4 * n**2)) / (1 + z**2 / n)
    return centro - meia, centro + meia


def conferir(rotulo, condicao):
    """Autoverificação dos exercícios SUA VEZ: mostra ✔ (confere) ou ✘ (ainda não confere)."""
    try:
        ok = bool(condicao() if callable(condicao) else condicao)
    except Exception:
        ok = False
    print(('✔ ' if ok else '✘ ') + rotulo + ('' if ok else '   <- ainda não confere: revise o seu código'))
    return ok


print('Ambiente pronto.')
print(f'Python {platform.python_version()} · numpy {np.__version__} · pandas {pd.__version__} · scikit-learn {sklearn.__version__}')
print('Funções auxiliares: mostrar(), br(), ic_wilson(), conferir().')

# %% [markdown]
# ---
# ## Etapa 1 · Definição do problema
#
# Antes de qualquer código de modelo, escrevemos **qual decisão** o projeto apoia e **como saberemos se deu certo**.
# O critério de sucesso é definido **antes** de ver os resultados (para não "ajustar a meta" ao que saiu).

# %%
canvas = {
    'Pergunta de negócio': 'Qual é a espécie de uma flor de íris, olhando só as suas quatro medidas?',
    'Decisão apoiada': 'Rotular a flor automaticamente; casos duvidosos vão para conferência de um botânico.',
    'Tipo de problema': 'Classificação multiclasse (3 classes: setosa, versicolor, virginica).',
    'Variável-alvo': 'especie',
    'Variáveis de entrada': 'comp_sepala, larg_sepala, comp_petala, larg_petala (todas em cm).',
    'Critério de sucesso (definido antes)': 'Acurácia >= 0,93 e recall >= 0,90 em CADA espécie, no teste.',
    'Baseline': 'Chutar sempre a mesma espécie (acerta cerca de 1/3, pois as classes são iguais).',
    'Riscos': 'Confundir versicolor com virginica (as mais parecidas); teste com poucas flores; '
              'usar o modelo em outras espécies ou populações (ele só conhece estas três).',
}
META_ACURACIA, META_RECALL = 0.93, 0.90
META_ACERTO_AUTO = 0.97       # acerto mínimo nas flores que o modelo responde sozinho (Etapa 4.4)

for chave, valor in canvas.items():
    print(f'- {chave}: {valor}')

# %% [markdown]
# ### SUA VEZ · Etapa 1
# **1.1** Com 3 espécies em proporções **iguais**, qual é a acurácia esperada de um baseline que chuta sempre a mesma espécie? Guarde o número (entre 0 e 1) em `ex1_baseline`.
#
# **1.2** Este problema é de **classificação** ou de **regressão**? Guarde a palavra em `ex1_tipo`.

# %%
# RESOLUÇÃO 1.1 e 1.2
ex1_baseline = 1 / 3     # 3 classes iguais: sorteio ou chute fixo acerta 1 em cada 3
ex1_tipo = 'classificação'   # a variável-alvo é uma categoria (espécie), não um número

# %%
conferir('1.1 baseline = um terço', lambda: abs(ex1_baseline - 1/3) < 0.01)
conferir('1.2 tipo de problema', lambda: str(ex1_tipo).lower().startswith('classif'))

# %% [markdown]
# ### Perguntas de discussão · Etapa 1
# - **D1.1** Por que a meta é escrita **antes** de treinar os modelos?
# - **D1.2** A acurácia é uma boa métrica aqui? E se uma espécie fosse **rara**?

# %% [markdown]
# ---
# ## Etapa 2 · Coleta e exploração dos dados
#
# **Fonte:** arquivo `iris.csv` (150 flores), cópia do repositório UCI Machine Learning (Dua; Graff, 2019) dos dados
# de Fisher (1936), coletados por Anderson (1935). Uso didático livre.
# O texto do arquivo está **embutido** no código: se `iris.csv` não existir na pasta, a célula o cria; se existir
# (por exemplo, enviado por você ao Colab), ele é lido do disco.

# %%
CSV_IRIS = """sepal length,sepal width,petal length,petal width,class
5.1,3.5,1.4,0.2,Iris-setosa
4.9,3.0,1.4,0.2,Iris-setosa
4.7,3.2,1.3,0.2,Iris-setosa
4.6,3.1,1.5,0.2,Iris-setosa
5.0,3.6,1.4,0.2,Iris-setosa
5.4,3.9,1.7,0.4,Iris-setosa
4.6,3.4,1.4,0.3,Iris-setosa
5.0,3.4,1.5,0.2,Iris-setosa
4.4,2.9,1.4,0.2,Iris-setosa
4.9,3.1,1.5,0.1,Iris-setosa
5.4,3.7,1.5,0.2,Iris-setosa
4.8,3.4,1.6,0.2,Iris-setosa
4.8,3.0,1.4,0.1,Iris-setosa
4.3,3.0,1.1,0.1,Iris-setosa
5.8,4.0,1.2,0.2,Iris-setosa
5.7,4.4,1.5,0.4,Iris-setosa
5.4,3.9,1.3,0.4,Iris-setosa
5.1,3.5,1.4,0.3,Iris-setosa
5.7,3.8,1.7,0.3,Iris-setosa
5.1,3.8,1.5,0.3,Iris-setosa
5.4,3.4,1.7,0.2,Iris-setosa
5.1,3.7,1.5,0.4,Iris-setosa
4.6,3.6,1.0,0.2,Iris-setosa
5.1,3.3,1.7,0.5,Iris-setosa
4.8,3.4,1.9,0.2,Iris-setosa
5.0,3.0,1.6,0.2,Iris-setosa
5.0,3.4,1.6,0.4,Iris-setosa
5.2,3.5,1.5,0.2,Iris-setosa
5.2,3.4,1.4,0.2,Iris-setosa
4.7,3.2,1.6,0.2,Iris-setosa
4.8,3.1,1.6,0.2,Iris-setosa
5.4,3.4,1.5,0.4,Iris-setosa
5.2,4.1,1.5,0.1,Iris-setosa
5.5,4.2,1.4,0.2,Iris-setosa
4.9,3.1,1.5,0.1,Iris-setosa
5.0,3.2,1.2,0.2,Iris-setosa
5.5,3.5,1.3,0.2,Iris-setosa
4.9,3.1,1.5,0.1,Iris-setosa
4.4,3.0,1.3,0.2,Iris-setosa
5.1,3.4,1.5,0.2,Iris-setosa
5.0,3.5,1.3,0.3,Iris-setosa
4.5,2.3,1.3,0.3,Iris-setosa
4.4,3.2,1.3,0.2,Iris-setosa
5.0,3.5,1.6,0.6,Iris-setosa
5.1,3.8,1.9,0.4,Iris-setosa
4.8,3.0,1.4,0.3,Iris-setosa
5.1,3.8,1.6,0.2,Iris-setosa
4.6,3.2,1.4,0.2,Iris-setosa
5.3,3.7,1.5,0.2,Iris-setosa
5.0,3.3,1.4,0.2,Iris-setosa
7.0,3.2,4.7,1.4,Iris-versicolor
6.4,3.2,4.5,1.5,Iris-versicolor
6.9,3.1,4.9,1.5,Iris-versicolor
5.5,2.3,4.0,1.3,Iris-versicolor
6.5,2.8,4.6,1.5,Iris-versicolor
5.7,2.8,4.5,1.3,Iris-versicolor
6.3,3.3,4.7,1.6,Iris-versicolor
4.9,2.4,3.3,1.0,Iris-versicolor
6.6,2.9,4.6,1.3,Iris-versicolor
5.2,2.7,3.9,1.4,Iris-versicolor
5.0,2.0,3.5,1.0,Iris-versicolor
5.9,3.0,4.2,1.5,Iris-versicolor
6.0,2.2,4.0,1.0,Iris-versicolor
6.1,2.9,4.7,1.4,Iris-versicolor
5.6,2.9,3.6,1.3,Iris-versicolor
6.7,3.1,4.4,1.4,Iris-versicolor
5.6,3.0,4.5,1.5,Iris-versicolor
5.8,2.7,4.1,1.0,Iris-versicolor
6.2,2.2,4.5,1.5,Iris-versicolor
5.6,2.5,3.9,1.1,Iris-versicolor
5.9,3.2,4.8,1.8,Iris-versicolor
6.1,2.8,4.0,1.3,Iris-versicolor
6.3,2.5,4.9,1.5,Iris-versicolor
6.1,2.8,4.7,1.2,Iris-versicolor
6.4,2.9,4.3,1.3,Iris-versicolor
6.6,3.0,4.4,1.4,Iris-versicolor
6.8,2.8,4.8,1.4,Iris-versicolor
6.7,3.0,5.0,1.7,Iris-versicolor
6.0,2.9,4.5,1.5,Iris-versicolor
5.7,2.6,3.5,1.0,Iris-versicolor
5.5,2.4,3.8,1.1,Iris-versicolor
5.5,2.4,3.7,1.0,Iris-versicolor
5.8,2.7,3.9,1.2,Iris-versicolor
6.0,2.7,5.1,1.6,Iris-versicolor
5.4,3.0,4.5,1.5,Iris-versicolor
6.0,3.4,4.5,1.6,Iris-versicolor
6.7,3.1,4.7,1.5,Iris-versicolor
6.3,2.3,4.4,1.3,Iris-versicolor
5.6,3.0,4.1,1.3,Iris-versicolor
5.5,2.5,4.0,1.3,Iris-versicolor
5.5,2.6,4.4,1.2,Iris-versicolor
6.1,3.0,4.6,1.4,Iris-versicolor
5.8,2.6,4.0,1.2,Iris-versicolor
5.0,2.3,3.3,1.0,Iris-versicolor
5.6,2.7,4.2,1.3,Iris-versicolor
5.7,3.0,4.2,1.2,Iris-versicolor
5.7,2.9,4.2,1.3,Iris-versicolor
6.2,2.9,4.3,1.3,Iris-versicolor
5.1,2.5,3.0,1.1,Iris-versicolor
5.7,2.8,4.1,1.3,Iris-versicolor
6.3,3.3,6.0,2.5,Iris-virginica
5.8,2.7,5.1,1.9,Iris-virginica
7.1,3.0,5.9,2.1,Iris-virginica
6.3,2.9,5.6,1.8,Iris-virginica
6.5,3.0,5.8,2.2,Iris-virginica
7.6,3.0,6.6,2.1,Iris-virginica
4.9,2.5,4.5,1.7,Iris-virginica
7.3,2.9,6.3,1.8,Iris-virginica
6.7,2.5,5.8,1.8,Iris-virginica
7.2,3.6,6.1,2.5,Iris-virginica
6.5,3.2,5.1,2.0,Iris-virginica
6.4,2.7,5.3,1.9,Iris-virginica
6.8,3.0,5.5,2.1,Iris-virginica
5.7,2.5,5.0,2.0,Iris-virginica
5.8,2.8,5.1,2.4,Iris-virginica
6.4,3.2,5.3,2.3,Iris-virginica
6.5,3.0,5.5,1.8,Iris-virginica
7.7,3.8,6.7,2.2,Iris-virginica
7.7,2.6,6.9,2.3,Iris-virginica
6.0,2.2,5.0,1.5,Iris-virginica
6.9,3.2,5.7,2.3,Iris-virginica
5.6,2.8,4.9,2.0,Iris-virginica
7.7,2.8,6.7,2.0,Iris-virginica
6.3,2.7,4.9,1.8,Iris-virginica
6.7,3.3,5.7,2.1,Iris-virginica
7.2,3.2,6.0,1.8,Iris-virginica
6.2,2.8,4.8,1.8,Iris-virginica
6.1,3.0,4.9,1.8,Iris-virginica
6.4,2.8,5.6,2.1,Iris-virginica
7.2,3.0,5.8,1.6,Iris-virginica
7.4,2.8,6.1,1.9,Iris-virginica
7.9,3.8,6.4,2.0,Iris-virginica
6.4,2.8,5.6,2.2,Iris-virginica
6.3,2.8,5.1,1.5,Iris-virginica
6.1,2.6,5.6,1.4,Iris-virginica
7.7,3.0,6.1,2.3,Iris-virginica
6.3,3.4,5.6,2.4,Iris-virginica
6.4,3.1,5.5,1.8,Iris-virginica
6.0,3.0,4.8,1.8,Iris-virginica
6.9,3.1,5.4,2.1,Iris-virginica
6.7,3.1,5.6,2.4,Iris-virginica
6.9,3.1,5.1,2.3,Iris-virginica
5.8,2.7,5.1,1.9,Iris-virginica
6.8,3.2,5.9,2.3,Iris-virginica
6.7,3.3,5.7,2.5,Iris-virginica
6.7,3.0,5.2,2.3,Iris-virginica
6.3,2.5,5.0,1.9,Iris-virginica
6.5,3.0,5.2,2.0,Iris-virginica
6.2,3.4,5.4,2.3,Iris-virginica
5.9,3.0,5.1,1.8,Iris-virginica"""

ARQ_CSV = Path('iris.csv')
if not ARQ_CSV.exists():
    ARQ_CSV.write_text(CSV_IRIS, encoding='utf8')
    print(f'Arquivo {ARQ_CSV} criado na pasta atual.')
else:
    print(f'Arquivo {ARQ_CSV} encontrado: será lido do disco.')

bruto = pd.read_csv(ARQ_CSV)
NOMES = {'sepal length': 'comp_sepala', 'sepal width': 'larg_sepala',
         'petal length': 'comp_petala', 'petal width': 'larg_petala', 'class': 'especie'}
df_bruto = bruto.rename(columns=NOMES)
df_bruto['especie'] = df_bruto['especie'].str.replace('Iris-', '', regex=False)   # 'Iris-setosa' -> 'setosa'

FEATS = ['comp_sepala', 'larg_sepala', 'comp_petala', 'larg_petala']
ALVO = 'especie'
ESPECIES = ['setosa', 'versicolor', 'virginica']

print(f'Base carregada: {df_bruto.shape[0]} linhas x {df_bruto.shape[1]} colunas.')
mostrar(df_bruto.head(6), 'Tabela 2.1: as 6 primeiras flores (medidas em cm)', casas=1)
mostrar(df_bruto.groupby(ALVO).size().rename('flores').reindex(ESPECIES).to_frame(), 'Tabela 2.2: flores por espécie')

# %%
# Dicionário de dados: o que significa cada coluna
dicionario = pd.DataFrame([
    ('comp_sepala', 'decimal (cm)', 'Comprimento da sépala (a "folha" verde que protege o botão); esperado 4 a 8 cm'),
    ('larg_sepala', 'decimal (cm)', 'Largura da sépala; esperado 2 a 4,5 cm'),
    ('comp_petala', 'decimal (cm)', 'Comprimento da pétala; esperado 1 a 7 cm'),
    ('larg_petala', 'decimal (cm)', 'Largura da pétala; esperado 0,1 a 2,5 cm'),
    ('especie', 'categoria', 'ALVO: setosa, versicolor ou virginica'),
], columns=['coluna', 'tipo', 'significado'])
dicionario.to_csv(SAIDA / 'dicionario_de_dados.csv', index=False)
mostrar(dicionario, 'Tabela 2.3: dicionário de dados')

# %%
# Qualidade dos dados: ausentes, duplicadas, valores impossíveis e extremos (outliers)
n_dup = int(df_bruto.duplicated().sum())
print('Linhas totalmente repetidas (todas as 5 colunas iguais):', n_dup)
print('Valores ausentes na base:', int(df_bruto.isna().sum().sum()))

LIMITES_BIO = {'comp_sepala': (3, 9), 'larg_sepala': (1, 5), 'comp_petala': (0.5, 8), 'larg_petala': (0.05, 3)}
impossiveis = sum(int((~df_bruto[c].between(*lim)).sum()) for c, lim in LIMITES_BIO.items())
print('Medidas fora da faixa biológica plausível:', impossiveis)

linhas = []
for c in FEATS:
    q1, q3 = df_bruto[c].quantile([.25, .75])
    inf, sup = q1 - 1.5 * (q3 - q1), q3 + 1.5 * (q3 - q1)
    fora = df_bruto[(df_bruto[c] < inf) | (df_bruto[c] > sup)]
    linhas.append({'medida': c, 'limite_inferior': inf, 'limite_superior': sup, 'candidatos_a_outlier': len(fora)})
outliers = pd.DataFrame(linhas)
mostrar(outliers, 'Tabela 2.4: candidatos a outlier pela regra do boxplot (1,5 x IQR)', casas=2)
mostrar(df_bruto[FEATS].describe().T, 'Tabela 2.5: resumo estatístico das medidas', casas=2)

# %%
# Exploração (EDA): o que as medidas mostram sobre cada espécie?
medias = df_bruto.groupby(ALVO)[FEATS].mean().reindex(ESPECIES)
mostrar(medias, 'Tabela 2.6: média de cada medida por espécie (cm)', casas=2)
corr = df_bruto[FEATS].corr()

fig, ax = plt.subplots(2, 2, figsize=(11, 8))
dados_box = [df_bruto.loc[df_bruto[ALVO] == e, 'comp_petala'] for e in ESPECIES]
bp = ax[0, 0].boxplot(dados_box, patch_artist=True, medianprops=dict(color='black'))
for caixa, e in zip(bp['boxes'], ESPECIES):
    caixa.set_facecolor(COR_ESPECIE[e]); caixa.set_alpha(.75)
ax[0, 0].set_xticks([1, 2, 3]); ax[0, 0].set_xticklabels(ESPECIES)
ax[0, 0].set_title('O comprimento da pétala separa as espécies', loc='left')
ax[0, 0].set_ylabel('comp_petala (cm)')

for e in ESPECIES:
    d = df_bruto[df_bruto[ALVO] == e]
    ax[0, 1].scatter(d['comp_petala'], d['larg_petala'], s=22, color=COR_ESPECIE[e], alpha=.8, label=e)
    ax[1, 0].scatter(d['comp_sepala'], d['larg_sepala'], s=22, color=COR_ESPECIE[e], alpha=.8, label=e)
ax[0, 1].set_title('Pétalas: três grupos quase separados', loc='left')
ax[0, 1].set_xlabel('comp_petala (cm)'); ax[0, 1].set_ylabel('larg_petala (cm)'); ax[0, 1].legend()
ax[1, 0].set_title('Sépalas: versicolor e virginica se misturam', loc='left')
ax[1, 0].set_xlabel('comp_sepala (cm)'); ax[1, 0].set_ylabel('larg_sepala (cm)')

im = ax[1, 1].imshow(corr.values, cmap='Blues', vmin=-1, vmax=1)
ax[1, 1].set_xticks(range(4)); ax[1, 1].set_yticks(range(4))
ax[1, 1].set_xticklabels(FEATS, rotation=30, ha='right'); ax[1, 1].set_yticklabels(FEATS)
ax[1, 1].grid(False)
for i in range(4):
    for j in range(4):
        ax[1, 1].text(j, i, br(corr.values[i, j], 2), ha='center', va='center',
                      color='white' if abs(corr.values[i, j]) > .6 else 'black', fontsize=9)
ax[1, 1].set_title('Correlação entre as medidas', loc='left')
plt.tight_layout()
plt.savefig(SAIDA / '01_exploracao.png', bbox_inches='tight')
plt.show()
print('Correlação não é causa: as medidas crescem juntas porque flores maiores são maiores em tudo.')

# %% [markdown]
# **LGPD (Lei 13.709/2018) neste caso:** a base descreve **flores**, não pessoas: não há nome, CPF, endereço,
# telefone nem qualquer dado pessoal. Em um caso **real** com pessoas, esta análise seria obrigatória:
# *quais dados pessoais existem? qual a finalidade? há base legal? quem acessa?* Prefira dados anonimizados e use só
# o que o projeto precisa (princípio da minimização).
#
# **Procedência:** o arquivo é uma cópia do repositório UCI. Duas linhas (as amostras 35 e 38) diferem da versão
# corrigida do scikit-learn (`load_iris`). Para fins didáticos mantemos o arquivo **como veio** e registramos isso aqui.

# %% [markdown]
# ### SUA VEZ · Etapa 2
# **2.1** Quantas linhas são cópias **exatas** de outra linha? Guarde o inteiro em `ex2_duplicadas`.
#
# **2.2** Qual espécie tem a **maior média** de `comp_petala`? Guarde o nome em `ex2_especie`.
#
# **2.3** Qual é a **correlação** entre `comp_petala` e `larg_petala` (arredonde para 3 casas)? Guarde em `ex2_corr`.

# %%
# RESOLUÇÃO 2.1 a 2.3
ex2_duplicadas = int(df_bruto.duplicated().sum())
ex2_especie = df_bruto.groupby('especie')['comp_petala'].mean().idxmax()
ex2_corr = round(df_bruto['comp_petala'].corr(df_bruto['larg_petala']), 3)
print(ex2_duplicadas, ex2_especie, ex2_corr)

# %%
conferir('2.1 linhas duplicadas', lambda: ex2_duplicadas == int(df_bruto.duplicated().sum()))
conferir('2.2 espécie de maior pétala', lambda: ex2_especie == df_bruto.groupby('especie')['comp_petala'].mean().idxmax())
conferir('2.3 correlação das pétalas', lambda: abs(ex2_corr - df_bruto['comp_petala'].corr(df_bruto['larg_petala'])) < 0.001)

# %% [markdown]
# ### Perguntas de discussão · Etapa 2
# - **D2.1** Por que as linhas duplicadas **não** devem ser removidas nesta base? Em que tipo de base seriam um erro?
# - **D2.2** Os candidatos a outlier da `larg_sepala` são erros de medição? O que fazemos com eles?
# - **D2.3** Qual par de espécies é mais difícil de separar e que gráfico mostra isso?

# %% [markdown]
# ---
# ## Etapa 3 · Pré-processamento
#
# Regras desta etapa:
# 1. Limpezas **fixas** (duplicadas com identificador, valores impossíveis) podem ser feitas antes da divisão.
# 2. A **divisão treino/teste vem antes** de qualquer cálculo aprendido dos dados (mediana, média, desvio, limites).
#    Assim, o teste não "vaza" para o treino.
# 3. Tudo o que é aprendido fica dentro de um **`Pipeline`**, ajustado só no treino.
# 4. Esta base não tem colunas de texto nas entradas; se tivesse, usaríamos `OneHotEncoder` (Aula 5).

# %%
# 3.1 Diário de transformações: o que fizemos (ou deliberadamente NÃO fizemos) e por quê
df = df_bruto.copy()
diario = pd.DataFrame([
    ('Linhas duplicadas', f'Mantidas {n_dup} linhas repetidas',
     'Sem identificador, não dá para saber se são a mesma flor; com medidas em 0,1 cm, flores diferentes podem coincidir'),
    ('Valores ausentes', 'Nenhum; o imputador (mediana) fica no pipeline como cinto de segurança',
     'Se uma medida faltar no futuro, o modelo não quebra; a mediana é aprendida só no treino'),
    ('Valores impossíveis', 'Nenhum encontrado (todas as medidas na faixa plausível)', 'Nada a corrigir'),
    ('Extremos (outliers)', 'Mantidos; o transformador LimitaExtremos existe, mas fica desligado por padrão',
     'São medidas reais de flores grandes ou pequenas; apagar perderia informação (veja o experimento 4.2)'),
    ('Escala', 'Padronização (média 0, desvio 1) das 4 medidas, aprendida só no treino',
     'Necessária para k-NN, SVM e regressão logística; inofensiva para árvores'),
    ('Categorias', 'Nenhuma coluna de texto nas entradas', 'A espécie é o alvo, não uma entrada'),
], columns=['problema', 'tratamento', 'justificativa'])
diario.to_csv(SAIDA / 'diario_de_transformacoes.csv', index=False)
print('Linhas após a limpeza fixa:', len(df))
mostrar(diario, 'Tabela 3.1: diário de transformações')

# %%
# 3.2 Divisão treino/teste ESTRATIFICADA (80% / 20%): mantém 1/3 de cada espécie nos dois lados
X = df[FEATS]
y = df[ALVO]
X_treino, X_teste, y_treino, y_teste = train_test_split(X, y, test_size=0.20, stratify=y, random_state=SEED)

print(f'Treino: {len(X_treino)} flores  |  Teste: {len(X_teste)} flores  <- só será usado na Etapa 5')
prop = pd.DataFrame({'treino': y_treino.value_counts().reindex(ESPECIES),
                     'teste': y_teste.value_counts().reindex(ESPECIES)})
mostrar(prop, 'Tabela 3.2: flores de cada espécie em cada conjunto')

# %%
# 3.3 Transformador próprio (opcional): limita extremos com limites aprendidos no TREINO
class LimitaExtremos(BaseEstimator, TransformerMixin):
    """Winsorização pela regra do boxplot: valores ficam dentro de [Q1 - k*IQR, Q3 + k*IQR]."""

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


def montar_preprocessador(limitar=False):
    """Imputador -> (limitador de extremos, se pedido) -> padronização. Tudo aprendido só no treino."""
    passos = [('imputador', SimpleImputer(strategy='median'))]
    if limitar:
        passos.append(('extremos', LimitaExtremos(k=1.5)))
    passos.append(('escala', StandardScaler()))
    return ColumnTransformer([('num', Pipeline(passos), FEATS)])


preprocessador = montar_preprocessador()

# Ajuste SOMENTE no treino: veja o que foi "aprendido" (o teste não participou)
prep_demo = clone(preprocessador).fit(X_treino)
num = prep_demo.named_transformers_['num']
q1, q3 = X_treino.quantile(.25), X_treino.quantile(.75)
aprendido = pd.DataFrame({'mediana_treino': num['imputador'].statistics_,
                          'media_treino': num['escala'].mean_,
                          'desvio_treino': np.sqrt(num['escala'].var_),
                          'limite_inferior': (q1 - 1.5 * (q3 - q1)).values,
                          'limite_superior': (q3 + 1.5 * (q3 - q1)).values}, index=FEATS)
mostrar(aprendido, 'Tabela 3.3: estatísticas aprendidas só com o treino', casas=2)

# %% [markdown]
# ### SUA VEZ · Etapa 3
# **3.1** Refaça a divisão **estratificada** com `test_size=0.30` e `random_state=SEED`. Guarde os tamanhos `(treino, teste)` em `ex3_tamanhos`.
#
# **3.2** Qual é a **mediana** de `comp_petala` no conjunto de **treino** (`X_treino`)? Guarde em `ex3_mediana`.

# %%
# RESOLUÇÃO 3.1 e 3.2
Xa, Xb, ya, yb = train_test_split(X, y, test_size=0.30, stratify=y, random_state=SEED)
ex3_tamanhos = (len(Xa), len(Xb))
ex3_mediana = X_treino['comp_petala'].median()
print(ex3_tamanhos, ex3_mediana)

# %%
conferir('3.1 tamanhos com 30% de teste', lambda: tuple(ex3_tamanhos) == (105, 45))
conferir('3.2 mediana do treino', lambda: abs(ex3_mediana - X_treino['comp_petala'].median()) < 1e-9)

# %% [markdown]
# ### Perguntas de discussão · Etapa 3
# - **D3.1** O que seria **vazamento de dados** ao padronizar? Como o `Pipeline` evita?
# - **D3.2** Por que usamos `stratify=y` na divisão?
# - **D3.3** Com 30 flores no teste, quanto muda a acurácia se **uma** flor for classificada de forma diferente?

# %% [markdown]
# ---
# ## Etapa 4 · Modelagem
#
# Comparamos **o baseline** e alguns modelos por **validação cruzada estratificada de 5 dobras, usando só o treino**.
# A métrica principal é a **acurácia** (as classes são iguais); acompanhamos também F1 e recall (médias entre as 3 espécies).
# O **teste fica guardado** para a Etapa 5.

# %%
cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=SEED)
metricas = {'acuracia': 'accuracy', 'f1': 'f1_macro', 'recall': 'recall_macro'}


def montar(modelo, limitar=False):
    """Pré-processador + modelo no mesmo Pipeline (evita vazamento na validação cruzada)."""
    return Pipeline([('prep', montar_preprocessador(limitar)), ('modelo', modelo)])


# (nome, hiperparâmetros, modelo, simplicidade: 1 = mais simples e fácil de explicar)
candidatos = [
    ('Baseline (chuta a mais frequente)', 'strategy=most_frequent', DummyClassifier(strategy='most_frequent'), 0),
    ('Regressão Logística', 'C=1,0', LogisticRegression(max_iter=1000, random_state=SEED), 1),
    ('Árvore de Decisão', 'max_depth=3', DecisionTreeClassifier(max_depth=3, random_state=SEED), 2),
    ('k-NN', 'k=5', KNeighborsClassifier(n_neighbors=5), 3),
    ('SVM (kernel RBF)', 'C=1,0', SVC(C=1.0, probability=True, random_state=SEED), 4),
    ('Random Forest', 'n_estimators=200', RandomForestClassifier(n_estimators=200, random_state=SEED, n_jobs=-1), 5),
]

linhas, pipelines = [], {}
for nome, params, modelo, simples in candidatos:
    pipe = montar(modelo)
    r = cross_validate(pipe, X_treino, y_treino, cv=cv, scoring=metricas)
    pipelines[nome] = pipe
    linhas.append({'modelo': nome, 'hiperparametros': params, 'simplicidade': simples,
                   **{f'{m}_media': r[f'test_{m}'].mean() for m in metricas},
                   **{f'{m}_desvio': r[f'test_{m}'].std() for m in metricas}})

tabela = pd.DataFrame(linhas)
mostrar(tabela[['modelo', 'hiperparametros', 'acuracia_media', 'acuracia_desvio', 'f1_media', 'recall_media']],
        'Tabela 4.1: validação cruzada (5 dobras) no treino')

# %%
# 4.2 Experimento: limitar os extremos ajuda? (mesma regressão logística, com e sem o limitador)
sem = cross_val_score(montar(LogisticRegression(max_iter=1000, random_state=SEED)), X_treino, y_treino, cv=cv, scoring='accuracy')
com = cross_val_score(montar(LogisticRegression(max_iter=1000, random_state=SEED), limitar=True), X_treino, y_treino, cv=cv, scoring='accuracy')
exper = pd.DataFrame({'versao': ['sem limitar extremos', 'com LimitaExtremos (1,5 x IQR)'],
                      'acuracia_media': [sem.mean(), com.mean()], 'desvio': [sem.std(), com.std()]})
mostrar(exper, 'Tabela 4.2: experimento com os extremos')
print('Diferença menor que o desvio -> não há razão para apagar ou limitar os extremos: eles são flores reais.')

# %%
# 4.3 Ajuste de hiperparâmetros da Random Forest (busca em grade, só no treino)
grade = {'modelo__max_depth': [2, 3, None], 'modelo__min_samples_leaf': [1, 3, 5]}
busca = GridSearchCV(montar(RandomForestClassifier(n_estimators=200, random_state=SEED, n_jobs=-1)),
                     grade, cv=cv, scoring='accuracy', refit=True)
busca.fit(X_treino, y_treino)
acc_antes = tabela.loc[tabela['modelo'] == 'Random Forest', 'acuracia_media'].iloc[0]
print(f"{len(busca.cv_results_['params'])} combinações testadas. Melhor: {busca.best_params_}")
print(f'Acurácia da Random Forest: antes {br(acc_antes, 3)} -> depois {br(busca.best_score_, 3)}')
print('Nota: a nota da busca é OTIMISTA (escolhemos o melhor entre vários). A nota honesta virá do teste.')

r = cross_validate(busca.best_estimator_, X_treino, y_treino, cv=cv, scoring=metricas)
nome_rf = 'Random Forest ajustada'
pipelines[nome_rf] = busca.best_estimator_
tabela = pd.concat([tabela, pd.DataFrame([{
    'modelo': nome_rf, 'hiperparametros': str(busca.best_params_).replace('modelo__', ''), 'simplicidade': 6,
    **{f'{m}_media': r[f'test_{m}'].mean() for m in metricas},
    **{f'{m}_desvio': r[f'test_{m}'].std() for m in metricas}}])], ignore_index=True)

tabela.insert(0, 'id', range(1, len(tabela) + 1))
tabela.insert(1, 'data', date.today().isoformat())
tabela.to_csv(SAIDA / 'tabela_de_experimentos.csv', index=False)
mostrar(tabela[['id', 'modelo', 'hiperparametros', 'acuracia_media', 'acuracia_desvio', 'f1_media', 'recall_media']],
        'Tabela 4.3: tabela de experimentos (validação cruzada no treino)')

# %% [markdown]
# ### SUA VEZ · Etapa 4
# **4.1** Monte um pipeline com **k-NN com k = 7** (use `montar(KNeighborsClassifier(n_neighbors=7))`) e calcule a **acurácia média** na validação cruzada `cv` com o treino. Guarde em `ex4_acc_knn7`.
#
# **4.2** Aplique a **regra do desempate** à Tabela 4.3 (sem olhar o resultado da próxima célula): entre os modelos reais (sem o baseline), pegue o de maior acurácia média; todos que ficam **a menos de 1 desvio** dele empatam; escolha o **mais simples** (coluna `simplicidade`). Guarde o **nome** em `ex4_escolha`.

# %%
# RESOLUÇÃO 4.1 e 4.2
ex4_acc_knn7 = cross_val_score(montar(KNeighborsClassifier(n_neighbors=7)), X_treino, y_treino, cv=cv, scoring='accuracy').mean()
reais_ = tabela[~tabela['modelo'].str.startswith('Baseline')]
melhor_ = reais_.sort_values('acuracia_media', ascending=False).iloc[0]
empatados_ = reais_[reais_['acuracia_media'] >= melhor_['acuracia_media'] - melhor_['acuracia_desvio']]
ex4_escolha = empatados_.sort_values('simplicidade').iloc[0]['modelo']
print(round(ex4_acc_knn7, 3), ex4_escolha)

# %%
# 4.4 Escolha do modelo final pela REGRA DO DESEMPATE:
# modelos a menos de 1 desvio do melhor empatam; entre eles, o mais simples e explicável vence.
reais = tabela[~tabela['modelo'].str.startswith('Baseline')]
melhor = reais.sort_values('acuracia_media', ascending=False).iloc[0]
empatados = reais[reais['acuracia_media'] >= melhor['acuracia_media'] - melhor['acuracia_desvio']]
escolhido = empatados.sort_values('simplicidade').iloc[0]
modelo_final = pipelines[escolhido['modelo']]

print(f"Melhor nota: {melhor['modelo']} ({br(melhor['acuracia_media'], 3)} ± {br(melhor['acuracia_desvio'], 3)})")
print('Empatados (dentro de 1 desvio):', ', '.join(empatados['modelo']))
print(f"Modelo escolhido (o mais simples entre os empatados): {escolhido['modelo']}")
print('Lembrete: o desvio da validação cruzada mostra que diferenças pequenas entre modelos são ruído.')
conferir('4.1 acurácia do k-NN com k=7 (entre 0,85 e 1,00)', lambda: 0.85 <= ex4_acc_knn7 <= 1.0)
conferir('4.2 escolha pela regra do desempate', lambda: ex4_escolha == escolhido['modelo'])

# %%
# 4.5 Limiar de CONFIANÇA escolhido por VALIDAÇÃO CRUZADA no treino (não no teste).
# O modelo responde sozinho só quando a maior probabilidade for >= limiar; senão, encaminha ao botânico.
proba_cv = cross_val_predict(modelo_final, X_treino, y_treino, cv=cv, method='predict_proba')
classes = np.array(sorted(ESPECIES))
pred_cv = classes[proba_cv.argmax(axis=1)]
conf_cv = proba_cv.max(axis=1)

tab_lim = []
for lim in np.round(np.arange(0.40, 1.00, 0.05), 2):
    resp = conf_cv >= lim
    tab_lim.append({'limiar': lim, 'cobertura': resp.mean(),
                    'acerto_nas_respondidas': (pred_cv[resp] == y_treino.values[resp]).mean() if resp.any() else np.nan})
tab_lim = pd.DataFrame(tab_lim)
ok = tab_lim[tab_lim['acerto_nas_respondidas'] >= META_ACERTO_AUTO]
LIMIAR = float(ok['limiar'].min()) if len(ok) else 0.90   # o MENOR limiar que ainda cumpre o acerto mínimo (mais cobertura)
print(f'Limiar de confiança escolhido na validação cruzada: {br(LIMIAR, 2)}  (acerto mínimo nas respondidas: {br(META_ACERTO_AUTO, 2)})')
mostrar(tab_lim, 'Tabela 4.4: cobertura e acerto por limiar (validação cruzada no treino)')

# %% [markdown]
# ### Perguntas de discussão · Etapa 4
# - **D4.1** Por que usar **validação cruzada** e não uma única divisão treino/validação?
# - **D4.2** Dois modelos empatam dentro do desvio. Qual escolher e por quê?
# - **D4.3** Por que o limiar de confiança é escolhido com o **treino** (validação cruzada) e não com o teste?

# %% [markdown]
# ---
# ## Etapa 5 · Avaliação
#
# Agora, **uma única vez**, usamos o conjunto de **teste**, que o modelo nunca viu.
# Comparamos o resultado com o **critério de sucesso** definido na Etapa 1 e dizemos a verdade, mesmo que a meta não tenha sido atingida.

# %%
modelo_final.fit(X_treino, y_treino)                      # ajuste final com todo o treino
proba_teste = modelo_final.predict_proba(X_teste)
classes = modelo_final.classes_
pred_teste = classes[proba_teste.argmax(axis=1)]
conf_teste = proba_teste.max(axis=1)

n_teste = len(y_teste)
acertos = int((pred_teste == y_teste.values).sum())
acc = acertos / n_teste
ic_inf, ic_sup = ic_wilson(acertos, n_teste)
f1m = f1_score(y_teste, pred_teste, average='macro')
prec_e, rec_e, f1_e, sup_e = precision_recall_fscore_support(y_teste, pred_teste, labels=ESPECIES, zero_division=0)
por_especie = pd.DataFrame({'precisao': prec_e, 'recall': rec_e, 'f1': f1_e, 'flores_no_teste': sup_e}, index=ESPECIES)
por_especie['meta_recall'] = np.where(por_especie['recall'] >= META_RECALL, 'atingiu', 'NÃO atingiu')
cm = confusion_matrix(y_teste, pred_teste, labels=ESPECIES)
acc_base = max(y_teste.value_counts(normalize=True))

print(f"Modelo: {escolhido['modelo']}  ·  teste com {n_teste} flores")
print(f"Acurácia: {br(acc, 3)}  (meta >= {br(META_ACURACIA, 2)})  ->  {'ATINGIU' if acc >= META_ACURACIA else 'NÃO atingiu'}")
print(f"Intervalo de confiança de 95% para a acurácia: {br(ic_inf, 2)} a {br(ic_sup, 2)}  (com só {n_teste} flores, a incerteza é grande)")
print(f"F1 médio: {br(f1m, 3)} · baseline (chute fixo): {br(acc_base, 3)} · {acertos} acertos e {n_teste - acertos} erros")
print(f'UMA flor a mais ou a menos muda a acurácia em {br(100 / n_teste, 1)} pontos percentuais.')
mostrar(por_especie, 'Tabela 5.1: desempenho por espécie no teste', casas=3)
mostrar(pd.DataFrame(cm, index=[f'real: {e}' for e in ESPECIES], columns=[f'previu {e}' for e in ESPECIES]),
        'Tabela 5.2: matriz de confusão no teste')

# %%
# Regra de encaminhamento: o que acontece com o limiar de confiança escolhido na Etapa 4?
respondidas = conf_teste >= LIMIAR
n_resp = int(respondidas.sum())
acerto_resp = float((pred_teste[respondidas] == y_teste.values[respondidas]).mean()) if n_resp else float('nan')
erros_total = int((pred_teste != y_teste.values).sum())
erros_encaminhados = int(((pred_teste != y_teste.values) & ~respondidas).sum())
regra = pd.DataFrame({'valor': [br(LIMIAR, 2), str(n_resp), str(n_teste - n_resp), br(acerto_resp, 3), str(erros_total), str(erros_encaminhados)]},
                     index=['limiar de confiança', 'flores respondidas sozinhas', 'flores encaminhadas ao botânico',
                            'acerto nas respondidas', 'erros no total', 'erros que caíram no encaminhamento'])
mostrar(regra, 'Tabela 5.3: regra de encaminhamento aplicada no teste')

# %%
# Gráficos da avaliação: matriz de confusão e curvas ROC (uma contra as demais)
y_bin = label_binarize(y_teste, classes=list(classes))
auc_macro = roc_auc_score(y_bin, proba_teste, average='macro')
fig, ax = plt.subplots(1, 2, figsize=(11.5, 4.6))
ConfusionMatrixDisplay.from_predictions(y_teste, pred_teste, labels=ESPECIES, cmap='Blues', ax=ax[0], colorbar=False)
ax[0].set_title('Matriz de confusão no teste', loc='left'); ax[0].grid(False)
ax[0].set_xlabel('O que o modelo previu'); ax[0].set_ylabel('O que a flor era')
for k, e in enumerate(classes):
    fpr, tpr, _ = roc_curve(y_bin[:, k], proba_teste[:, k])
    ax[1].plot(fpr, tpr, lw=[3.2, 2.4, 1.6][k], ls=['-', '--', ':'][k], color=COR_ESPECIE[e], label=f'{e} (AUC = {br(roc_auc_score(y_bin[:, k], proba_teste[:, k]), 2)})')
ax[1].plot([0, 1], [0, 1], ls='--', color=CINZA, label='Palpite aleatório')
ax[1].set_xlabel('Taxa de alarmes falsos'); ax[1].set_ylabel('Taxa de acertos da espécie')
ax[1].set_title('Curvas ROC no teste (uma espécie contra as outras)', loc='left'); ax[1].legend(loc='lower right')
plt.tight_layout()
plt.savefig(SAIDA / '02_avaliacao.png', bbox_inches='tight')
plt.show()
print(f'AUC médio das 3 espécies: {br(auc_macro, 3)}')

# %%
# Interpretação: importância por permutação (queda da acurácia ao embaralhar cada medida, no teste)
perm = permutation_importance(modelo_final, X_teste, y_teste, scoring='accuracy', n_repeats=30, random_state=SEED)
imp = pd.Series(perm.importances_mean, index=FEATS).sort_values()
desvio = pd.Series(perm.importances_std, index=FEATS)[imp.index]

fig, ax = plt.subplots(figsize=(8, 3.8))
ax.barh(imp.index, imp.values, xerr=desvio.values, color=AZUL, alpha=.9, ecolor=CINZA)
ax.set_xlabel('Queda da acurácia ao embaralhar a medida')
ax.set_title('O que mais pesa na previsão (importância por permutação)', loc='left')
plt.tight_layout()
plt.savefig(SAIDA / '03_importancia.png', bbox_inches='tight')
plt.show()
top2 = list(imp.sort_values(ascending=False).index[:2])
print('Medidas que mais pesam:', ', '.join(top2))
print('Cuidado: importância mostra o que o MODELO usa; não prova que a medida CAUSA a diferença entre as espécies.')

# %%
# Análise de erros: quais flores o modelo errou, e eram casos duvidosos?
res = X_teste.copy()
res['real'], res['previsto'], res['confianca'] = y_teste.values, pred_teste, conf_teste
res['encaminhada'] = np.where(res['confianca'] < LIMIAR, 'sim', 'não')
erros = res[res['real'] != res['previsto']]
print(f'{len(erros)} erro(s) em {n_teste} flores.')
if len(erros):
    mostrar(erros.reset_index(drop=True), 'Tabela 5.4: flores classificadas errado', casas=2)
    print('Pares confundidos:', ', '.join(sorted({f"{a} -> {b}" for a, b in zip(erros['real'], erros['previsto'])})))
else:
    print('Nenhum erro neste teste, mas isso NÃO prova que o modelo é perfeito (teste pequeno).')
duvidosas = res[res['confianca'] < LIMIAR]
print(f'{len(duvidosas)} flor(es) com confiança abaixo de {br(LIMIAR, 2)} iriam ao botânico.')

# %% [markdown]
# ### SUA VEZ · Etapa 5
# Use a **matriz de confusão** (`cm`, Tabela 5.2; linhas = espécie real, colunas = previsão, na ordem setosa, versicolor, virginica).
#
# **5.1** Calcule à mão o **recall da virginica** (acertos da virginica ÷ total de virginicas no teste). Guarde em `ex5_recall_virginica`.
#
# **5.2** Calcule a **precisão da virginica** (acertos da virginica ÷ tudo que o modelo chamou de virginica). Guarde em `ex5_precisao_virginica`.
#
# **5.3** O projeto **atingiu a meta completa** (acurácia e recall de cada espécie)? Guarde `True` ou `False` em `ex5_atingiu`.

# %%
# RESOLUÇÃO 5.1 a 5.3
ex5_recall_virginica = cm[2, 2] / cm[2, :].sum()
ex5_precisao_virginica = cm[2, 2] / cm[:, 2].sum()
ex5_atingiu = bool(acc >= META_ACURACIA and (por_especie['recall'] >= META_RECALL).all())
print(round(ex5_recall_virginica, 3), round(ex5_precisao_virginica, 3), ex5_atingiu)

# %%
conferir('5.1 recall da virginica', lambda: abs(ex5_recall_virginica - por_especie.loc['virginica', 'recall']) < 0.001)
conferir('5.2 precisão da virginica', lambda: abs(ex5_precisao_virginica - por_especie.loc['virginica', 'precisao']) < 0.001)
conferir('5.3 veredito sobre a meta completa',
         lambda: ex5_atingiu == bool(acc >= META_ACURACIA and (por_especie['recall'] >= META_RECALL).all()))

# %% [markdown]
# ### Perguntas de discussão · Etapa 5
# - **D5.1** Por que o teste é aberto **uma única vez**? O que acontece se olharmos várias vezes e ajustarmos o modelo?
# - **D5.2** Como interpretar o **intervalo de confiança** da acurácia? A meta foi atingida com segurança?
# - **D5.3** A importância por permutação prova que a pétala "causa" a espécie? Por quê?

# %% [markdown]
# ---
# ## Etapa 6 · Comunicação
#
# Um bom resultado só ajuda se as pessoas certas o **entendem** e sabem **até onde ele vale**.
# Geramos abaixo um resumo de até 5 linhas para o **público não técnico**, com os números reais desta execução,
# e salvamos os arquivos do projeto.

# %%
rec_min = por_especie['recall'].min()
atingiu = bool(acc >= META_ACURACIA and rec_min >= META_RECALL)
resumo = [
    'Criamos um modelo que identifica a espécie de uma flor de íris (setosa, versicolor ou virginica) a partir de quatro medidas.',
    'Ele apoia a rotulagem: quando a confiança é baixa, a flor vai para conferência de um botânico.',
    f'No teste com {n_teste} flores, o modelo acertou {acertos} ({br(100 * acc, 0)}%) e errou {n_teste - acertos}.',
    ('Atingimos a meta definida (acurácia mínima de {} e recall mínimo de {} em cada espécie).'.format(br(META_ACURACIA, 2), br(META_RECALL, 2))
     if atingiu else
     'Não atingimos toda a meta (acurácia mínima de {} e recall mínimo de {} em cada espécie).'.format(br(META_ACURACIA, 2), br(META_RECALL, 2))),
    f'Use como apoio, só para estas três espécies; com {n_teste} flores no teste, a acurácia pode variar de {br(100 * ic_inf, 0)}% a {br(100 * ic_sup, 0)}%.',
]
limites = [
    'Só vale para as 3 espécies da base; uma flor de outra espécie receberá, mesmo assim, um destes três rótulos.',
    f'Teste pequeno ({n_teste} flores): uma flor muda a acurácia em {br(100 / n_teste, 1)} pontos percentuais.',
    'Versicolor e virginica são parecidas: é onde estão os erros e as dúvidas.',
    'Importância das medidas não é causa: não use para explicar "por que" uma flor é de uma espécie.',
    'Se as flores vierem de outro lugar ou de outro medidor, é preciso reavaliar o modelo.',
]
texto = ['# Resumo para o público não técnico', ''] + [f'{k}. {linha}' for k, linha in enumerate(resumo, 1)]
texto += ['', '## Limitações e riscos', ''] + [f'- {x}' for x in limites]
texto += ['', '## Números da execução (para a equipe técnica)', '',
          f"- Modelo: {escolhido['modelo']} · limiar de confiança {br(LIMIAR, 2)} · semente {SEED}",
          f"- Validação cruzada (treino): acurácia {br(escolhido['acuracia_media'], 3)} ± {br(escolhido['acuracia_desvio'], 3)}",
          f'- Teste: acurácia {br(acc, 3)} (IC 95%: {br(ic_inf, 2)} a {br(ic_sup, 2)}) · F1 médio {br(f1m, 3)} · AUC médio {br(auc_macro, 3)}',
          f"- Ambiente: Python {platform.python_version()} · scikit-learn {sklearn.__version__}"]
(SAIDA / 'resumo_para_o_gestor.md').write_text('\n'.join(texto), encoding='utf8')
joblib.dump(modelo_final, SAIDA / 'modelo_final.joblib')
res.to_csv(SAIDA / 'previsoes_no_teste.csv', index=False)

print('\n'.join(texto))

# %%
# Reprodutibilidade: como usar o modelo salvo com flores novas
carregado = joblib.load(SAIDA / 'modelo_final.joblib')
novas = pd.DataFrame([
    {'comp_sepala': 5.0, 'larg_sepala': 3.4, 'comp_petala': 1.5, 'larg_petala': 0.2},
    {'comp_sepala': 6.0, 'larg_sepala': 2.9, 'comp_petala': 4.5, 'larg_petala': 1.5},
    {'comp_sepala': 6.3, 'larg_sepala': 2.8, 'comp_petala': 5.1, 'larg_petala': 1.5},
    {'comp_sepala': 7.0, 'larg_sepala': 3.1, 'comp_petala': 5.8, 'larg_petala': 2.1}])
p_novas = carregado.predict_proba(novas[FEATS])
novas['previsao'] = carregado.classes_[p_novas.argmax(axis=1)]
novas['confianca'] = p_novas.max(axis=1)
novas['decisao'] = np.where(novas['confianca'] >= LIMIAR, 'rotular sozinho', 'encaminhar ao botânico')
mostrar(novas, 'Tabela 6.1: flores novas classificadas pelo modelo salvo', casas=2)
print('Arquivos salvos em:', SAIDA.resolve())
for arq in sorted(SAIDA.iterdir()):
    print(' -', arq.name)
# No Colab, para baixar tudo de uma vez, tire o "#" das linhas abaixo:
# !zip -qr saida_ciclo_iris.zip saida_ciclo_iris
# from google.colab import files; files.download('saida_ciclo_iris.zip')

# %% [markdown]
# ### SUA VEZ · Etapa 6
# **6.1** Use o modelo salvo (`carregado`) para classificar uma flor nova com **sépala 5,9 × 3,0 cm e pétala 5,1 × 1,8 cm**
# (comp_sepala, larg_sepala, comp_petala, larg_petala). Guarde o **nome da espécie** em `ex6_especie`.
#
# **6.2** Escreva, em **uma frase**, a limitação do projeto que você explicaria a um gestor. Guarde o texto em `ex6_limitacao`.

# %%
# RESOLUÇÃO 6.1 e 6.2
flor = pd.DataFrame([{'comp_sepala': 5.9, 'larg_sepala': 3.0, 'comp_petala': 5.1, 'larg_petala': 1.8}])
ex6_especie = carregado.predict(flor[FEATS])[0]
ex6_limitacao = ('O teste tem só 30 flores, então a acurácia real pode ser bem diferente da medida, e o modelo '
                 'só conhece estas três espécies.')
print(ex6_especie)

# %%
flor_ref = pd.DataFrame([{'comp_sepala': 5.9, 'larg_sepala': 3.0, 'comp_petala': 5.1, 'larg_petala': 1.8}])
conferir('6.1 espécie da flor nova', lambda: ex6_especie == carregado.predict(flor_ref[FEATS])[0])
conferir('6.2 limitação escrita (pelo menos 30 caracteres)', lambda: len(str(ex6_limitacao).strip()) >= 30)

# %% [markdown]
# ### Perguntas de discussão · Etapa 6
# - **D6.1** Quais **três limitações** você incluiria no resumo para o gestor?
# - **D6.2** Que informação a professora/o gestor precisa para **reproduzir** o seu resultado em outra máquina?

# %% [markdown]
# ---
# ## Referências
#
# **Metodologia do ciclo de vida**
# - CHAPMAN, P. et al. **CRISP-DM 1.0: step-by-step data mining guide.** SPSS Inc., 2000.
# - GÉRON, A. **Hands-On Machine Learning with Scikit-Learn, Keras, and TensorFlow.** 3. ed. Sebastopol: O'Reilly Media, 2022.
# - HASTIE, T.; TIBSHIRANI, R.; FRIEDMAN, J. **The Elements of Statistical Learning.** 2. ed. New York: Springer, 2009.
#
# **Dados**
# - FISHER, R. A. The use of multiple measurements in taxonomic problems. **Annals of Eugenics**, v. 7, n. 2, p. 179-188, 1936.
# - ANDERSON, E. The irises of the Gaspé Peninsula. **Bulletin of the American Iris Society**, v. 59, p. 2-5, 1935.
# - DUA, D.; GRAFF, C. **UCI Machine Learning Repository: Iris Data Set.** Irvine: University of California, 2019. <https://archive.ics.uci.edu/dataset/53/iris>
#
# **Bibliotecas Python**
# - PEDREGOSA, F. et al. Scikit-learn: machine learning in Python. **Journal of Machine Learning Research**, v. 12, p. 2825-2830, 2011.
# - HARRIS, C. R. et al. Array programming with NumPy. **Nature**, v. 585, p. 357-362, 2020.
# - MCKINNEY, W. Data structures for statistical computing in Python. In: **Proceedings of the 9th Python in Science Conference**, 2010. p. 56-61.
# - HUNTER, J. D. Matplotlib: a 2D graphics environment. **Computing in Science & Engineering**, v. 9, n. 3, p. 90-95, 2007.
#
# **Documentação (conferir a versão instalada)**
# - Scikit-learn, *User Guide*: <https://scikit-learn.org/stable/user_guide.html>
# - Scikit-learn, *Pipelines and composite estimators*: <https://scikit-learn.org/stable/modules/compose.html>
# - Scikit-learn, *Cross-validation*: <https://scikit-learn.org/stable/modules/cross_validation.html>
# - Scikit-learn, *Metrics and scoring*: <https://scikit-learn.org/stable/modules/model_evaluation.html>
# - Google Colaboratory: <https://colab.research.google.com>
#
# **Legislação**
# - BRASIL. **Lei nº 13.709, de 14 de agosto de 2018** (Lei Geral de Proteção de Dados Pessoais, LGPD).
#
# > **Aviso:** os dados são de flores (sem dados pessoais) e o material é didático. Não use este modelo para decisões reais sem nova validação.

# %% [markdown]
# ---
# # GABARITO FINAL · Professor(a)
#
# > **Uso exclusivo da professora.** As respostas abaixo são **geradas com os números reais da execução**
# > (semente 42), então batem com as tabelas e figuras acima. Os exercícios **SUA VEZ** já estão resolvidos
# > nas células de resolução de cada etapa.

# %%
# GABARITO · Respostas das perguntas de discussão (com os números desta execução)
def bloco(titulo, linhas):
    print('=' * 100); print(titulo); print('=' * 100)
    for l in linhas:
        print(l); print()

n_out = outliers.set_index('medida')['candidatos_a_outlier']
corr_pet = df_bruto['comp_petala'].corr(df_bruto['larg_petala'])
dif_extremos = com.mean() - sem.mean()

bloco('ETAPA 1', [
    'D1.1  A meta é escrita ANTES para não "ajustar a meta ao resultado" (viés de confirmação). Ela orienta a métrica, o limiar '
    'e permite dizer com honestidade se o projeto deu certo. Pontos esperados: antes de treinar; mensurável (acurácia >= 0,93; recall >= 0,90 por espécie).',
    'D1.2  Aqui a acurácia é boa porque as 3 classes são iguais (baseline = 1/3). Se uma espécie fosse rara (por exemplo, 5%), '
    'chutar sempre a comum acertaria cerca de 95% sem encontrar nenhuma flor da rara; seriam necessários recall e F1 por classe.',
])
bloco('ETAPA 2', [
    f'D2.1  Mantivemos {n_dup} linhas repetidas: não há identificador, as medidas têm resolução de 0,1 cm e flores diferentes podem coincidir. '
    'Seriam erro em uma base com identificador único (cadastro de clientes, pedidos), onde o mesmo id repetido é um registro lançado duas vezes e '
    'dá peso extra a uma pessoa/evento (e, pior, pode cair no treino e no teste ao mesmo tempo).',
    f"D2.2  Candidatos a outlier (regra 1,5 x IQR): " + ', '.join(f'{c} = {int(n_out[c])}' for c in FEATS) + '. '
    f'Nenhuma medida está fora da faixa biológica plausível ({impossiveis} impossíveis): são flores reais, grandes ou pequenas. '
    f'Mantidos. O experimento 4.2 confirma: diferença de acurácia {br(dif_extremos, 3)} (menor que o desvio da validação cruzada).',
    f"D2.3  versicolor e virginica: as médias de comp_petala são {br(medias.loc['versicolor', 'comp_petala'], 2)} e "
    f"{br(medias.loc['virginica', 'comp_petala'], 2)} cm (setosa: {br(medias.loc['setosa', 'comp_petala'], 2)} cm). "
    'O gráfico de dispersão das sépalas mostra as duas misturadas; o das pétalas mostra um pequeno cruzamento entre elas. A setosa fica isolada.',
])
bloco('ETAPA 3', [
    'D3.1  Vazamento = calcular média, desvio ou mediana com TODAS as flores, inclusive as do teste: o teste influencia a transformação '
    'do treino e a nota fica otimista. O Pipeline chama fit só com o treino (e, na validação cruzada, só com as dobras de treino); no teste usa apenas transform.',
    f"D3.2  stratify=y mantém as proporções: treino {prop['treino'].astype(int).to_dict()} e teste {prop['teste'].astype(int).to_dict()}. Sem isso, um sorteio poderia "
    'montar um teste sem alguma espécie, sobretudo com apenas 30 flores.',
    f'D3.3  Uma flor em {n_teste} muda a acurácia em {br(100 / n_teste, 1)} pontos percentuais.',
])
bloco('ETAPA 4', [
    'D4.1  Uma única divisão depende do sorteio (a validação teria só 24 a 30 flores). Na validação cruzada de 5 dobras todas as flores do treino '
    'servem uma vez de validação e o desvio mostra a variação da nota.',
    f"D4.2  Melhor nota: {melhor['modelo']} ({br(melhor['acuracia_media'], 3)} ± {br(melhor['acuracia_desvio'], 3)}). Empatados a menos de 1 desvio: "
    f"{', '.join(empatados['modelo'])}. Escolhido: {escolhido['modelo']}, o mais simples. Simplicidade significa mais fácil de explicar, mais rápido "
    'e com menos risco de memorizar o treino; diferenças dentro do desvio são ruído.',
    f'D4.3  O limiar ({br(LIMIAR, 2)}) foi escolhido na validação cruzada do treino. Se fosse escolhido no teste, o teste deixaria de ser independente '
    '(uma decisão do projeto passaria a depender dele) e a nota final seria otimista.',
])
bloco('ETAPA 5', [
    'D5.1  Cada vez que olhamos o teste e mudamos algo, "treinamos" no teste: ele vira mais um conjunto de validação e a nota final deixa de ser honesta.',
    f'D5.2  Acurácia {br(acc, 3)} com IC de 95% de {br(ic_inf, 2)} a {br(ic_sup, 2)}. ' +
    ('O limite inferior está abaixo da meta: não dá para afirmar com segurança que a meta foi atingida (nesta execução ela foi cumprida por margem mínima: uma flor a menos já a faria falhar); é preciso mais flores no teste.'
     if ic_inf < META_ACURACIA else
     'O limite inferior já cumpre a meta: há segurança estatística razoável.'),
    f'D5.3  Não. A importância mostra o que o MODELO usa. As medidas das pétalas são muito correlacionadas entre si (r = {br(corr_pet, 2)}), '
    'então a importância se divide entre elas; causa exigiria estudo botânico, não só um modelo preditivo. '
    f"As mais importantes nesta execução: {', '.join(top2)}.",
])
bloco('ETAPA 6', [
    'D6.1  Três limitações possíveis (use as da lista "Limitações e riscos"): ' + ' | '.join(limites[:3]),
    'D6.2  Semente (42), versões das bibliotecas, o arquivo de dados (iris.csv) e o diário de transformações, o código do notebook e o modelo salvo (modelo_final.joblib) '
    'com a tabela de experimentos. Tudo isso foi gravado na pasta saida_ciclo_iris.',
])

# %%
# GABARITO · QUADRO DE CONFERÊNCIA: testes automáticos (assert) dos números do ciclo
import json
ESPERADO = {'modelo_escolhido': 'Regressão Logística', 'acuracia_cv': 0.958, 'acuracia_teste': 0.933, 'limiar': 0.6, 'erros_teste': 2}     # valores de referência desta execução (semente 42; scikit-learn 1.9)

def teste(descricao, condicao, valor=''):
    return {'verificação': descricao, 'valor obtido': str(valor), 'resultado': 'OK' if bool(condicao) else 'FALHOU'}

prop_ok = (prop['treino'] == 40).all() and (prop['teste'] == 10).all()
base_cv = tabela.loc[tabela['modelo'].str.startswith('Baseline'), 'acuracia_media'].iloc[0]
reais_cv = tabela[~tabela['modelo'].str.startswith('Baseline')]['acuracia_media']
checagens = [
    teste('Etapa 2: base com 150 linhas e 5 colunas', df_bruto.shape == (150, 5), df_bruto.shape),
    teste('Etapa 2: 50 flores de cada espécie', (df_bruto['especie'].value_counts() == 50).all()),
    teste('Etapa 2: 3 linhas duplicadas, 0 ausentes, 0 medidas impossíveis', (n_dup, int(df_bruto.isna().sum().sum()), impossiveis) == (3, 0, 0), (n_dup, 0, impossiveis)),
    teste('Etapa 2: correlação das pétalas entre 0,95 e 0,97', 0.95 <= corr_pet <= 0.97, br(corr_pet, 3)),
    teste('Etapa 3: treino 120 e teste 30 flores', (len(X_treino), len(X_teste)) == (120, 30), (len(X_treino), len(X_teste))),
    teste('Etapa 3: 40 de cada espécie no treino e 10 no teste', prop_ok),
    teste('Etapa 4: baseline da validação cruzada próximo de 1/3', abs(base_cv - 1/3) < 0.01, br(base_cv, 3)),
    teste('Etapa 4: todos os modelos reais com acurácia de CV >= 0,90', (reais_cv >= 0.90).all(), br(reais_cv.min(), 3)),
    teste('Etapa 4: modelo escolhido está entre os empatados', escolhido['modelo'] in set(empatados['modelo']), escolhido['modelo']),
    teste('Etapa 4: limiar de confiança entre 0,40 e 0,95', 0.40 <= LIMIAR <= 0.95, br(LIMIAR, 2)),
    teste('Etapa 5: matriz de confusão soma 30 flores', int(cm.sum()) == 30, int(cm.sum())),
    teste('Etapa 5: acurácia do teste acima do baseline e >= 0,85', acc > acc_base and acc >= 0.85, br(acc, 3)),
    teste('Etapa 5: IC de 95% contém a acurácia', ic_inf <= acc <= ic_sup, f'{br(ic_inf, 2)} a {br(ic_sup, 2)}'),
    teste('Etapa 5: setosa com recall 1,00 (espécie isolada)', por_especie.loc['setosa', 'recall'] == 1.0, br(por_especie.loc['setosa', 'recall'], 2)),
    teste('Etapa 6: modelo salvo reproduz as previsões do teste',
          (carregado.predict(X_teste) == pred_teste).all()),
    teste('Etapa 6: arquivos do projeto salvos',
          all((SAIDA / a).exists() for a in ['dicionario_de_dados.csv', 'diario_de_transformacoes.csv', 'tabela_de_experimentos.csv',
                                              'resumo_para_o_gestor.md', 'modelo_final.joblib', '01_exploracao.png',
                                              '02_avaliacao.png', '03_importancia.png'])),
]
# comparação com os valores de referência (tolerância de 1 flor no teste, 0,02 na validação cruzada)
if ESPERADO:
    checagens += [
        teste('Referência: modelo escolhido', escolhido['modelo'] == ESPERADO['modelo_escolhido'], escolhido['modelo']),
        teste('Referência: acurácia no teste (±1 flor)', abs(acc - ESPERADO['acuracia_teste']) <= 1 / n_teste + 1e-9, br(acc, 3)),
        teste('Referência: acurácia de CV do escolhido (±0,02)', abs(escolhido['acuracia_media'] - ESPERADO['acuracia_cv']) <= 0.02, br(escolhido['acuracia_media'], 3)),
        teste('Referência: limiar de confiança (±0,10)', abs(LIMIAR - ESPERADO['limiar']) <= 0.10, br(LIMIAR, 2)),
        teste('Referência: erros no teste (±1)', abs((n_teste - acertos) - ESPERADO['erros_teste']) <= 1, n_teste - acertos),
    ]
quadro = pd.DataFrame(checagens)
mostrar(quadro, 'Quadro de conferência do gabarito')
falhas = quadro[quadro['resultado'] != 'OK']
assert falhas.empty, f'{len(falhas)} verificação(ões) falharam: {list(falhas["verificação"])}'
print(f'Todas as {len(quadro)} verificações passaram.')

# valores desta execução (usados para atualizar ESPERADO quando o curso mudar de versão)
valores = {'modelo_escolhido': escolhido['modelo'], 'acuracia_cv': round(float(escolhido['acuracia_media']), 3),
           'acuracia_teste': round(float(acc), 3), 'limiar': float(LIMIAR), 'erros_teste': int(n_teste - acertos),
           'ic_inf': round(float(ic_inf), 3), 'ic_sup': round(float(ic_sup), 3), 'n_dup': int(n_dup),
           'outliers': {c: int(n_out[c]) for c in FEATS}, 'correlacao_petalas': round(float(corr_pet), 3),
           'cv_tabela': {r['modelo']: [round(float(r['acuracia_media']), 3), round(float(r['acuracia_desvio']), 3)] for _, r in tabela.iterrows()},
           'recall_por_especie': {e: round(float(v), 3) for e, v in por_especie['recall'].items()},
           'cm': cm.tolist(), 'respondidas': int(n_resp), 'auc_macro': round(float(auc_macro), 3),
           'importancia': {k: round(float(v), 3) for k, v in imp.items()},
           'dif_extremos': round(float(dif_extremos), 4), 'ex4_acc_knn7': round(float(ex4_acc_knn7), 3),
           'ex5': [round(float(ex5_recall_virginica), 3), round(float(ex5_precisao_virginica), 3), bool(ex5_atingiu)],
           'ex6_especie': str(ex6_especie), 'ex3_mediana': float(ex3_mediana)}
(SAIDA / '_valores_execucao.json').write_text(json.dumps(valores, ensure_ascii=False, indent=1), encoding='utf8')

# %% [markdown]
# ### Sugestão de pontuação (proposta; ajuste ao seu critério)
#
# | Etapa | Exercícios SUA VEZ | Pontos |
# |:-:|---|:-:|
# | 1 | 1.1 baseline · 1.2 tipo de problema | 10 |
# | 2 | 2.1 duplicadas · 2.2 espécie · 2.3 correlação | 15 |
# | 3 | 3.1 tamanhos · 3.2 mediana do treino | 15 |
# | 4 | 4.1 acurácia do k-NN · 4.2 regra do desempate | 25 |
# | 5 | 5.1 recall · 5.2 precisão · 5.3 veredito da meta | 25 |
# | 6 | 6.1 flor nova · 6.2 limitação | 10 |
# | | **Total** | **100** |
#
# As perguntas de discussão (D1.1 a D6.2) podem valer pontos extras ou compor a avaliação oral.
