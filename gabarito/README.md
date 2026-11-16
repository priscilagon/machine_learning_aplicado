# Gabarito oficial — acesso restrito ao professor

> ⚠️ **Não publique esta pasta em repositório visível aos estudantes.** Mantenha o repositório **privado** ou use o script `python scripts/exportar.py aluno`, que gera uma cópia **sem** esta pasta.

| Item | Arquivo | Conteúdo |
|---|---|---|
| Apostila com gabarito comentado | [`material/Apostila_Machine_Learning_Aplicado.docx`](material/Apostila_Machine_Learning_Aplicado.docx) | 20 capítulos; a **Parte II** traz o gabarito oficial de todas as atividades |
| Avaliações — caderno do professor | [`material/Avaliacoes_Machine_Learning_Aplicado_Professor.docx`](material/Avaliacoes_Machine_Learning_Aplicado_Professor.docx) | 30 objetivas, 30 discursivas, 30 pesquisas e 10 questões do projeto final, com respostas, justificativas e critérios |
| Avaliações Banco 2 — caderno do professor | [`material/Avaliacoes_Banco2_Machine_Learning_Aplicado_Professor.docx`](material/Avaliacoes_Banco2_Machine_Learning_Aplicado_Professor.docx) | 30 objetivas, 30 discursivas, 30 pesquisas e 10 questões do projeto final (questões novas), com respostas e critérios |
| Guia do professor do notebook Iris | [`material/ML_Aplicado_Iris_Guia_do_Professor_Procedimentos_e_Gabarito.docx`](material/ML_Aplicado_Iris_Guia_do_Professor_Procedimentos_e_Gabarito.docx) | **procedimentos do notebook** aula a aula (estrutura do projeto completo), as 20 questões e o gabarito comentado |
| Respostas das objetivas (planilha) | [`objetivas_gabarito.csv`](objetivas_gabarito.csv) | questão, letra correta e área (confere com o caderno do professor) |
| Respostas das objetivas do Banco 2 (planilha) | [`objetivas_gabarito_banco2.csv`](objetivas_gabarito_banco2.csv) | questão, letra correta e área (a ordem das letras é **diferente** da do Banco 1) |
| Critérios do projeto final do Banco 2 (planilha) | [`rubrica_projeto_final_banco2.csv`](rubrica_projeto_final_banco2.csv) | critérios e pontos das 10 entregas do Banco 2 |
| Critérios do projeto final (planilha) | [`rubrica_projeto_final.csv`](rubrica_projeto_final.csv) | critérios e pontos das 10 entregas |
| Código de referência das atividades | [`codigo/`](codigo/) | trechos de resposta das atividades de código; rode **depois** do arquivo da aula correspondente em `src/aulas/` |
| Gabarito das atividades avaliativas (Aulas 1 a 12) | [`atividades_avaliativas/`](atividades_avaliativas/) | um arquivo por aula, de mesmo nome do enunciado em [`../atividades_avaliativas/`](../atividades_avaliativas/README.md): respostas, justificativas, exemplos preenchidos e rubrica |
| Questões do notebook Iris (Aulas 1 a 20) | [`atividades_avaliativas/notebook_iris/`](atividades_avaliativas/notebook_iris/README.md) | gabarito comentado, item a item, das 20 questões (uma por aula); pontuação por item em [`notebook_iris_pontuacao.csv`](notebook_iris_pontuacao.csv) |
| Avaliação prática (Aula 10, base “academia”) | [`avaliacao_pratica/`](avaliacao_pratica/README.md) | solução executável, valores de referência (slide 37), rubrica com níveis e erros comuns; segunda chamada com a base Wine em [`segunda_chamada/`](avaliacao_pratica/segunda_chamada/README.md) |
| Projeto integrador | [`projeto_integrador/`](projeto_integrador/README.md) | guia de correção das 10 entregas, **exemplo resolvido executável** (código, documentos, figuras, relatório) e ficha de notas |
| Slides com gabarito | [`../slides/`](../slides/README.md) | decks das Aulas 1 a 20 (40 slides cada), com gabarito nos últimos slides |

## Conferência rápida

`pytest` (na raiz) verifica: `objetivas_gabarito.csv` com 30 respostas (6 por letra); cada questão do projeto somando 10 pontos; cada atividade avaliativa com o seu gabarito (inclusive as 20 questões do notebook Iris, cada uma somando 10 pontos); as chaves das objetivas dos Bancos 1 e 2 balanceadas e diferentes entre si; os notebooks do Colab sem erros de execução; as soluções das avaliações práticas executando e reproduzindo os valores de referência; o exemplo resolvido do projeto integrador executando de ponta a ponta; e o guia de correção cobrindo as 10 entregas.

## Atenção

- O caderno do estudante (`avaliacoes/`) e o caderno do professor foram gerados com a **mesma ordem de alternativas**. Se você embaralhar as questões ao aplicar, atualize a sua folha de correção.
- Valores numéricos obtidos ao executar código podem variar levemente com a versão das bibliotecas.
