# Notebook Iris: projeto completo, Aulas 1 a 20

[![Abrir no Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/priscilagon/machine_learning_aplicado/blob/main/notebooks/iris/ML_Aplicado_Iris_Completo_Aulas_1_a_20.ipynb)

Um único notebook para o Google Colab que percorre **todo o conteúdo do componente** usando a base **Iris** (Fisher, 1936; cópia do repositório UCI, 150 flores) como caso único. É o **modelo de implementação** do curso.

| Item | Detalhe |
|---|---|
| Arquivo | [`ML_Aplicado_Iris_Completo_Aulas_1_a_20.ipynb`](ML_Aplicado_Iris_Completo_Aulas_1_a_20.ipynb) (já executado: as saídas aparecem na visualização do GitHub) |
| Dados | [`iris.csv`](iris.csv) (também **embutido** na Célula 1.1: o notebook roda no Colab sem enviar o arquivo) |
| Tamanho | 204 células (82 de código), mais de 120 tabelas numeradas e 33 figuras |
| Problemas | classificação (espécie), regressão (comprimento da pétala), agrupamento (K-Means, hierárquico, DBSCAN) e redução de dimensionalidade (PCA, t-SNE) |
| Canvas | Canvas de projeto (Célula 2.1) e **Canvas de proposta de projeto** (Célula 2.4), com uma coluna para a equipe preencher |
| Convenções | células numeradas `A.B`; tabelas com **linhas e colunas numeradas**, alinhadas e com vírgula decimal (função `mostrar()`); comentários descritivos no código; uma **Questão** ao fim de cada aula |
| Semente | `SEED = 42` em todo o notebook |

## Como usar

1. **Google Colab:** clique no botão acima (depois de definir o repositório, veja [`../README.md`](../README.md)) ou use *Arquivo > Fazer upload de notebook*.
2. *Ambiente de execução > Executar tudo* (as aulas dependem das anteriores).
3. Leia o texto de cada aula, observe as tabelas numeradas e responda à **Questão** da aula. As mesmas 20 questões, com enunciados completos, estão em [`../../atividades_avaliativas/notebook_iris/`](../../atividades_avaliativas/notebook_iris/README.md).

## Honestidade dos dados

A base é **real**, mas o cenário de campo é **didático** (a íris não é uma espécie amazônica). Os dados **artificiais** (defeitos da Aula 4, coluna `codigo_etiqueta`, colunas de ruído da Aula 13, luas, círculos e pontos aleatórios) e os **custos hipotéticos** estão sempre rotulados no texto. Metas, rubricas e pesos são **propostas didáticas**.

<!-- PROFESSOR:INICIO -->
## Para o professor

O **Guia do professor** descreve os procedimentos de cada célula, os resultados-chave e traz o gabarito comentado das 20 questões: [`../../gabarito_oficial/documentos/ML_Aplicado_Iris_Guia_do_Professor_Procedimentos_e_Gabarito.docx`](../../gabarito_oficial/documentos/ML_Aplicado_Iris_Guia_do_Professor_Procedimentos_e_Gabarito.docx).
<!-- PROFESSOR:FIM -->
