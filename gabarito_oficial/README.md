# Gabarito oficial · acesso restrito à professora

> ⚠️ **Não publique esta pasta em repositório visível aos estudantes.** Mantenha o repositório **privado** ou use `python scripts/exportar.py aluno`, que gera uma cópia **sem** esta pasta.

## Como esta pasta é organizada

**Espelho do repositório:** o gabarito de um item fica no **mesmo caminho relativo** do item, dentro de `gabarito_oficial/`.

| Enunciado (estudante) | Gabarito (professora) |
|---|---|
| [`atividades_avaliativas/aula*.md`](../atividades_avaliativas/README.md) | [`atividades_avaliativas/aula*.md`](atividades_avaliativas/) |
| [`atividades_avaliativas/notebook_iris/`](../atividades_avaliativas/notebook_iris/README.md) (20 questões) | [`atividades_avaliativas/notebook_iris/`](atividades_avaliativas/notebook_iris/README.md) + pontuação em CSV |
| [`atividades_avaliativas/ibge/`](../atividades_avaliativas/ibge/README.md) | [`atividades_avaliativas/ibge/`](atividades_avaliativas/ibge/README.md) |
| [`atividades_avaliativas/duplas_iris/`](../atividades_avaliativas/duplas_iris/README.md) | [`atividades_avaliativas/duplas_iris/`](atividades_avaliativas/duplas_iris/README.md) |
| [`avaliacoes/`](../avaliacoes/README.md) (Bancos 1 e 2, 20 questões) | [`avaliacoes/`](avaliacoes/README.md) (chaves e rubricas em CSV) e [`documentos/`](documentos/README.md) (cadernos do professor) |
| [`avaliacao_pratica/`](../avaliacao_pratica/README.md) | [`avaliacao_pratica/`](avaliacao_pratica/README.md) |
| [`projeto_integrador/`](../projeto_integrador/README.md) | [`projeto_integrador/`](projeto_integrador/README.md) |
| [`notebooks/ciclo_1_a_6/iris/`](../notebooks/ciclo_1_a_6/iris/README.md) | [`notebooks/ciclo_1_a_6_iris/`](notebooks/README.md) |
| [`src/aulas/`](../src/aulas) | [`codigo/`](codigo/) |

## Conteúdo

| Item | Onde | O que tem |
|---|---|---|
| Apostila com gabarito comentado | [`documentos/Apostila_Machine_Learning_Aplicado.docx`](documentos/Apostila_Machine_Learning_Aplicado.docx) | 20 capítulos; a **Parte II** traz o gabarito de todas as atividades |
| Cadernos do professor, Banco 1 e Banco 2 | [`documentos/`](documentos/README.md) | 30 objetivas, 30 discursivas, 30 de pesquisa e 10 do projeto final, com respostas, justificativas e critérios |
| **Gabarito oficial das 20 questões do notebook Iris** | [`documentos/ML_Aplicado_Iris_Gabarito_Oficial_Questoes_1_a_20.docx`](documentos/ML_Aplicado_Iris_Gabarito_Oficial_Questoes_1_a_20.docx) | itens a–d de cada questão, critérios e quadro-resumo de 200 pontos |
| Guia do professor do notebook Iris | [`documentos/ML_Aplicado_Iris_Guia_do_Professor_Procedimentos_e_Gabarito.docx`](documentos/ML_Aplicado_Iris_Guia_do_Professor_Procedimentos_e_Gabarito.docx) (e `.pdf`) | procedimentos aula a aula, resultados-chave e gabarito comentado |
| Chaves das objetivas e rubricas do projeto final | [`avaliacoes/`](avaliacoes/README.md) | CSV dos Bancos 1 e 2 |
| Gabarito das atividades (Aulas 1 a 12) | [`atividades_avaliativas/`](atividades_avaliativas/) | um arquivo por aula, de mesmo nome do enunciado |
| 20 questões do notebook Iris | [`atividades_avaliativas/notebook_iris/`](atividades_avaliativas/notebook_iris/README.md) | gabarito item a item; pontuação em [`notebook_iris_pontuacao.csv`](atividades_avaliativas/notebook_iris/notebook_iris_pontuacao.csv) |
| Atividades IBGE e atividade de Estatística | [`atividades_avaliativas/ibge/`](atividades_avaliativas/ibge/README.md) | notebooks do professor e cadernos de questões e gabarito |
| Atividade em duplas (Iris) | [`atividades_avaliativas/duplas_iris/`](atividades_avaliativas/duplas_iris/README.md) | solução do notebook e rubrica |
| Avaliação prática (Aula 10) | [`avaliacao_pratica/`](avaliacao_pratica/README.md) | solução executável, valores de referência (slide 37), rubrica com níveis; 2ª chamada (base Wine) |
| Projeto integrador | [`projeto_integrador/`](projeto_integrador/README.md) | guia de correção das 10 entregas, **exemplo resolvido executável** e ficha de notas |
| Ciclo 1–6 com Iris | [`notebooks/ciclo_1_a_6_iris/`](notebooks/README.md) | **gabarito final em Python** (notebook executado e `.py`) com quadro de conferência |
| Slides com gabarito | [`../slides/`](../slides/README.md) | 20 decks (40 slides cada), gabarito nos últimos slides |

## Conferência automática

`pytest` (na raiz) verifica: 30 objetivas com 6 respostas por letra; cada questão do projeto somando 10 pontos; cada atividade, questão e parte IBGE com o seu gabarito; as chaves dos Bancos 1 e 2 balanceadas e diferentes entre si; as soluções da avaliação prática e o exemplo resolvido do projeto executando e reproduzindo os valores de referência; e o gabarito final do ciclo 1–6 passando nas suas 21 verificações.

## Atenção

- O caderno do estudante e o do professor foram gerados com a **mesma ordem de alternativas**. Se você embaralhar as questões, atualize a folha de correção.
- Valores numéricos obtidos ao executar código podem variar levemente com a versão das bibliotecas.
- Pesos e rubricas são **propostas didáticas**: ajuste ao plano de ensino.
