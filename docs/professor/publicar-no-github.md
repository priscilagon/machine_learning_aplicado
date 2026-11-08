# Como publicar este material no GitHub

## Decisão importante: o que fica visível aos estudantes

Esta pasta contém o **gabarito oficial** (`gabarito/`), os **slides com gabarito** (`slides/`) e o material do professor (`docs/professor/`). Se o repositório for público ou compartilhado com a turma, os estudantes verão as respostas. Por isso, use **dois repositórios**:

| Repositório | Visibilidade | Conteúdo | Como é criado |
|---|---|---|---|
| `ml-aplicado-cetam` (completo) | **Privado**, só professores | tudo | este repositório |
| `ml-aplicado-cetam-aluno` | Turma (público ou privado da organização) | tudo **menos** `gabarito/`, `slides/` e `docs/professor/` | `python scripts/exportar.py aluno` |
| `ml-projeto-integrador-modelo` | Marcado como **template** | apenas `projeto_integrador/` | `python scripts/exportar.py template-projeto` |

Cada equipe cria o próprio repositório com **Use this template** a partir do modelo.

## 1. Criar o repositório completo (privado)

Pré-requisitos: [Git](https://git-scm.com/) e uma conta no GitHub (com acesso à organização da escola, se houver).

```bash
cd ml-aplicado-cetam                      # pasta deste repositório
git init -b main
git add .
git commit -m "Estrutura inicial do repositório do curso"
```

Pelo site: crie um repositório **vazio e privado** (sem README) em *github.com → New repository* e depois:

```bash
git remote add origin https://github.com/SEU-USUARIO-OU-ORG/ml-aplicado-cetam.git
git push -u origin main
```

Ou, com a GitHub CLI (`gh auth login` antes):

```bash
gh repo create SEU-USUARIO-OU-ORG/ml-aplicado-cetam --private --source=. --remote=origin --push
```

## 2. Gerar e publicar a versão do estudante

```bash
python scripts/exportar.py aluno ../ml-aplicado-cetam-aluno
cd ../ml-aplicado-cetam-aluno
git init -b main && git add . && git commit -m "Material do estudante"
gh repo create SEU-USUARIO-OU-ORG/ml-aplicado-cetam-aluno --public --source=. --remote=origin --push
```

O script remove `gabarito/`, `slides/`, `docs/professor/` e os trechos marcados com `PROFESSOR:INICIO/FIM` dos arquivos `.md`, e avisa se algum link ficou quebrado. **Abra a cópia e confira antes de publicar.**

## 3. Criar o modelo do projeto integrador

```bash
python scripts/exportar.py template-projeto ../ml-projeto-integrador-modelo
cd ../ml-projeto-integrador-modelo
git init -b main && git add . && git commit -m "Modelo do projeto integrador"
gh repo create SEU-USUARIO-OU-ORG/ml-projeto-integrador-modelo --public --source=. --remote=origin --push
gh repo edit SEU-USUARIO-OU-ORG/ml-projeto-integrador-modelo --template
```

(Pelo site: *Settings → General → marque “Template repository”*.) Cada equipe usa o botão **Use this template → Create a new repository** e adiciona os integrantes como colaboradores. Você, professor, entra como colaborador para acompanhar os *commits*.

## 4. Proteger a `main` (recomendado)

No repositório do estudante e nos das equipes: *Settings → Branches* (ou *Rules → Rulesets*) → regra para `main` → exigir ***pull request*** com 1 aprovação e que o teste **CI** passe.

## 5. Manter tudo sincronizado

Edite sempre no repositório **completo** e gere de novo a versão do estudante com o script. Não edite as cópias à mão.

## 6. Licença e privacidade

- O arquivo `LICENSE` usa a licença MIT para o **código**. Preencha o titular dos direitos e confirme com a coordenação se o conteúdo textual deve ter outra licença (por exemplo, CC BY 4.0) ou ser reservado à instituição.
- Dados de estudantes ou de qualquer pessoa **não** devem ir para o GitHub (veja `projeto_integrador/docs/05_lgpd_e_etica.md`).

## 7. Alternativa: GitHub Classroom

Se a escola usa o GitHub Classroom, o modelo do projeto pode ser usado como *template repository* de uma atividade em grupo. O fluxo acima funciona sem ele.
