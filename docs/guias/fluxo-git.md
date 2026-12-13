# Fluxo de trabalho com Git e GitHub

Combinados para o projeto integrador (Aula 18). O objetivo é um histórico **claro**, que mostre a participação de **todos** e permita **reproduzir** o projeto.

## 1. Regras de ouro

1. **Um repositório por equipe**, criado a partir do modelo do curso (*Use this template*).
2. A ramificação `main` **sempre funciona**: o notebook roda do início ao fim e `pytest` passa.
3. Ninguém trabalha direto na `main`. Cada tarefa tem uma ***branch*** e um ***pull request*** (PR).
4. **Outro integrante revisa** o PR antes de ele entrar na `main`.
5. **Nunca** versione senhas, chaves ou dados pessoais. Dados brutos ficam em `data/raw/` (ignorado pelo Git).

## 2. Passo a passo de uma tarefa

```bash
git switch main && git pull                  # começa atualizado
git switch -c dados/dicionario               # cria a branch da tarefa
# ... edite os arquivos ...
git status                                   # confira o que mudou
git add docs/02_dicionario_de_dados.md
git commit -m "Adiciona dicionário de dados da base de alunos"
git push -u origin dados/dicionario
# no GitHub: abra o Pull Request, peça revisão e, depois da aprovação, faça o merge
```

## 3. Nome das branches

`area/assunto` em minúsculas e sem acento: `dados/dicionario`, `modelo/random-forest`, `docs/relatorio`, `correcao/vazamento-escala`.

## 4. Mensagens de commit

- Em português, no presente, começando com um verbo: **Adiciona**, **Corrige**, **Remove**, **Atualiza**, **Documenta**.
- Dizem **o que** e **por quê**, em até ~70 caracteres: `Corrige vazamento: ajusta o escalonador só no treino`.
- Evite: `ajustes`, `final`, `teste 2`, `arrumei`.

## 5. Notebooks no Git

- Rode **Restart & Run All** antes do *commit*.
- Não deixe saídas enormes (imagens pesadas, tabelas de milhares de linhas) no notebook.
- Se dois integrantes editarem o mesmo notebook, combinem quem edita cada um: conflitos em `.ipynb` são difíceis de resolver. Prefira colocar funções no `src/` e chamá-las nos notebooks.

## 6. Conflitos

1. `git pull` na sua branch traz as mudanças da `main`; se houver conflito, o Git marca os trechos com `<<<<<<<`, `=======` e `>>>>>>>`.
2. Abra o arquivo, **converse com o colega**, escolha o conteúdo correto e apague as marcas.
3. `git add arquivo && git commit` conclui a resolução.

## 7. Revisão de PR (o que olhar)

- [ ] O notebook executa do início ao fim?
- [ ] Há vazamento de dados (algo ajustado com o teste)?
- [ ] A decisão está explicada em texto (porquê, não só o código)?
- [ ] Nenhum dado pessoal ou segredo foi versionado?
- [ ] A mensagem do commit e o título do PR são claros?

## 8. Resumo de comandos

| Quero... | Comando |
|---|---|
| Ver o estado | `git status` |
| Ver o histórico resumido | `git log --oneline` |
| Ver o que mudei | `git diff` |
| Desfazer alteração ainda não adicionada | `git restore arquivo` |
| Tirar arquivo do `git add` | `git restore --staged arquivo` |
| Trocar de branch | `git switch nome` |
| Baixar mudanças | `git pull` |
