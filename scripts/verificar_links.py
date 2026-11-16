"""Verifica links relativos em arquivos .md. Uso: python scripts/verificar_links.py [pasta]
Sai com código 1 se houver link quebrado."""
import re
import sys
from pathlib import Path

LINK = re.compile(r"\]\(([^)\s]+)\)")


def links_quebrados(raiz):
    raiz = Path(raiz)
    quebrados = []
    for md in raiz.rglob("*.md"):
        if any(p in {".git", ".venv", "node_modules"} for p in md.parts):
            continue
        texto = md.read_text(encoding="utf8")
        texto = re.sub(r"```.*?```", "", texto, flags=re.S)  # ignora blocos de código
        for alvo in LINK.findall(texto):
            if alvo.startswith(("http://", "https://", "mailto:", "#")):
                continue
            caminho = alvo.split("#")[0]
            if caminho and not (md.parent / caminho).exists():
                quebrados.append((md.relative_to(raiz), alvo))
    return quebrados


if __name__ == "__main__":
    pasta = sys.argv[1] if len(sys.argv) > 1 else Path(__file__).resolve().parents[1]
    ruins = links_quebrados(pasta)
    for arq, alvo in ruins:
        print(f"LINK QUEBRADO em {arq}: {alvo}")
    print("links ok" if not ruins else f"{len(ruins)} link(s) quebrado(s)")
    sys.exit(1 if ruins else 0)
