# Como publicar este material no GitHub

## Decisão importante: o que fica visível aos estudantes

Esta pasta contém o **gabarito oficial** (`gabarito_oficial/`), os **slides com gabarito** (`slides/`) e o material do professor (`docs/professor/`). Se o repositório for público ou compartilhado com a turma, os estudantes verão as respostas. Por isso, use **dois repositórios**:

| Repositório | Visibilidade | Conteúdo | Como é criado |
|---|---|---|---|
| `machine_learning_aplicado` (completo) | **Privado**, só professores | tudo: código-fonte, notebooks, atividades, avaliações, avaliação prática, projeto integrador **e gabarito oficial** | este repositório |
| `machine_learning_aplicado-aluno` | Turma (público ou privado da organização) | tudo **menos** `gabarito_oficial/`, `slides/` e `docs/professor/` (inclui `docs/guias/`, `docs/anotacoes/`, `notebooks/`, `avaliacoes/` com os cadernos do estudante, `atividades_avaliativas/`, `avaliacao_pratica/`, `projeto_integrador/` e `projetos_referencia/`) | `python scripts/exportar.py aluno` |
| `ml-projeto-integrador-modelo` | Marcado como **template** | apenas `projeto_integrador/` | `python scripts/exportar.py template-projeto` |

Cada equipe cria o próprio repositório com **Use this template** a partir do modelo.

## O que vai para cada repositório

| Conteúdo | Completo (professor) | Estudante | Modelo da equipe |
|---|:-:|:-:|:-:|
| `src/aulas/` (código-fonte), `data/`, `docs/` (cronograma, fluxo Git) | sim | sim | só `docs/guias/fluxo-git.md` |
| `notebooks/` (Iris, provedor fictício, IBGE, ciclo 1 a 6 com exercícios) e `projetos_referencia/` | sim | sim | não |
| `atividades_avaliativas/` (Aulas 1 a 12, 20 questões do Iris, IBGE e duplas) | sim | sim | não |
| `avaliacoes/` (Banco 1, Banco 2, caderno das 20 questões) | sim | sim | não |
| `avaliacao_pratica/` (enunciado, base, rubrica) | sim | sim | não |
| `projeto_integrador/` (modelo vazio para a equipe) | sim | sim | sim (raiz do modelo) |
| `gabarito_oficial/` (gabarito oficial, solução da prova prática, exemplo resolvido do projeto, gabarito final do ciclo 1–6, cadernos do professor) | **sim** | **não** | não |
| `slides/` e `docs/professor/` | sim | não | não |

## 1. Criar o repositório completo (privado)

Pré-requisitos: [Git](https://git-scm.com/) e uma conta no GitHub (com acesso à organização da escola, se houver).

```bash
cd machine_learning_aplicado                      # pasta deste repositório
git init -b main
git add .
git commit -m "Estrutura inicial do repositório do curso"
```

Pelo site: crie um repositório **vazio e privado** (sem README) em *github.com → New repository* e depois:

```bash
git remote add origin https://github.com/priscilagon/machine_learning_aplicado.git
git push -u origin main
```

Ou, com a GitHub CLI (`gh auth login` antes):

```bash
gh repo create priscilagon/machine_learning_aplicado --private --source=. --remote=origin --push
```

## 2. Gerar e publicar a versão do estudante

```bash
python scripts/exportar.py aluno ../machine_learning_aplicado-aluno
cd ../machine_learning_aplicado-aluno
git init -b main && git add . && git commit -m "Material do estudante"
gh repo create priscilagon/machine_learning_aplicado-aluno --public --source=. --remote=origin --push
```

O script remove `gabarito_oficial/`, `slides/`, `docs/professor/` e os trechos marcados com `PROFESSOR:INICIO/FIM` dos arquivos `.md`, regenera `docs/guias/estrutura-do-repositorio.md` para a cópia e avisa se algum link ficou quebrado. **Abra a cópia e confira antes de publicar.**

Depois de criar o repositório do estudante, ajuste os botões *Abrir no Colab* para o endereço real (hoje apontam para `priscilagon/machine_learning_aplicado`; o script troca nos `.md` **e dentro dos notebooks**):

```bash
python scripts/definir_repositorio.py priscilagon/machine_learning_aplicado-aluno ../machine_learning_aplicado-aluno
cd ../machine_learning_aplicado-aluno && git add -A && git commit -m "Botões do Colab" && git push
```

O repositório do estudante precisa ser **público** (ou o estudante precisa estar logado no GitHub com acesso) para o botão do Colab abrir o notebook. No repositório privado completo, o Colab só abre com a conta autorizada.

## 3. Criar o modelo do projeto integrador

```bash
python scripts/exportar.py template-projeto ../ml-projeto-integrador-modelo
cd ../ml-projeto-integrador-modelo
git init -b main && git add . && git commit -m "Modelo do projeto integrador"
gh repo create priscilagon/ml-projeto-integrador-modelo --public --source=. --remote=origin --push
gh repo edit priscilagon/ml-projeto-integrador-modelo --template
```

(Pelo site: *Settings → General → marque “Template repository”*.) Cada equipe usa o botão **Use this template → Create a new repository** e adiciona os integrantes como colaboradores. Você, professor, entra como colaborador para acompanhar os *commits*.

## 4. Proteger a `main` (recomendado)

No repositório do estudante e nos das equipes: *Settings → Branches* (ou *Rules → Rulesets*) → regra para `main` → exigir ***pull request*** com 1 aprovação e que o teste **CI** passe.

## 5. Manter tudo sincronizado

Edite sempre no repositório **completo** e gere de novo a versão do estudante com o script. Não edite as cópias à mão. Antes de cada publicação:

```bash
python scripts/gerar_arvore.py        # atualiza docs/guias/estrutura-do-repositorio.md
python scripts/definir_repositorio.py priscilagon/machine_learning_aplicado   # só depois de definir o dono
pytest -q                              # links, notebooks, bases, gabarito e exemplo resolvido
```

O teste `pytest` falha se a árvore estiver desatualizada, se um botão do Colab apontar para um arquivo inexistente ou se a versão do estudante vazar material do professor.

## 6. Licença e privacidade

- O arquivo `LICENSE` usa a licença MIT para o **código**. Preencha o titular dos direitos e confirme com a coordenação se o conteúdo textual deve ter outra licença (por exemplo, CC BY 4.0) ou ser reservado à instituição.
- Dados de estudantes ou de qualquer pessoa **não** devem ir para o GitHub (veja `projeto_integrador/docs/05_lgpd_e_etica.md`).

## 7. Alternativa: GitHub Classroom

Se a escola usa o GitHub Classroom, o modelo do projeto pode ser usado como *template repository* de uma atividade em grupo. O fluxo acima funciona sem ele.
