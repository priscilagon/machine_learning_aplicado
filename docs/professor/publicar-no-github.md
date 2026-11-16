# Como publicar este material no GitHub

## Decisão importante: o que fica visível aos estudantes

Esta pasta contém o **gabarito oficial** (`gabarito/`), os **slides com gabarito** (`slides/`) e o material do professor (`docs/professor/`). Se o repositório for público ou compartilhado com a turma, os estudantes verão as respostas. Por isso, use **dois repositórios**:

| Repositório | Visibilidade | Conteúdo | Como é criado |
|---|---|---|---|
| `ml-aplicado-cetam` (completo) | **Privado**, só professores | tudo: código-fonte, notebooks, atividades, avaliações, avaliação prática, projeto integrador **e gabarito oficial** | este repositório |
| `ml-aplicado-cetam-aluno` | Turma (público ou privado da organização) | tudo **menos** `gabarito/`, `slides/` e `docs/professor/` (inclui `notebooks/`, `avaliacoes/` com os cadernos do estudante, `atividades_avaliativas/`, `avaliacao_pratica/` e `projeto_integrador/`) | `python scripts/exportar.py aluno` |
| `ml-projeto-integrador-modelo` | Marcado como **template** | apenas `projeto_integrador/` | `python scripts/exportar.py template-projeto` |

Cada equipe cria o próprio repositório com **Use this template** a partir do modelo.

## O que vai para cada repositório

| Conteúdo | Completo (professor) | Estudante | Modelo da equipe |
|---|:-:|:-:|:-:|
| `src/aulas/` (código-fonte), `data/`, `docs/` (cronograma, fluxo Git) | sim | sim | só `docs/fluxo-git.md` |
| `notebooks/` (Iris, provedor fictício, ciclo 1 a 6) | sim | sim | não |
| `atividades_avaliativas/` (Aulas 1 a 12 e 20 questões do notebook Iris) | sim | sim | não |
| `avaliacoes/` (Banco 1, Banco 2, caderno das 20 questões) | sim | sim | não |
| `avaliacao_pratica/` (enunciado, base, rubrica) | sim | sim | não |
| `projeto_integrador/` (modelo vazio para a equipe) | sim | sim | sim (raiz do modelo) |
| `gabarito/` (gabarito oficial, solução da prova prática, exemplo resolvido do projeto, guia do professor) | **sim** | **não** | não |
| `slides/` e `docs/professor/` | sim | não | não |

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

O script remove `gabarito/`, `slides/`, `docs/professor/` e os trechos marcados com `PROFESSOR:INICIO/FIM` dos arquivos `.md`, regenera `docs/estrutura-do-repositorio.md` para a cópia e avisa se algum link ficou quebrado. **Abra a cópia e confira antes de publicar.**

Depois de criar o repositório do estudante, ajuste os botões *Abrir no Colab* para o endereço real (os arquivos trazem o marcador `SEU-USUARIO-OU-ORG`):

```bash
python scripts/definir_repositorio.py SEU-USUARIO-OU-ORG/ml-aplicado-cetam-aluno ../ml-aplicado-cetam-aluno
cd ../ml-aplicado-cetam-aluno && git add -A && git commit -m "Botões do Colab" && git push
```

O repositório do estudante precisa ser **público** (ou o estudante precisa estar logado no GitHub com acesso) para o botão do Colab abrir o notebook. No repositório privado completo, o Colab só abre com a conta autorizada.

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

Edite sempre no repositório **completo** e gere de novo a versão do estudante com o script. Não edite as cópias à mão. Antes de cada publicação:

```bash
python scripts/gerar_arvore.py        # atualiza docs/estrutura-do-repositorio.md
python scripts/definir_repositorio.py SEU-USUARIO-OU-ORG/ml-aplicado-cetam   # só depois de definir o dono
pytest -q                              # links, notebooks, bases, gabarito e exemplo resolvido
```

O teste `pytest` falha se a árvore estiver desatualizada, se um botão do Colab apontar para um arquivo inexistente ou se a versão do estudante vazar material do professor.

## 6. Licença e privacidade

- O arquivo `LICENSE` usa a licença MIT para o **código**. Preencha o titular dos direitos e confirme com a coordenação se o conteúdo textual deve ter outra licença (por exemplo, CC BY 4.0) ou ser reservado à instituição.
- Dados de estudantes ou de qualquer pessoa **não** devem ir para o GitHub (veja `projeto_integrador/docs/05_lgpd_e_etica.md`).

## 7. Alternativa: GitHub Classroom

Se a escola usa o GitHub Classroom, o modelo do projeto pode ser usado como *template repository* de uma atividade em grupo. O fluxo acima funciona sem ele.
