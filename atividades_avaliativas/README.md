# Atividades avaliativas

Enunciados e critérios das atividades avaliativas do componente, uma por aula (conforme [`docs/cronograma.md`](../docs/cronograma.md)). Cada arquivo traz o enunciado, os materiais e a **rubrica** que será usada.

| Aula | Tipo | Atividade | Enunciado |
|:-:|---|---|---|
| 1 | Diagnóstica e formativa | Quiz diagnóstico + “Classificando problemas” | [`aula01_…`](aula01_quiz_diagnostico_e_classificando_problemas.md) |
| 2 | Formativa · Checkpoint 1 | Canvas do Projeto de ML (3 casos) | [`aula02_…`](aula02_canvas_tres_casos.md) |
| 3 | Formativa · Checkpoint 2 | Classificar variáveis; dicionário e exploração inicial | [`aula03_…`](aula03_classificar_variaveis_e_exploracao_inicial.md) |
| 4 | Formativa | Mini-desafio individual de limpeza de dados | [`aula04_…`](aula04_limpeza_de_dados.md) |
| 5 | Formativa · Checkpoint 3 | Notebook de pré-processamento + revisão para a AV1 | [`aula05_…`](aula05_checkpoint3_e_revisao_av1.md) |
| 6 | Formativa | Interpretar o modelo linear pronto | [`aula06_…`](aula06_interpretar_modelo_linear.md) |
| 7 | Formativa | Ficha do modelo + quiz formativo | [`aula07_…`](aula07_ficha_do_modelo_e_quiz.md) |
| 8 | Formativa | Árvore com fichas + mini-relatório comparativo | [`aula08_…`](aula08_arvore_com_fichas_e_mini_relatorio.md) |
| 9 | Formativa · Checkpoint 4 | Tabela de experimentos com Random Forest | [`aula09_…`](aula09_checkpoint4_tabela_de_experimentos.md) |
| 10 | **Somativa · P1 (individual)** | Avaliação prática | [`aula10_…`](aula10_avaliacao_pratica.md) → [`avaliacao_pratica/`](../avaliacao_pratica/README.md) |
| 11 | Formativa | “Qual métrica?” | [`aula11_…`](aula11_qual_metrica.md) |
| 12 | Formativa | PCA no projeto: ficha e quiz (ver nota abaixo) | [`aula12_…`](aula12_pca_ficha_e_quiz.md) |
| 13–20 | Checkpoints, laboratório, projeto não supervisionado e **projeto integrador (somativo)** | Entregas no repositório da equipe | [`projeto_integrador/`](../projeto_integrador/README.md) e [`rubrica_projeto_final.md`](../projeto_integrador/rubrica_projeto_final.md) |

<!-- PROFESSOR:INICIO -->
> **Nota (Aula 12):** o enunciado desta pasta segue o deck da Aula 12 (PCA e t-SNE). O cronograma da primeira versão do plano previa, nessa data, métricas de regressão e validação cruzada. Veja [`slides/README.md`](../slides/README.md).
<!-- PROFESSOR:FIM -->

## Questões do notebook Iris (Aulas 1 a 20)

Além das atividades acima, há **uma questão por aula**, de 1 a 20, baseada no [notebook Iris](../notebooks/iris/README.md) (10 pontos cada): [`notebook_iris/`](notebook_iris/README.md). Com elas, **todas as aulas, inclusive as de 13 a 20**, têm um enunciado individual além das entregas do projeto integrador.

## Como entregar

- **Individuais:** notebook (`.ipynb`) executado do início ao fim, ou texto, conforme o enunciado.
- **Em equipe:** na pasta/repositório da equipe (modelo em [`projeto_integrador/`](../projeto_integrador/README.md)), com *commits* de todos os integrantes.
- Fixe `random_state = 42` em tudo que sorteia e use `Pipeline` para evitar vazamento de dados.

<!-- PROFESSOR:INICIO -->
## Gabarito (professor)

Cada atividade tem um arquivo de mesmo nome em [`../gabarito/atividades_avaliativas/`](../gabarito/atividades_avaliativas/) com respostas, justificativas, exemplos preenchidos e rubrica. Os mesmos gabaritos estão nos slides ([`../slides/`](../slides/README.md)). O gabarito das questões do notebook Iris está em [`../gabarito/atividades_avaliativas/notebook_iris/`](../gabarito/atividades_avaliativas/notebook_iris/README.md). Índice: [`../gabarito/README.md`](../gabarito/README.md).
<!-- PROFESSOR:FIM -->
