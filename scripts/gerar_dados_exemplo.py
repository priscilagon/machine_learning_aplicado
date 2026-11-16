"""Gera data/exemplo/dados.csv, base sintética usada nas aulas 3, 4 e 5.

A base é fictícia (nenhuma pessoa real). Tem ausentes em idade e renda e alguns
valores extremos de renda de propósito, para praticar a limpeza de dados.
Execute na raiz do repositório:  python scripts/gerar_dados_exemplo.py
"""
from pathlib import Path
import numpy as np
import pandas as pd

rng = np.random.default_rng(42)
n = 200
cidade = rng.choice(["Manaus", "Parintins", "Itacoatiara", "Manacapuru"], size=n, p=[0.55, 0.15, 0.15, 0.15])
idade = np.clip(rng.normal(38, 11, n).round(), 18, 70)
renda = rng.lognormal(mean=8.0, sigma=0.45, size=n).round(2)
escore = 0.0006 * (renda - 3000) - 0.02 * (idade - 38) + np.where(cidade == "Manaus", 0.5, 0.0)
comprou = (rng.random(n) < 1 / (1 + np.exp(-escore))).astype(int)

df = pd.DataFrame({"idade": idade, "renda": renda, "cidade": cidade, "comprou": comprou})
df.loc[rng.choice(n, 16, replace=False), "idade"] = np.nan      # ~8% ausentes
df.loc[rng.choice(n, 20, replace=False), "renda"] = np.nan      # ~10% ausentes
df.loc[rng.choice(n, 4, replace=False), "renda"] = [58000.0, 61500.0, 72000.0, 90000.0]   # outliers

saida = Path(__file__).resolve().parents[1] / "data" / "exemplo" / "dados.csv"
saida.parent.mkdir(parents=True, exist_ok=True)
df.to_csv(saida, index=False)
print("gerado:", saida, df.shape, "| ausentes:", df.isna().sum().to_dict(), "| comprou=1:", int(df.comprou.sum()))
