# Gabarito oficial — acesso restrito ao professor

> ⚠️ **Não publique esta pasta em repositório visível aos estudantes.** Mantenha o repositório **privado** ou use o script `python scripts/exportar.py aluno`, que gera uma cópia **sem** esta pasta.

| Item | Arquivo | Conteúdo |
|---|---|---|
| Apostila com gabarito comentado | [`material/Apostila_Machine_Learning_Aplicado.docx`](material/Apostila_Machine_Learning_Aplicado.docx) | 20 capítulos; a **Parte II** traz o gabarito oficial de todas as atividades |
| Avaliações — caderno do professor | [`material/Avaliacoes_Machine_Learning_Aplicado_Professor.docx`](material/Avaliacoes_Machine_Learning_Aplicado_Professor.docx) | 30 objetivas, 30 discursivas, 30 pesquisas e 10 questões do projeto final, com respostas, justificativas e critérios |
| Respostas das objetivas (planilha) | [`objetivas_gabarito.csv`](objetivas_gabarito.csv) | questão, letra correta e área (confere com o caderno do professor) |
| Critérios do projeto final (planilha) | [`rubrica_projeto_final.csv`](rubrica_projeto_final.csv) | critérios e pontos das 10 entregas |
| Código de referência das atividades | [`codigo/`](codigo/) | trechos de resposta das atividades de código; rode **depois** do arquivo da aula correspondente em `src/aulas/` |
| Avaliação prática (Aula 10) | [`avaliacao_pratica/`](avaliacao_pratica/) | solução executável e valores de referência |

## Conferência rápida

`pytest` (na raiz) verifica que `objetivas_gabarito.csv` tem 30 respostas distribuídas 6 por letra, que cada questão do projeto soma 10 pontos e que a solução da avaliação prática executa.

## Atenção

- O caderno do estudante (`avaliacoes/`) e o caderno do professor foram gerados com a **mesma ordem de alternativas**. Se você embaralhar as questões ao aplicar, atualize a sua folha de correção.
- Valores numéricos obtidos ao executar código podem variar levemente com a versão das bibliotecas.
