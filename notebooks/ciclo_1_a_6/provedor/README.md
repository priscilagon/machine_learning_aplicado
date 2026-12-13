# Ciclo de ML, etapas 1 a 6, em Python (demonstração prática)

Material do componente **Machine Learning Aplicado** (CETAM, Técnico em Inteligência Artificial).
Caso **fictício**: um provedor de internet de Manaus quer prever quais clientes têm maior chance de
**cancelar** o serviço, para priorizar a equipe de retenção. Nenhum dado é real.

## Arquivos

| Arquivo | Para quê |
|---|---|
| `ciclo_ml_1_a_6.py` | Código completo, em células `# %%` (VS Code, Spyder, Colab via upload) |
| `ciclo_ml_1_a_6.ipynb` | O mesmo código como notebook, com textos explicativos (Google Colab) |
| `clientes_internet_ficticio.csv` | Base fictícia: 1.012 linhas e 13 colunas (12 repetidas, ausentes, valores impossíveis e extremos de propósito) |
| `requirements.txt` | Bibliotecas usadas |
| `saida/` | Criada ao executar: figuras, tabelas, resumo e modelo salvo |

## Como executar

**Google Colab**
1. Acesse <https://colab.research.google.com> e faça *Arquivo > Fazer upload de notebook* com o `.ipynb`.
2. (Opcional) Envie o `clientes_internet_ficticio.csv` pelo painel de arquivos (ícone de pasta). Se ele não estiver lá, o código **gera** a mesma base sozinho.
3. *Ambiente de execução > Executar tudo*.

**VS Code**
1. Instale as extensões *Python* e *Jupyter*.
2. No terminal: `python -m venv .venv`, ative (`source .venv/bin/activate`; no Windows, `.venv\Scripts\activate`) e rode `pip install -r requirements.txt`.
3. Abra o `.py` e use *Run Cell* em cada bloco `# %%`, ou rode tudo com `python ciclo_ml_1_a_6.py`.

## As seis etapas no código

| Etapa | O que o código faz |
|:-:|---|
| 1. Definição do problema | Canvas: pergunta, decisão, alvo, critério de sucesso (recall ≥ 0,70 e precisão ≥ 0,50, **definido antes**), baseline e riscos |
| 2. Coleta e exploração | Lê (ou gera) o CSV; dicionário de dados; qualidade (ausentes, duplicadas, impossíveis, extremos); 4 gráficos; nota sobre LGPD |
| 3. Pré-processamento | Limpeza fixa; divisão estratificada **antes** de aprender qualquer coisa; `Pipeline` com imputação, limite de extremos, escala e one-hot; diário de transformações |
| 4. Modelagem | Baseline, regressão logística (2 versões), árvore, Random Forest; validação cruzada de 5 dobras no treino; busca em grade; tabela de experimentos; limiar escolhido por validação cruzada |
| 5. Avaliação | Teste usado **uma única vez**; métricas, matriz de confusão, ROC; importância por permutação; análise dos erros; comparação com a meta |
| 6. Comunicação | Resumo de 5 linhas para o público não técnico, limitações e riscos, números para a equipe técnica, modelo salvo (`joblib`) e uso com um cliente novo |

## Resultado de referência (semente 42)

Com scikit-learn 1.9.1, pandas 3.0.5 e numpy 2.5.3: modelo escolhido, **regressão logística** (limiar 0,35, escolhido por validação cruzada).
No teste (200 clientes, 48 cancelamentos): **recall 0,750**, **precisão 0,766**, F1 0,758 e AUC 0,919; achou 36 dos 48 cancelamentos, deixou passar 12 e fez 11 alarmes falsos.
A meta foi atingida, mas com 48 cancelamentos no teste **um caso muda o recall em 2,1 pontos**. Em outras versões das bibliotecas, os números podem variar um pouco.

## Limites e cuidados

- Os dados são sintéticos: o relacionamento entre as variáveis e o cancelamento foi **criado por código**, então o desempenho não diz nada sobre clientes reais.
- Importância das variáveis não é causa.
- Em um projeto real, aplique a LGPD: finalidade, base legal, minimização e anonimização; e não use a pontuação de risco para negar atendimento ou benefícios.

## Referências

**Metodologia do ciclo de vida**
- CHAPMAN, P. et al. **CRISP-DM 1.0: step-by-step data mining guide.** SPSS Inc., 2000.
- GÉRON, A. **Hands-On Machine Learning with Scikit-Learn, Keras, and TensorFlow.** 3. ed. Sebastopol: O'Reilly Media, 2022. (Edição em português: *Mãos à obra: aprendizado de máquina com Scikit-Learn, Keras & TensorFlow*, Alta Books.)
- HASTIE, T.; TIBSHIRANI, R.; FRIEDMAN, J. **The Elements of Statistical Learning.** 2. ed. New York: Springer, 2009.

**Bibliotecas Python**
- PEDREGOSA, F. et al. Scikit-learn: machine learning in Python. **Journal of Machine Learning Research**, v. 12, p. 2825-2830, 2011.
- HARRIS, C. R. et al. Array programming with NumPy. **Nature**, v. 585, p. 357-362, 2020.
- MCKINNEY, W. Data structures for statistical computing in Python. In: **Proceedings of the 9th Python in Science Conference**, 2010. p. 56-61.
- HUNTER, J. D. Matplotlib: a 2D graphics environment. **Computing in Science & Engineering**, v. 9, n. 3, p. 90-95, 2007.

**Documentação** (conferir a versão instalada)
- Scikit-learn, *User Guide*: <https://scikit-learn.org/stable/user_guide.html>
- Scikit-learn, *Pipelines and composite estimators*: <https://scikit-learn.org/stable/modules/compose.html>
- Scikit-learn, *Cross-validation*: <https://scikit-learn.org/stable/modules/cross_validation.html>
- Scikit-learn, *Metrics and scoring*: <https://scikit-learn.org/stable/modules/model_evaluation.html>
- Scikit-learn, *Permutation feature importance*: <https://scikit-learn.org/stable/modules/permutation_importance.html>
- Google Colaboratory: <https://colab.research.google.com>

**Legislação**
- BRASIL. **Lei nº 13.709, de 14 de agosto de 2018** (Lei Geral de Proteção de Dados Pessoais, LGPD).
