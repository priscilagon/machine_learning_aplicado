"""Gera docs/estrutura-do-repositorio.md: árvore comentada do repositório.

  python scripts/gerar_arvore.py            grava o arquivo
  python scripts/gerar_arvore.py --conferir sai com código 1 se o arquivo estiver desatualizado

As descrições ficam em DESCRICOES (caminho relativo -> texto). Pastas e arquivos novos aparecem
sozinhos; acrescente uma descrição aqui quando quiser comentá-los.
Na versão do estudante (sem gabarito/ e slides/) a árvore só mostra o que existe.
"""
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
SAIDA = RAIZ / "docs" / "estrutura-do-repositorio.md"
IGNORAR = {".git", ".venv", "venv", "__pycache__", ".pytest_cache", ".ipynb_checkpoints", "node_modules"}
# Pastas agrupadoras que mostramos até certa profundidade (o restante é resumido em "N arquivos").
PROFUNDIDADE = {
    "src": 2, "data": 2, "notebooks": 2, "docs": 2, "avaliacoes": 1, "atividades_avaliativas": 1,
    "avaliacao_pratica": 2, "projeto_integrador": 2, "scripts": 1, "tests": 1, ".github": 3,
    "gabarito": 2, "slides": 1,
}
DESCRICOES = {
    "README.md": "porta de entrada: estrutura, como começar, mapa do curso",
    "LICENSE": "licença do código (preencher o titular)",
    "requirements.txt": "bibliotecas do curso",
    "pytest.ini": "configuração dos testes",
    "data": "bases de dados de exemplo",
    "data/exemplo": "base sintética das Aulas 3, 4 e 5",
    "src": "CÓDIGO-FONTE",
    "src/aulas": "um arquivo por aula (aula01_… a aula18_…)",
    "notebooks": "NOTEBOOKS PARA O GOOGLE COLAB (Aulas 1 a 20)",
    "notebooks/iris": "projeto completo com a base Iris, modelo de implementação",
    "notebooks/provedor_ficticio": "projeto completo com o caso fictício do provedor de internet",
    "notebooks/ciclo_1_a_6": "demonstração curta do ciclo de ML",
    "docs": "documentação",
    "docs/cronograma.md": "20 aulas: tema, fase, avaliação, código, entrega, questão do notebook",
    "docs/fluxo-git.md": "como a equipe usa Git/GitHub",
    "docs/estrutura-do-repositorio.md": "este arquivo (gerado por scripts/gerar_arvore.py)",
    "docs/professor": "plano de ensino e guia de publicação (somente professor)",
    "avaliacoes": "AVALIAÇÕES: cadernos do estudante (Banco 1, Banco 2, 20 questões do notebook Iris)",
    "atividades_avaliativas": "ATIVIDADES AVALIATIVAS: enunciado e rubrica de cada aula",
    "atividades_avaliativas/notebook_iris": "20 questões, uma por aula, baseadas no notebook Iris",
    "avaliacao_pratica": "AVALIAÇÃO PRÁTICA (Aula 10): enunciado, base, notebook, rubrica",
    "avaliacao_pratica/dados": "base fictícia da prova",
    "avaliacao_pratica/segunda_chamada": "versão alternativa (base Wine)",
    "projeto_integrador": "PROJETO INTEGRADOR: modelo completo para cada equipe",
    "projeto_integrador/docs": "canvas, dicionário, diário, experimentos, LGPD, checklists",
    "projeto_integrador/notebooks": "01 exploração a 05 não supervisionado",
    "projeto_integrador/src": "pacote Python do projeto",
    "scripts": "ferramentas de manutenção",
    "scripts/exportar.py": "gera a versão do estudante e o modelo de equipe",
    "scripts/definir_repositorio.py": "ajusta os botões do Colab para o endereço no GitHub",
    "scripts/gerar_arvore.py": "gera esta árvore",
    "scripts/verificar_links.py": "confere links relativos nos .md",
    "scripts/gerar_dados_exemplo.py": "gera data/exemplo/dados.csv",
    "tests": "testes automáticos (rodam no CI)",
    ".github": "CI, modelo de pull request e de issue",
    "gabarito": "GABARITO OFICIAL (somente professor)",
    "gabarito/material": "apostila com gabarito, cadernos do professor, guia do professor do notebook Iris",
    "gabarito/codigo": "respostas em código das atividades",
    "gabarito/atividades_avaliativas": "gabarito de cada atividade e das 20 questões do notebook Iris",
    "gabarito/avaliacao_pratica": "solução executável, valores de referência, rubrica com níveis",
    "gabarito/projeto_integrador": "guia de correção, exemplo resolvido executável, ficha de notas",
    "slides": "decks das Aulas 1 a 20 com gabarito (somente professor)",
}


