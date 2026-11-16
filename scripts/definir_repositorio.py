"""Ajusta os botões "Abrir no Colab" para o endereço real do repositório no GitHub.

  python scripts/definir_repositorio.py DONO/REPOSITORIO [pasta]

Exemplos:
  python scripts/definir_repositorio.py minha-escola/ml-aplicado-cetam
  python scripts/definir_repositorio.py minha-escola/ml-aplicado-cetam-aluno ../ml-aplicado-cetam-aluno

Troca o trecho  colab.research.google.com/github/<dono>/<repo>/blob/<ramo>/  em todos os .md
(também aceita o texto SEU-USUARIO-OU-ORG/ml-aplicado-cetam usado como marcador). Pode ser repetido.
Sem o argumento "pasta", usa a raiz deste repositório.
"""
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
IGNORAR = {".git", ".venv", "venv", "__pycache__", ".pytest_cache", "node_modules"}
COLAB = re.compile(r"(colab\.research\.google\.com/github/)[^/\s)]+/[^/\s)]+(/blob/)")
REPO_VALIDO = re.compile(r"^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$")


def definir(repositorio, pasta=RAIZ):
    pasta = Path(pasta)
    alterados = []
    for md in pasta.rglob("*.md"):
        if any(p in IGNORAR for p in md.parts):
            continue
        texto = md.read_text(encoding="utf8")
        novo = COLAB.sub(rf"\g<1>{repositorio}\g<2>", texto)
        if novo != texto:
            md.write_text(novo, encoding="utf8")
            alterados.append(md.relative_to(pasta))
    return alterados


if __name__ == "__main__":
    if len(sys.argv) < 2 or not REPO_VALIDO.match(sys.argv[1]):
        sys.exit(__doc__)
    pasta = Path(sys.argv[2]) if len(sys.argv) > 2 else RAIZ
    if not pasta.is_dir():
        sys.exit(f"Pasta não encontrada: {pasta}")
    arquivos = definir(sys.argv[1], pasta)
    for a in arquivos:
        print("  atualizado:", a)
    print(f"{len(arquivos)} arquivo(s) com botões do Colab apontando para github.com/{sys.argv[1]}")
