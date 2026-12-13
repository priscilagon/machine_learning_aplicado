"""Gera cópias derivadas do repositório completo.

  python scripts/exportar.py aluno [destino]             versão do estudante (sem gabarito)
  python scripts/exportar.py template-projeto [destino]  modelo do projeto integrador (repositório de equipe)

Se o destino já existir e não estiver vazio, o script para (nada é sobrescrito).
"""
import re
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verificar_links import links_quebrados  # noqa: E402

RAIZ = Path(__file__).resolve().parents[1]
# Caminhos que NÃO vão para a versão do estudante (ajuste aqui se precisar).
# "slides": os decks trazem o gabarito e as notas do professor em todos os slides.
# "gabarito_oficial" e "professor" (docs/professor) são só da professora.
EXCLUIR_ALUNO = {".git", ".venv", "venv", "__pycache__", ".pytest_cache", ".ipynb_checkpoints", "gabarito_oficial", "professor", "slides"}
EXCLUIR_BASE = {".git", ".venv", "venv", "__pycache__", ".pytest_cache", ".ipynb_checkpoints"}
BLOCO_PROF = re.compile(r"[ \t]*<!-- PROFESSOR:INICIO -->.*?<!-- PROFESSOR:FIM -->[ \t]*\n?", re.S)

CI_TEMPLATE = """name: CI

on:
  push:
  pull_request:

jobs:
  testes:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
          cache: pip
      - run: pip install -r requirements.txt
      - run: pytest -q
"""


def preparar_destino(destino):
    destino = Path(destino).resolve()
    if destino.exists() and any(destino.iterdir()):
        sys.exit(f"Destino já existe e não está vazio: {destino}")
    return destino


def copiar(origem, destino, excluir):
    shutil.copytree(origem, destino, dirs_exist_ok=True,
                    ignore=lambda d, nomes: [n for n in nomes if n in excluir])


def remover_blocos_professor(destino):
    for md in destino.rglob("*.md"):
        t = md.read_text(encoding="utf8")
        novo = BLOCO_PROF.sub("", t)
        if novo != t:
            md.write_text(novo, encoding="utf8")


def relatar(destino):
    ruins = links_quebrados(destino)
    for arq, alvo in ruins:
        print(f"  ATENÇÃO: link quebrado em {arq}: {alvo}")
    print("Links conferidos:", "ok" if not ruins else f"{len(ruins)} quebrado(s), revise antes de publicar")


def aluno(destino):
    destino = preparar_destino(destino)
    copiar(RAIZ, destino, EXCLUIR_ALUNO)
    remover_blocos_professor(destino)
    # scripts que só fazem sentido no repositório completo
    (destino / "scripts" / "exportar.py").unlink(missing_ok=True)
    (destino / "tests" / "test_gabarito.py").unlink(missing_ok=True)
    # a árvore comentada da cópia não pode citar pastas que foram removidas
    subprocess.run([sys.executable, str(destino / "scripts" / "gerar_arvore.py")], check=True, capture_output=True)
    print(f"Versão do estudante criada em {destino}")
    relatar(destino)


def template_projeto(destino):
    destino = preparar_destino(destino)
    copiar(RAIZ / "projeto_integrador", destino, EXCLUIR_BASE)
    (destino / "docs" / "guias").mkdir(parents=True, exist_ok=True)
    shutil.copy(RAIZ / "docs" / "guias" / "fluxo-git.md", destino / "docs" / "guias" / "fluxo-git.md")
    equipe = destino / "EQUIPE.md"
    equipe.write_text(equipe.read_text(encoding="utf8").replace("../docs/guias/fluxo-git.md", "docs/guias/fluxo-git.md"), encoding="utf8")
    (destino / ".github" / "workflows").mkdir(parents=True, exist_ok=True)
    (destino / ".github" / "workflows" / "ci.yml").write_text(CI_TEMPLATE, encoding="utf8")
    shutil.copy(RAIZ / ".github" / "PULL_REQUEST_TEMPLATE.md", destino / ".github" / "PULL_REQUEST_TEMPLATE.md")
    shutil.copy(RAIZ / "LICENSE", destino / "LICENSE")
    print(f"Modelo do projeto criado em {destino}")
    relatar(destino)


if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1] not in {"aluno", "template-projeto"}:
        sys.exit(__doc__)
    padrao = {"aluno": "machine_learning_aplicado-aluno", "template-projeto": "ml-projeto-integrador-modelo"}[sys.argv[1]]
    alvo = sys.argv[2] if len(sys.argv) > 2 else RAIZ.parent / padrao
    {"aluno": aluno, "template-projeto": template_projeto}[sys.argv[1]](alvo)
