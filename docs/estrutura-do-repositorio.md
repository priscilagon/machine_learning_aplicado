# Estrutura do repositório

Árvore comentada do repositório **completo (professor)**.
Gerada por `python scripts/gerar_arvore.py`; não edite à mão.

```
ml-aplicado-cetam/
├── .github/  ← CI, modelo de pull request e de issue
│   ├── ISSUE_TEMPLATE/
│   │   └── duvida-ou-erro.md
│   ├── workflows/
│   │   └── ci.yml
│   └── PULL_REQUEST_TEMPLATE.md
├── atividades_avaliativas/  ← ATIVIDADES AVALIATIVAS: enunciado e rubrica de cada aula
│   ├── notebook_iris/  ← 20 questões, uma por aula, baseadas no notebook Iris  (21 arquivos)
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
│   └── README.md
├── data/  ← bases de dados de exemplo
│   └── exemplo/  ← base sintética das Aulas 3, 4 e 5
│       └── dados.csv
├── docs/  ← documentação
│   ├── professor/  ← plano de ensino e guia de publicação (somente professor)
│   │   ├── plano-de-ensino/  (1 arquivo)
│   │   └── publicar-no-github.md
│   ├── cronograma.md  ← 20 aulas: tema, fase, avaliação, código, entrega, questão do notebook
│   ├── estrutura-do-repositorio.md  ← este arquivo (gerado por scripts/gerar_arvore.py)
│   └── fluxo-git.md  ← como a equipe usa Git/GitHub
├── gabarito/  ← GABARITO OFICIAL (somente professor)
│   ├── atividades_avaliativas/  ← gabarito de cada atividade e das 20 questões do notebook Iris
│   │   ├── notebook_iris/  (21 arquivos)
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
│   ├── material/  ← apostila com gabarito, cadernos do professor, guia do professor do notebook Iris
│   │   ├── Apostila_Machine_Learning_Aplicado.docx
│   │   ├── Avaliacoes_Banco2_Machine_Learning_Aplicado_Professor.docx
│   │   ├── Avaliacoes_Machine_Learning_Aplicado_Professor.docx
│   │   └── ML_Aplicado_Iris_Guia_do_Professor_Procedimentos_e_Gabarito.docx
│   ├── projeto_integrador/  ← guia de correção, exemplo resolvido executável, ficha de notas
│   │   ├── exemplo_resolvido/  (18 arquivos)
│   │   ├── ficha_de_avaliacao.csv
│   │   ├── guia_de_correcao.md
│   │   └── README.md
│   ├── notebook_iris_pontuacao.csv
│   ├── objetivas_gabarito.csv
│   ├── objetivas_gabarito_banco2.csv
│   ├── README.md
│   ├── rubrica_projeto_final.csv
│   └── rubrica_projeto_final_banco2.csv
├── notebooks/  ← NOTEBOOKS PARA O GOOGLE COLAB (Aulas 1 a 20)
│   ├── ciclo_1_a_6/  ← demonstração curta do ciclo de ML
│   │   ├── ciclo_ml_1_a_6.ipynb
│   │   ├── ciclo_ml_1_a_6.py
│   │   ├── clientes_internet_ficticio.csv
│   │   ├── README.md
│   │   └── requirements.txt
│   ├── iris/  ← projeto completo com a base Iris, modelo de implementação
│   │   ├── iris.csv
│   │   ├── ML_Aplicado_Iris_Completo_Aulas_1_a_20.ipynb
│   │   └── README.md
│   ├── provedor_ficticio/  ← projeto completo com o caso fictício do provedor de internet
│   │   ├── assinantes_internet_ficticio.csv
│   │   ├── ML_Aplicado_Projeto_Completo_Aulas_1_a_20.ipynb
│   │   └── README.md
│   └── README.md
├── projeto_integrador/  ← PROJETO INTEGRADOR: modelo completo para cada equipe
│   ├── data/
│   │   ├── processed/  (1 arquivo)
│   │   ├── raw/  (1 arquivo)
│   │   └── README.md
│   ├── docs/  ← canvas, dicionário, diário, experimentos, LGPD, checklists
│   │   ├── 01_canvas_projeto_ml.md
│   │   ├── 02_dicionario_de_dados.md
│   │   ├── 03_diario_de_transformacoes.md
│   │   ├── 04_tabela_de_experimentos.csv
│   │   ├── 05_lgpd_e_etica.md
│   │   ├── 06_checklist_reprodutibilidade.md
│   │   ├── 07_roteiro_relatorio_e_apresentacao.md
│   │   └── 08_autoavaliacao_e_avaliacao_entre_pares.md
│   ├── notebooks/  ← 01 exploração a 05 não supervisionado
│   │   ├── 01_exploracao.ipynb
│   │   ├── 02_preprocessamento.ipynb
│   │   ├── 03_modelagem.ipynb
│   │   ├── 04_avaliacao.ipynb
│   │   └── 05_nao_supervisionado.ipynb
│   ├── reports/
│   │   ├── apresentacao/  (1 arquivo)
│   │   ├── figures/  (1 arquivo)
│   │   └── relatorio.md
│   ├── src/  ← pacote Python do projeto
│   │   └── projeto_ml/  (5 arquivos)
│   ├── tests/
│   │   └── test_projeto_smoke.py
│   ├── .gitignore
│   ├── EQUIPE.md
│   ├── pytest.ini
│   ├── README.md
│   ├── requirements.txt
│   └── rubrica_projeto_final.md
├── scripts/  ← ferramentas de manutenção
│   ├── definir_repositorio.py  ← ajusta os botões do Colab para o endereço no GitHub
│   ├── exportar.py  ← gera a versão do estudante e o modelo de equipe
│   ├── gerar_arvore.py  ← gera esta árvore
│   ├── gerar_dados_exemplo.py  ← gera data/exemplo/dados.csv
│   └── verificar_links.py  ← confere links relativos nos .md
├── slides/  ← decks das Aulas 1 a 20 com gabarito (somente professor)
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
│   └── aulas/  ← um arquivo por aula (aula01_… a aula18_…)
│       ├── aula01_fundamentos_de_machine_learning.py
│       ├── aula03_coleta_e_selecao_de_dados_tipos_de_var.py
│       ├── aula04_preparacao_de_dados_i.py
│       ├── aula05_preparacao_de_dados_ii.py
│       ├── aula06_modelos_supervisionados_i.py
│       ├── aula07_modelos_supervisionados_ii.py
│       ├── aula08_modelos_supervisionados_iii.py
│       ├── aula09_modelos_supervisionados_iv.py
│       ├── aula10_modelos_supervisionados_v.py
│       ├── aula11_avaliacao_e_validacao_i.py
│       ├── aula12_avaliacao_e_validacao_ii.py
│       ├── aula13_overfitting_underfitting_regularizacao.py
│       ├── aula14_aprendizado_nao_supervisionado_i.py
│       ├── aula15_aprendizado_nao_supervisionado_ii.py
│       ├── aula16_aprendizado_nao_supervisionado_iii.py
│       ├── aula17_reducao_de_dimensionalidade.py
│       ├── aula18_boas_praticas_e_reprodutibilidade.py
│       └── aula18_comandos_git.sh
├── tests/  ← testes automáticos (rodam no CI)
│   ├── test_estrutura.py
│   ├── test_exemplos_aulas.py
│   └── test_gabarito.py
├── .gitignore
├── LICENSE  ← licença do código (preencher o titular)
├── pytest.ini  ← configuração dos testes
├── README.md  ← porta de entrada: estrutura, como começar, mapa do curso
└── requirements.txt  ← bibliotecas do curso
```

## Onde está cada coisa

| Quero… | Vá para |
|---|---|
| Ver o código de uma aula | `src/aulas/` |
| Rodar um projeto completo no Colab | `notebooks/` (abra o `.ipynb` pelo botão do README) |
| Ver o que será avaliado em cada aula | `atividades_avaliativas/` |
| Treinar com questões | `avaliacoes/` (Banco 1, Banco 2, 20 questões do notebook Iris) |
| Fazer a avaliação prática | `avaliacao_pratica/` |
| Montar o projeto da equipe | `projeto_integrador/` |
| Ver o cronograma | `docs/cronograma.md` |
| Conferir respostas e critérios (professor) | `gabarito/` |
| Ver os slides das aulas (professor) | `slides/` |
| Publicar no GitHub | `docs/professor/publicar-no-github.md` |