def _filhos(pasta):
    itens = [p for p in pasta.iterdir() if p.name not in IGNORAR]
    return sorted(itens, key=lambda p: (not p.is_dir(), p.name.lower()))


def _contar(pasta):
    return sum(1 for p in pasta.rglob("*") if p.is_file() and not (set(p.parts) & IGNORAR))


def _linhas(pasta, prefixo, limite):
    itens = _filhos(pasta)
    saida = []
    for i, p in enumerate(itens):
        ultimo = i == len(itens) - 1
        rel = p.relative_to(RAIZ).as_posix()
        nome = p.name + ("/" if p.is_dir() else "")
        desc = DESCRICOES.get(rel)
        if p.is_dir() and p.name not in {"__pycache__"}:
            profund = limite.get(rel, 0)
            resumo = f"  ← {desc}" if desc else ""
            if profund > 0:
                saida.append(f"{prefixo}{'└── ' if ultimo else '├── '}{nome}{resumo}")
                saida += _linhas(p, prefixo + ("    " if ultimo else "│   "), {**limite, **{k: 0 for k in []}, rel: 0, **_desce(limite, rel, profund)})
            else:
                n = _contar(p)
                saida.append(f"{prefixo}{'└── ' if ultimo else '├── '}{nome}{resumo}  ({n} arquivo{'s' if n != 1 else ''})")
        else:
            resumo = f"  ← {desc}" if desc else ""
            saida.append(f"{prefixo}{'└── ' if ultimo else '├── '}{nome}{resumo}")
    return saida


def _desce(limite, rel, profund):
    """Permite mostrar as subpastas diretas de `rel` quando a profundidade restante for > 1."""
    novo = {}
    if profund > 1:
        for p in (RAIZ / rel).iterdir():
            if p.is_dir() and p.name not in IGNORAR:
                novo[p.relative_to(RAIZ).as_posix()] = profund - 1
    return novo


def gerar():
    limite = {}
    for pasta, prof in PROFUNDIDADE.items():
        limite[pasta] = prof
    topo = [f"{RAIZ.name}/"] + _linhas(RAIZ, "", limite)
    tem_gab = (RAIZ / "gabarito").exists()
    corpo = [
        "# Estrutura do repositório",
        "",
        "Árvore comentada do repositório"
        + (" **completo (professor)**." if tem_gab else " (versão do estudante)."),
        "Gerada por `python scripts/gerar_arvore.py`; não edite à mão.",
        "",
        "```",
        *topo,
        "```",
        "",
        "## Onde está cada coisa",
        "",
        "| Quero… | Vá para |",
        "|---|---|",
        "| Ver o código de uma aula | `src/aulas/` |",
        "| Rodar um projeto completo no Colab | `notebooks/` (abra o `.ipynb` pelo botão do README) |",
        "| Ver o que será avaliado em cada aula | `atividades_avaliativas/` |",
        "| Treinar com questões | `avaliacoes/` (Banco 1, Banco 2, 20 questões do notebook Iris) |",
        "| Fazer a avaliação prática | `avaliacao_pratica/` |",
        "| Montar o projeto da equipe | `projeto_integrador/` |",
        "| Ver o cronograma | `docs/cronograma.md` |",
    ]
    if tem_gab:
        corpo += [
            "| Conferir respostas e critérios (professor) | `gabarito/` |",
            "| Ver os slides das aulas (professor) | `slides/` |",
            "| Publicar no GitHub | `docs/professor/publicar-no-github.md` |",
        ]
    return "\n".join(corpo) + "\n"


if __name__ == "__main__":
    novo = gerar()
    if "--conferir" in sys.argv:
        atual = SAIDA.read_text(encoding="utf8") if SAIDA.exists() else ""
        if atual != novo:
            sys.exit("docs/estrutura-do-repositorio.md está desatualizado: rode python scripts/gerar_arvore.py")
        print("árvore em dia")
    else:
        SAIDA.write_text(novo, encoding="utf8")
        print("gravado:", SAIDA.relative_to(RAIZ))
