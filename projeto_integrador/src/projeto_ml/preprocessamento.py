"""Pré-processamento em Pipeline (evita vazamento de dados)."""
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler


def montar_preprocessador(colunas_numericas, colunas_categoricas, estrategia_numerica="median"):
    """Imputa e padroniza as numéricas; imputa (moda) e aplica one-hot nas categóricas.

    Use dentro de um Pipeline com o modelo: o `fit` acontece só nos dados de treino.
    """
    numericas = Pipeline([
        ("imputador", SimpleImputer(strategy=estrategia_numerica)),
        ("escala", StandardScaler()),
    ])
    categoricas = Pipeline([
        ("imputador", SimpleImputer(strategy="most_frequent")),
        ("onehot", OneHotEncoder(handle_unknown="ignore")),
    ])
    return ColumnTransformer([
        ("num", numericas, list(colunas_numericas)),
        ("cat", categoricas, list(colunas_categoricas)),
    ])
