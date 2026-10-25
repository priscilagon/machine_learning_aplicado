"""Leitura dos dados do projeto."""
import pandas as pd

from .config import DADOS_BRUTOS


def carregar_csv(nome_arquivo, **kwargs):
    """Lê um CSV de data/raw. Passe sep=';', decimal=',' ou encoding='latin-1' se necessário."""
    caminho = DADOS_BRUTOS / nome_arquivo
    if not caminho.exists():
        raise FileNotFoundError(
            f"Arquivo não encontrado: {caminho}. Veja data/README.md para saber como obter os dados."
        )
    return pd.read_csv(caminho, **kwargs)
