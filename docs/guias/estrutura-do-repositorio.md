# Estrutura do repositório

Árvore comentada do repositório **completo (professor)**.
Gerada por `python scripts/gerar_arvore.py`; não edite à mão.

```
machine_learning_aplicado/
├── .github/  ← CI, modelo de pull request e de issue, CODEOWNERS
│   ├── ISSUE_TEMPLATE/
│   │   └── duvida-ou-erro.md
│   ├── workflows/
│   │   └── ci.yml
│   ├── CODEOWNERS
│   └── PULL_REQUEST_TEMPLATE.md
├── atividades_avaliativas/  ← ATIVIDADES AVALIATIVAS: enunciados e rubricas
│   ├── duplas_iris/  ← atividade prática em duplas com a base Iris
│   │   ├── ML_Aplicado_Atividade_Pratica_Duplas_Iris_Aluno.docx
│   │   └── README.md
│   ├── ibge/  ← atividades do projeto IBGE (partes 1 e 2)
│   │   ├── parte1_aulas_01-10/  (1 arquivo)
│   │   ├── parte2_aulas_11-20/  (1 arquivo)
│   │   └── README.md
│   ├── notebook_iris/  ← 20 questões, uma por aula, baseadas no notebook Iris
│   │   ├── questao01_programacao_tradicional_aprendizado_de_maquina.md
│   │   ├── questao02_canvas_de_projeto_vazamento_de_dados_e_criterios.md
│   │   ├── questao03_dicionario_de_dados_e_exploracao_eda.md
│   │   ├── questao04_qualidade_dos_dados_faltantes_duplicadas_e_outli.md
│   │   ├── questao05_escala_codificacao_divisao_e_pipeline_modelo_da.md
│   │   ├── questao06_regressao_linear_comprimento_da_petala.md
│   │   ├── questao07_regressao_logistica_probabilidade_odds_e_limiar.md
│   │   ├── questao08_k_nn_e_arvore_de_decisao.md
│   │   ├── questao09_random_forest.md
│   │   ├── questao10_svm_kernels_parametro_c_e_prova_pratica.md
│   │   ├── questao11_metricas_de_classificacao_matriz_de_confusao_auc.md
│   │   ├── questao12_metricas_de_regressao_e_validacao_cruzada.md
│   │   ├── questao13_overfitting_regularizacao_e_avaliacao_final_mode.md
│   │   ├── questao14_k_means_por_dentro.md
│   │   ├── questao15_escolha_de_k_e_interpretacao_dos_clusters.md
│   │   ├── questao16_hierarquico_dbscan_e_comparacao_de_metodos.md
│   │   ├── questao17_reducao_de_dimensionalidade_pca_e_t_sne.md
│   │   ├── questao18_reprodutibilidade_interpretabilidade_e_analise_d.md
│   │   ├── questao19_comunicacao_de_resultados_confianca_resumo_e_av3.md
│   │   ├── questao20_apresentacao_final_e_canvas_previsto_realizado.md
│   │   └── README.md
│   ├── aula01_quiz_diagnostico_e_classificando_problemas.md
│   ├── aula02_canvas_tres_casos.md
│   ├── aula03_classificar_variaveis_e_exploracao_inicial.md
│   ├── aula04_limpeza_de_dados.md
│   ├── aula05_checkpoint3_e_revisao_av1.md
│   ├── aula06_interpretar_modelo_linear.md
│   ├── aula07_ficha_do_modelo_e_quiz.md
│   ├── aula08_arvore_com_fichas_e_mini_relatorio.md
│   ├── aula09_checkpoint4_tabela_de_experimentos.md
│   ├── aula10_avaliacao_pratica.md
│   ├── aula11_qual_metrica.md
│   ├── aula12_pca_ficha_e_quiz.md
│   └── README.md
├── avaliacao_pratica/  ← AVALIAÇÃO PRÁTICA (Aula 10): enunciado, base, notebook, rubrica
│   ├── dados/  ← base fictícia da prova
│   │   └── academia_cancelamento.csv
│   ├── segunda_chamada/  ← versão alternativa (base Wine)
│   │   ├── avaliacao_pratica.ipynb
│   │   ├── README.md
│   │   └── rubrica.md
│   ├── avaliacao_pratica.ipynb
│   ├── README.md
│   └── rubrica.md
├── avaliacoes/  ← AVALIAÇÕES: cadernos do estudante (Banco 1, Banco 2, 20 questões do notebook Iris)
│   ├── Avaliacoes_Banco2_Machine_Learning_Aplicado_Aluno.docx
│   ├── Avaliacoes_Machine_Learning_Aplicado_Aluno.docx
│   ├── ML_Aplicado_Iris_20_Questoes_Caderno_do_Estudante.docx
│   ├── ML_Aplicado_Iris_20_Questoes_Caderno_do_Estudante.pdf
│   └── README.md
├── data/  ← bases de apoio
│   ├── exemplo/  ← base sintética das Aulas 3, 4 e 5
│   │   └── dados.csv
│   └── ibge/  ← catálogo de dados abertos do IBGE
│       └── conjunto-dados.csv
├── docs/  ← documentação
│   ├── anotacoes/  ← O QUE se estuda: anotações das 20 aulas, glossário, cronograma, plano
│   │   ├── aula_01.md
│   │   ├── aula_02.md
│   │   ├── aula_03.md
│   │   ├── aula_04.md
│   │   ├── aula_05.md
│   │   ├── aula_06.md
│   │   ├── aula_07.md
│   │   ├── aula_08.md
│   │   ├── aula_09.md
│   │   ├── aula_10.md
│   │   ├── aula_11.md
│   │   ├── aula_12.md
│   │   ├── aula_13.md
│   │   ├── aula_14.md
│   │   ├── aula_15.md
│   │   ├── aula_16.md
│   │   ├── aula_17.md
│   │   ├── aula_18.md
│   │   ├── aula_19.md
│   │   ├── aula_20.md
│   │   ├── cronograma.md
│   │   ├── glossario.md
│   │   ├── plano-das-20-aulas.md
│   │   └── README.md
│   ├── guias/  ← COMO usar e trabalhar: estudante, avaliação, convenções, Git, estrutura
│   │   ├── convencoes.md
│   │   ├── estrutura-do-repositorio.md
│   │   ├── fluxo-git.md
│   │   ├── guia-de-avaliacao.md
│   │   └── guia-do-estudante.md
│   ├── professor/  ← plano de ensino, guia da professora, publicação, migração (somente professora)
│   │   ├── plano-de-ensino/  (1 arquivo)
│   │   ├── guia-do-professor.md
│   │   ├── migracao-do-repositorio-antigo.md
│   │   ├── migracao-mapa.csv
│   │   └── publicar-no-github.md
│   └── README.md
├── gabarito_oficial/  ← GABARITO OFICIAL (somente professora), espelha as pastas dos enunciados
│   ├── atividades_avaliativas/  ← gabarito de cada atividade, das 20 questões do Iris, do IBGE e das duplas
│   │   ├── duplas_iris/  (2 arquivos)
│   │   ├── ibge/  (6 arquivos)
│   │   ├── notebook_iris/  (22 arquivos)
│   │   ├── aula01_quiz_diagnostico_e_classificando_problemas.md
│   │   ├── aula02_canvas_tres_casos.md
│   │   ├── aula03_classificar_variaveis_e_exploracao_inicial.md
│   │   ├── aula04_limpeza_de_dados.md
│   │   ├── aula05_checkpoint3_e_revisao_av1.md
│   │   ├── aula06_interpretar_modelo_linear.md
│   │   ├── aula07_ficha_do_modelo_e_quiz.md
│   │   ├── aula08_arvore_com_fichas_e_mini_relatorio.md
│   │   ├── aula09_checkpoint4_tabela_de_experimentos.md
│   │   ├── aula10_avaliacao_pratica.md
│   │   ├── aula11_qual_metrica.md
│   │   └── aula12_pca_ficha_e_quiz.md
│   ├── avaliacao_pratica/  ← solução executável, valores de referência, rubrica com níveis
│   │   ├── segunda_chamada/  (2 arquivos)
│   │   ├── README.md
│   │   └── solucao.py
│   ├── avaliacoes/  ← chaves das objetivas e rubricas do projeto final (CSV)
│   │   ├── objetivas_gabarito.csv
│   │   ├── objetivas_gabarito_banco2.csv
│   │   ├── README.md
│   │   ├── rubrica_projeto_final.csv
│   │   └── rubrica_projeto_final_banco2.csv
│   ├── codigo/  ← respostas em código das atividades
│   │   ├── aula04_preparacao_de_dados_i_gabarito.py
│   │   ├── aula05_preparacao_de_dados_ii_gabarito.py
│   │   ├── aula07_modelos_supervisionados_ii_gabarito.py
│   │   ├── aula08_modelos_supervisionados_iii_gabarito.py
│   │   ├── aula10_modelos_supervisionados_v_gabarito.py
│   │   ├── aula15_aprendizado_nao_supervisionado_ii_gabarito.py
│   │   ├── aula16_aprendizado_nao_supervisionado_iii_gabarito.py
│   │   ├── aula17_reducao_de_dimensionalidade_gabarito.py
│   │   └── aula18_boas_praticas_e_reprodutibilidade_gabarito.py
│   ├── documentos/  ← apostila, cadernos do professor, guias e gabaritos oficiais (.docx e .pdf)
│   │   ├── Apostila_Machine_Learning_Aplicado.docx
│   │   ├── Avaliacoes_Banco2_Machine_Learning_Aplicado_Professor.docx
│   │   ├── Avaliacoes_Machine_Learning_Aplicado_Professor.docx
│   │   ├── ML_Aplicado_Iris_Gabarito_Oficial_Questoes_1_a_20.docx
│   │   ├── ML_Aplicado_Iris_Guia_do_Professor_Procedimentos_e_Gabarito.docx
│   │   ├── ML_Aplicado_Iris_Guia_do_Professor_Procedimentos_e_Gabarito.pdf
│   │   └── README.md
│   ├── notebooks/  ← gabarito final em Python do ciclo 1 a 6 (Iris)
│   │   ├── ciclo_1_a_6_iris/  (3 arquivos)
│   │   └── README.md
│   ├── projeto_integrador/  ← guia de correção, exemplo resolvido executável, ficha de notas
│   │   ├── exemplo_resolvido/  (18 arquivos)
│   │   ├── ficha_de_avaliacao.csv
│   │   ├── guia_de_correcao.md
│   │   └── README.md
│   └── README.md
├── notebooks/  ← NOTEBOOKS PARA O GOOGLE COLAB
│   ├── ciclo_1_a_6/  ← ciclo de ML, etapas 1 a 6: iris/ (com exercícios) e provedor/
│   │   ├── iris/  (2 arquivos)
│   │   ├── provedor/  (5 arquivos)
│   │   └── README.md
│   ├── ibge/  ← projeto completo e guia com os dados abertos do IBGE
│   │   ├── Guia_Completo_Machine_Learning_IBGE.ipynb
│   │   ├── ML_Aplicado_IBGE_Completo_Aulas_1_a_20.ipynb
│   │   └── README.md
│   ├── iris/  ← projeto completo com a base Iris (Aulas 1 a 20), modelo de implementação
│   │   ├── iris.csv
│   │   ├── ML_Aplicado_Iris_Completo_Aulas_1_a_20.ipynb
│   │   └── README.md
│   ├── provedor_ficticio/  ← projeto completo com o caso fictício do provedor de internet
│   │   ├── assinantes_internet_ficticio.csv
│   │   ├── ML_Aplicado_Projeto_Completo_Aulas_1_a_20.ipynb
│   │   └── README.md
│   └── README.md
├── projeto_integrador/  ← MODELO do projeto em equipe (vira o repositório de cada equipe)
│   ├── data/  (3 arquivos)
│   ├── docs/  (8 arquivos)
│   ├── notebooks/  (5 arquivos)
│   ├── reports/  (3 arquivos)
│   ├── src/  (5 arquivos)
│   ├── tests/  (1 arquivo)
│   ├── .gitignore
│   ├── EQUIPE.md
│   ├── pytest.ini
│   ├── README.md
│   ├── requirements.txt
│   └── rubrica_projeto_final.md
├── projetos_referencia/  ← projetos prontos para estudar
│   ├── ibge/  ← popularidade e perfis dos dados abertos do IBGE
│   │   ├── apresentacao/  (1 arquivo)
│   │   ├── canvas/  (1 arquivo)
│   │   ├── modelo-repositorio-do-aluno/  (2 arquivos)
│   │   ├── proposta-nao-supervisionado/  (1 arquivo)
│   │   ├── relatorio/  (1 arquivo)
│   │   ├── checklist-reprodutibilidade.md
│   │   ├── cronograma.md
│   │   ├── README.md
│   │   └── rubrica.md
│   ├── iris_entrega/  ← entrega final com a base Iris (modelos, métricas, README)
│   │   ├── iris.csv
│   │   ├── metricas.json
│   │   ├── modelo_classificacao.joblib
│   │   ├── modelo_regressao.joblib
│   │   ├── README.md
│   │   └── requirements.txt
│   └── README.md
├── scripts/  ← ferramentas de manutenção
│   ├── definir_repositorio.py  ← ajusta os botões do Colab (.md e .ipynb) para o endereço no GitHub
│   ├── exportar.py  ← gera a versão do estudante e o modelo de equipe
│   ├── gerar_arvore.py  ← gera esta árvore
│   ├── gerar_dados_exemplo.py  ← gera data/exemplo/dados.csv
│   └── verificar_links.py  ← confere links relativos nos .md
├── slides/  ← decks das Aulas 1 a 20 com gabarito (somente professora)
│   ├── Aula01_Fundamentos_de_Machine_Learning.pptx
│   ├── Aula02_Etapas_de_um_Projeto_de_ML.pptx
│   ├── Aula03_Fontes_e_Exploracao_de_Dados.pptx
│   ├── Aula04_Ausentes_e_Outliers.pptx
│   ├── Aula05_Escala_Encoding_e_Pipeline.pptx
│   ├── Aula06_Regressao_Linear.pptx
│   ├── Aula07_Regressao_Logistica.pptx
│   ├── Aula08_kNN_e_Arvores_de_Decisao.pptx
│   ├── Aula09_Random_Forest.pptx
│   ├── Aula10_SVM_e_Prova_Pratica.pptx
│   ├── Aula11_Metricas_e_Matriz_de_Confusao.pptx
│   ├── Aula12_PCA_e_tSNE.pptx
│   ├── Aula13_Overfitting_e_Regularizacao.pptx
│   ├── Aula14_Agrupamento_com_K-Means.pptx
│   ├── Aula15_Escolha_de_k_e_Interpretacao_de_Clusters.pptx
│   ├── Aula16_Agrupamento_Hierarquico_e_DBSCAN.pptx
│   ├── Aula17_PCA_e_tSNE_nos_Clusters.pptx
│   ├── Aula18_Reprodutibilidade_Git_e_Interpretabilidade.pptx
│   ├── Aula19_Comunicacao_de_Resultados_e_Ensaio.pptx
│   ├── Aula20_Apresentacoes_Finais_e_Encerramento.pptx
│   └── README.md
├── src/  ← CÓDIGO-FONTE
│   ├── aulas/  ← um arquivo por aula (aula01_… a aula18_…)
│   │   ├── aula01_fundamentos_de_machine_learning.py
│   │   ├── aula03_coleta_e_selecao_de_dados_tipos_de_var.py
│   │   ├── aula04_preparacao_de_dados_i.py
│   │   ├── aula05_preparacao_de_dados_ii.py
│   │   ├── aula06_modelos_supervisionados_i.py
│   │   ├── aula07_modelos_supervisionados_ii.py
│   │   ├── aula08_modelos_supervisionados_iii.py
│   │   ├── aula09_modelos_supervisionados_iv.py
│   │   ├── aula10_modelos_supervisionados_v.py
│   │   ├── aula11_avaliacao_e_validacao_i.py
│   │   ├── aula12_avaliacao_e_validacao_ii.py
│   │   ├── aula13_overfitting_underfitting_regularizacao.py
│   │   ├── aula14_aprendizado_nao_supervisionado_i.py
│   │   ├── aula15_aprendizado_nao_supervisionado_ii.py
│   │   ├── aula16_aprendizado_nao_supervisionado_iii.py
│   │   ├── aula17_reducao_de_dimensionalidade.py
│   │   ├── aula18_boas_praticas_e_reprodutibilidade.py
│   │   └── aula18_comandos_git.sh
│   └── ibge/  ← consulta à API do IBGE
│       └── consultaIBGE.py
├── tests/  ← testes automáticos (rodam no CI)
│   ├── test_estrutura.py
│   ├── test_exemplos_aulas.py
│   └── test_gabarito.py
├── .gitattributes
├── .gitignore
├── CHANGELOG.md  ← histórico de mudanças
├── CITATION.cff  ← como citar este material
├── CONTRIBUTING.md  ← como contribuir e conferir antes do pull request
├── LICENSE  ← licença do código (preencher o titular)
├── pytest.ini  ← configuração dos testes
├── README.md  ← porta de entrada: visão geral, como começar, mapa do curso
└── requirements.txt  ← bibliotecas do curso
```

## Onde está cada coisa

| Quero… | Vá para |
|---|---|
| Ver o código de uma aula | `src/aulas/` |
| Rodar um projeto completo no Colab | `notebooks/` (abra o `.ipynb` pelo botão do README) |
| Ver o que será avaliado em cada aula | `atividades_avaliativas/` |
| Estudar a teoria de uma aula | `docs/anotacoes/` |
| Treinar com questões | `avaliacoes/` (Banco 1, Banco 2, 20 questões do notebook Iris) |
| Ver um projeto pronto | `projetos_referencia/` |
| Fazer a avaliação prática | `avaliacao_pratica/` |
| Montar o projeto da equipe | `projeto_integrador/` |
| Ver o cronograma | `docs/anotacoes/cronograma.md` |
| Entender as convenções do repositório | `docs/guias/convencoes.md` |
| Conferir respostas e critérios (professor) | `gabarito_oficial/` |
| Ver os slides das aulas (professor) | `slides/` |
| Publicar no GitHub | `docs/professor/publicar-no-github.md` |
| Ver o que mudou em relação ao repositório antigo | `docs/professor/migracao-do-repositorio-antigo.md` |
