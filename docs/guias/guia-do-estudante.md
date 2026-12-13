# Guia do estudante

## 1. Onde estudar

| Preciso de… | Vá para |
|---|---|
| Entender a teoria de uma aula | [`docs/anotacoes/`](../anotacoes/README.md) (uma página por aula) e o glossário |
| Ver o código funcionando | [`notebooks/`](../../notebooks/README.md) (Colab) e [`src/aulas/`](../../src/aulas) (`.py`) |
| Saber o que será pedido | [`atividades_avaliativas/`](../../atividades_avaliativas/README.md) |
| Treinar com questões | [`avaliacoes/`](../../avaliacoes/README.md) |
| Montar o projeto da equipe | [`projeto_integrador/`](../../projeto_integrador/README.md) |
| Ver um projeto pronto como exemplo | [`projetos_referencia/`](../../projetos_referencia/README.md) |

## 2. Abrir um notebook no Google Colab

1. No GitHub, abra o `.ipynb` e clique em **Open in Colab** (ou use o botão do `README.md`).
2. Faça *Arquivo > Salvar uma cópia no Drive*: assim as suas respostas não se perdem.
3. Execute as células **em ordem** (*Ambiente de execução > Executar tudo*). As aulas dependem das anteriores.
4. Quando um notebook pedir um arquivo de dados, envie o que está em [`data/`](../../data/exemplo/dados.csv) (ou veja o README da pasta do notebook). Os notebooks Iris já trazem a base embutida.

## 3. Rodar no seu computador (opcional)

```bash
git clone https://github.com/priscilagon/machine_learning_aplicado-aluno.git
cd machine_learning_aplicado-aluno
python -m venv .venv
source .venv/bin/activate            # Windows: .venv\Scripts\activate
pip install -r requirements.txt
jupyter lab                          # ou abra a pasta no VS Code
```

## 4. Rotina sugerida para cada aula

1. Leia a **anotação** da aula (10 minutos).
2. Execute a parte correspondente do **notebook Iris** e observe as tabelas numeradas.
3. Responda à **questão da aula** em [`atividades_avaliativas/notebook_iris/`](../../atividades_avaliativas/notebook_iris/README.md).
4. Faça a **atividade avaliativa** da aula, se houver, e registre no **projeto da equipe** (*commit* com mensagem clara).

## 5. Regras de ouro do projeto

- Divida treino e teste **antes** de ajustar qualquer transformação (sem vazamento de dados).
- Use a **semente 42** em tudo que sorteia.
- Abra o **teste uma única vez**, no final.
- Escolha a métrica pelo **custo do erro**, não pelo hábito.
- Anote as **limitações** e nunca versione dados pessoais ([LGPD](../../projeto_integrador/docs/05_lgpd_e_etica.md)).

## 6. Git e GitHub

Combinados da equipe em [`fluxo-git.md`](fluxo-git.md): uma *branch* por tarefa, *pull request* com revisão de outro integrante, mensagens de *commit* que dizem o quê e por quê.

## 7. Dúvidas

Abra uma *issue* no repositório da turma (modelo "Dúvida ou erro") com: o que você queria fazer, o que aconteceu, a mensagem de erro completa e o notebook ou arquivo envolvido.
