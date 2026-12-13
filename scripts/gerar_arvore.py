"""Gera docs/guias/estrutura-do-repositorio.md: árvore comentada do repositório.

  python scripts/gerar_arvore.py            grava o arquivo
  python scripts/gerar_arvore.py --conferir sai com código 1 se o arquivo estiver desatualizado

As descrições ficam em DESCRICOES (caminho relativo -> texto). Pastas e arquivos novos aparecem
sozinhos; acrescente uma descrição aqui quando quiser comentá-los.
Na versão do estudante (sem gabarito_oficial/ e slides/) a árvore só mostra o que existe.
"""
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
SAIDA = RAIZ / "docs" / "guias" / "estrutura-do-repositorio.md"
IGNORAR = {".git", ".venv", "venv", "__pycache__", ".pytest_cache", ".ipynb_checkpoints", "node_modules"}
# Pastas agrupadoras que mostramos até certa profundidade (o restante é resumido em "N arquivos").
PROFUNDIDADE = {
    "src": 2, "data": 2, "notebooks": 2, "docs": 2, "avaliacoes": 1, "atividades_avaliativas": 2,
    "avaliacao_pratica": 2, "projeto_integrador": 1, "projetos_referencia": 2, "scripts": 1, "tests": 1,
    ".github": 3, "gabarito_oficial": 2, "slides": 1,
}
DESCRICOES = {
    "README.md": "porta de entrada: visão geral, como começar, mapa do curso",
    "LICENSE": "licença do código (preencher o titular)",
    "CONTRIBUTING.md": "como contribuir e conferir antes do pull request",
    "CHANGELOG.md": "histórico de mudanças",
    "CITATION.cff": "como citar este material",
    "requirements.txt": "bibliotecas do curso",
    "pytest.ini": "configuração dos testes",
    "data": "bases de apoio",
    "data/exemplo": "base sintética das Aulas 3, 4 e 5",
    "data/ibge": "catálogo de dados abertos do IBGE",
    "src": "CÓDIGO-FONTE",
    "src/aulas": "um arquivo por aula (aula01_… a aula18_…)",
    "src/ibge": "consulta à API do IBGE",
    "notebooks": "NOTEBOOKS PARA O GOOGLE COLAB",
    "notebooks/iris": "projeto completo com a base Iris (Aulas 1 a 20), modelo de implementação",
    "notebooks/provedor_ficticio": "projeto completo com o caso fictício do provedor de internet",
    "notebooks/ibge": "projeto completo e guia com os dados abertos do IBGE",
    "notebooks/ciclo_1_a_6": "ciclo de ML, etapas 1 a 6: iris/ (com exercícios) e provedor/",
    "docs": "documentação",
    "docs/guias": "COMO usar e trabalhar: estudante, avaliação, convenções, Git, estrutura",
    "docs/anotacoes": "O QUE se estuda: anotações das 20 aulas, glossário, cronograma, plano",
    "docs/professor": "plano de ensino, guia da professora, publicação, migração (somente professora)",
    "atividades_avaliativas": "ATIVIDADES AVALIATIVAS: enunciados e rubricas",
    "atividades_avaliativas/notebook_iris": "20 questões, uma por aula, baseadas no notebook Iris",
    "atividades_avaliativas/ibge": "atividades do projeto IBGE (partes 1 e 2)",
    "atividades_avaliativas/duplas_iris": "atividade prática em duplas com a base Iris",
    "avaliacoes": "AVALIAÇÕES: cadernos do estudante (Banco 1, Banco 2, 20 questões do notebook Iris)",
    "avaliacao_pratica": "AVALIAÇÃO PRÁTICA (Aula 10): enunciado, base, notebook, rubrica",
    "avaliacao_pratica/dados": "base fictícia da prova",
    "avaliacao_pratica/segunda_chamada": "versão alternativa (base Wine)",
    "projeto_integrador": "MODELO do projeto em equipe (vira o repositório de cada equipe)",
    "projetos_referencia": "projetos prontos para estudar",
    "projetos_referencia/ibge": "popularidade e perfis dos dados abertos do IBGE",
    "projetos_referencia/iris_entrega": "entrega final com a base Iris (modelos, métricas, README)",
    "scripts": "ferramentas de manutenção",
    "scripts/exportar.py": "gera a versão do estudante e o modelo de equipe",
    "scripts/definir_repositorio.py": "ajusta os botões do Colab (.md e .ipynb) para o endereço no GitHub",
    "scripts/gerar_arvore.py": "gera esta árvore",
    "scripts/verificar_links.py": "confere links relativos nos .md",
    "scripts/gerar_dados_exemplo.py": "gera data/exemplo/dados.csv",
    "tests": "testes automáticos (rodam no CI)",
    ".github": "CI, modelo de pull request e de issue, CODEOWNERS",
    "gabarito_oficial": "GABARITO OFICIAL (somente professora), espelha as pastas dos enunciados",
    "gabarito_oficial/atividades_avaliativas": "gabarito de cada atividade, das 20 questões do Iris, do IBGE e das duplas",
    "gabarito_oficial/avaliacoes": "chaves das objetivas e rubricas do projeto final (CSV)",
    "gabarito_oficial/avaliacao_pratica": "solução executável, valores de referência, rubrica com níveis",
    "gabarito_oficial/projeto_integrador": "guia de correção, exemplo resolvido executável, ficha de notas",
    "gabarito_oficial/notebooks": "gabarito final em Python do ciclo 1 a 6 (Iris)",
    "gabarito_oficial/codigo": "respostas em código das atividades",
    "gabarito_oficial/documentos": "apostila, cadernos do professor, guias e gabaritos oficiais (.docx e .pdf)",
    "slides": "decks das Aulas 1 a 20 com gabarito (somente professora)",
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
    tem_gab = (RAIZ / "gabarito_oficial").exists()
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
        "| Estudar a teoria de uma aula | `docs/anotacoes/` |",
        "| Treinar com questões | `avaliacoes/` (Banco 1, Banco 2, 20 questões do notebook Iris) |",
        "| Ver um projeto pronto | `projetos_referencia/` |",
        "| Fazer a avaliação prática | `avaliacao_pratica/` |",
        "| Montar o projeto da equipe | `projeto_integrador/` |",
        "| Ver o cronograma | `docs/anotacoes/cronograma.md` |",
        "| Entender as convenções do repositório | `docs/guias/convencoes.md` |",
    ]
    if tem_gab:
        corpo += [
            "| Conferir respostas e critérios (professor) | `gabarito_oficial/` |",
            "| Ver os slides das aulas (professor) | `slides/` |",
            "| Publicar no GitHub | `docs/professor/publicar-no-github.md` |",
            "| Ver o que mudou em relação ao repositório antigo | `docs/professor/migracao-do-repositorio-antigo.md` |",
        ]
    return "\n".join(corpo) + "\n"


if __name__ == "__main__":
    novo = gerar()
    if "--conferir" in sys.argv:
        atual = SAIDA.read_text(encoding="utf8") if SAIDA.exists() else ""
        if atual != novo:
            sys.exit("docs/guias/estrutura-do-repositorio.md está desatualizado: rode python scripts/gerar_arvore.py")
        print("árvore em dia")
    else:
        SAIDA.write_text(novo, encoding="utf8")
        print("gravado:", SAIDA.relative_to(RAIZ))
