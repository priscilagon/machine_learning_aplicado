# Guia de correção — Projeto integrador (10 entregas × 10 pontos)

**Uso exclusivo do professor.** Os critérios e pontos são os de [`rubrica_projeto_final.csv`](../avaliacoes/rubrica_projeto_final.csv). Níveis aplicados a **cada critério**: 100% (atende plenamente), 75% (pequenas falhas), 50% (parcial), 25% (insuficiente), 0 (ausente). Os exemplos citados vêm do [exemplo resolvido](exemplo_resolvido/README.md).

**Regras transversais**

- **Vazamento de dados** (ajuste de escala/imputação na base inteira, escolha de modelo ou limiar pelo teste, uso do teste mais de uma vez) reduz as entregas 4, 6 e 7 e deve ser comentado com a equipe.
- **Honestidade vale mais que número bonito:** um critério de sucesso não atingido, mas bem reportado e discutido, **não** perde pontos (veja o exemplo: recall 0,929 contra meta de 0,95).
- **Reprodutibilidade:** o notebook deve rodar do início ao fim num ambiente limpo (`pip install -r requirements.txt`).
- Aceite problemas, bases e modelos diferentes do exemplo, desde que o procedimento esteja correto. Bases de dados fictícias devem ser declaradas como tais.

---

## Entrega 1 — Problema e Canvas de Projeto de ML

| Critério | Pts | Nota 10 (referência) |
|---|:-:|---|
| Problema real, relevante e bem delimitado | 2 | Pergunta específica, usuário e decisão afetada claros; escopo e “fora do escopo” declarados |
| Tradução para ML (tipo e alvo) | 2 | Tipo correto (classificação, regressão ou agrupamento) e alvo definido e mensurável |
| Critério de sucesso mensurável | 2 | **Métrica + valor + conjunto de avaliação** (ex.: recall ≥ 95% no teste, precisão ≥ 90%) |
| Baseline definido | 2 | Referência concreta (classe majoritária, média, regra simples) com seu valor |
| Riscos e impactos | 2 | Quem é prejudicado por um erro, dados pessoais, viés |

**Erros comuns:** critério vago (“o modelo deve ser bom”); features que só existem depois do fato (vazamento conceitual); alvo que não é medido; baseline ausente.
**Perguntas orais:** quem usa o resultado e que decisão muda? Que dado você teria **no momento** da previsão?

## Entrega 2 — Dados, licença, dicionário e LGPD

| Critério | Pts | Nota 10 (referência) |
|---|:-:|---|
| Fonte, licença e características | 3 | Fonte com link, data de acesso, licença, linhas × colunas, período |
| Dicionário de dados | 3 | **Todas** as colunas: descrição, tipo estatístico, unidade, faixa, % de ausentes |
| LGPD | 3 | Identifica dados pessoais/sensíveis, finalidade, minimização e proteção; cita a LGPD (ex.: art. 11 para saúde) |
| Clareza e organização | 1 | Tabela legível, sem colunas esquecidas |

**Erros comuns:** licença não verificada; tipo estatístico confundido (CEP como número); “não há dados pessoais” sem justificar; dados reais pessoais versionados no GitHub.
**Perguntas orais:** o que faria se a base tivesse nome ou CPF? Pode publicar esta base?

## Entrega 3 — Análise exploratória dos dados

| Critério | Pts | Nota 10 (referência) |
|---|:-:|---|
| Estatísticas e qualidade | 3 | `shape`, `info`, `describe`, ausentes, duplicatas, outliers, distribuição do alvo |
| Gráficos | 3 | Ao menos 4 gráficos adequados ao tipo de variável, com título e eixos |
| Interpretação | 3 | Conclusões que **mudam a modelagem** (ex.: classes desbalanceadas → métrica; escalas diferentes → padronizar; correlação alta) |
| Organização do código | 1 | Notebook limpo e executável |

**Erros comuns:** gráficos sem título/eixos; “bonitos”, mas sem conclusão; EDA feita depois de olhar o teste; não olhar o desbalanceamento.
**Perguntas orais:** que achado da EDA mudou uma decisão sua?

## Entrega 4 — Pré-processamento e pipeline sem vazamento

| Critério | Pts | Nota 10 (referência) |
|---|:-:|---|
| Faltantes e outliers | 2 | Tratamento justificado (imputar, remover, manter) com número de registros afetados |
| Codificação e escala | 2 | Adequadas ao tipo (one-hot para nominais; escala para modelos sensíveis a ela) |
| Divisão treino/teste | 2 | Estratificada quando classificação, `random_state` fixo |
| Pipeline sem vazamento | 3 | `ColumnTransformer` + `Pipeline`; `fit` **apenas** no treino |
| Diário de transformações | 1 | O quê, por quê, quantos registros |

**Erros comuns:** `fit_transform` na base inteira antes de dividir; imputar com a média global; OrdinalEncoder em categoria sem ordem; remover outliers sem critério; divisão diferente a cada execução.
**Perguntas orais:** em que linha o teste poderia “vazar”? Por que o `Pipeline` resolve?

## Entrega 5 — Baseline e comparação de modelos

| Critério | Pts | Nota 10 (referência) |
|---|:-:|---|
| Baseline implementado e interpretado | 2 | `Dummy` treinado e comparado (ex.: 62,7% sem detectar nenhum maligno) |
| Dois ou mais modelos adequados | 3 | Modelos coerentes com o problema, com hiperparâmetros registrados |
| Tabela de experimentos completa | 3 | Modelo, parâmetros, validação, métrica, média ± desvio, observações, responsável (`docs/04`) |
| Comparação justa | 2 | Mesma divisão, mesma métrica, mesma validação |

**Erros comuns:** comparar modelos em divisões diferentes; tabela com só um número; modelos de regressão num problema de classificação.
**Perguntas orais:** por que escolheu esses modelos? O que o baseline mostra?

## Entrega 6 — Avaliação com validação cruzada e métricas

| Critério | Pts | Nota 10 (referência) |
|---|:-:|---|
| Validação cruzada correta | 3 | k-fold estratificado **no treino**, média e desvio |
| Métricas adequadas | 3 | Ligadas ao critério de sucesso (ex.: recall da classe de interesse, precisão, F1), não só acurácia |
| Matriz de confusão ou resíduos | 2 | Matriz com leitura (classificação) ou gráfico de resíduos (regressão) |
| Escolha fundamentada do modelo final | 2 | Justificada com números e custo do erro; menciona diferenças dentro do desvio |

**Erros comuns:** validação cruzada com o teste incluído; só acurácia em classes desbalanceadas; escolher o modelo pelo teste; ignorar o desvio.
**Perguntas orais:** que erro custa mais no seu problema? Como isso aparece na métrica escolhida?

## Entrega 7 — Overfitting e ajuste de hiperparâmetros

| Critério | Pts | Nota 10 (referência) |
|---|:-:|---|
| Diagnóstico de over/underfitting | 3 | Evidência: treino × validação, curva de complexidade (ex.: árvore de profundidade 10: treino 1,000, validação 0,923) |
| Busca de hiperparâmetros | 3 | `GridSearchCV`/`RandomizedSearchCV` com grade, `cv` e métrica explícitos, só no treino |
| Comparação antes e depois | 2 | Mesma métrica e validação, com a melhoria (ou não) reportada |
| Conclusão e uso do teste | 2 | Teste usado **uma vez**, depois de decidir tudo |

**Erros comuns:** ajustar olhando o teste; grade sem justificativa; não comparar com o modelo anterior; declarar “melhorou” com diferença menor que o desvio.
**Perguntas orais:** como sabe que o modelo não decorou o treino?

## Entrega 8 — Interpretação, análise de erros e limitações

| Critério | Pts | Nota 10 (referência) |
|---|:-:|---|
| Variáveis mais importantes | 3 | Coeficientes ou importâncias, com cautela (**importância não é causa**; correlação divide a importância) |
| Análise de erros | 3 | Inspeção dos exemplos errados e **hipóteses** (ex.: falsos negativos com `worst perimeter` baixo) |
| Viés, limitações e impacto | 3 | Representatividade da base, tamanho do teste, custo do erro, uso indevido |
| Linguagem acessível | 1 | Compreensível por público não técnico |

**Erros comuns:** listar importâncias sem relacionar ao problema; afirmar causalidade; não olhar os erros; limitações genéricas (“poucos dados”) sem número.
**Perguntas orais:** quem é prejudicado quando o modelo erra? Que dado novo ajudaria?

## Entrega 9 — Agrupamento com K-Means e PCA

| Critério | Pts | Nota 10 (referência) |
|---|:-:|---|
| Escolha de k justificada | 3 | Cotovelo e silhueta (ex.: silhueta máxima em k = 2: 0,343), padronização antes |
| PCA e variância explicada | 2 | Gráfico PC1 × PC2 com a % de variância de cada eixo (ex.: 44,3% e 19,0%) |
| Perfis com estatísticas | 3 | Tamanho e médias por cluster, descritos em uma frase |
| Nomes responsáveis e aplicações | 2 | Nomes que descrevem o perfil sem estigmatizar pessoas; ação plausível; limites do agrupamento |

**Erros comuns:** K-Means sem padronizar; usar o alvo para agrupar; escolher k “porque sim”; nomes estereotipados; PCA aplicado sem padronizar; interpretar eixos do t-SNE como distâncias reais.
**Perguntas orais:** o que acontece com os clusters se mudar a semente ou o k?

## Entrega 10 — Reprodutibilidade, relatório e apresentação

| Critério | Pts | Nota 10 (referência) |
|---|:-:|---|
| Repositório, README e commits | 3 | README completo (problema, dados, resultados, como reproduzir), estrutura do modelo, commits pequenos e coerentes, contribuição de todos |
| Reprodutibilidade | 3 | `requirements.txt`, sementes fixas, roda do início ao fim; checklist (`docs/06`) preenchido |
| Relatório | 2 | Estrutura do modelo (`reports/relatorio.md`), resumo para leigos, resultados e limitações honestas |
| Apresentação | 2 | Até 10 minutos, para público não técnico, com demonstração dos resultados e dos limites |

**Erros comuns:** dados pessoais no repositório; caminho absoluto; ambiente que só funciona na máquina de um integrante; um único integrante com todos os *commits*; slides cheios de código.
**Perguntas orais:** como outra pessoa reproduziria seu resultado hoje? Quem fez o quê?

---

## Pontuação final

- **Nota do projeto** = média das 10 entregas (ver [`ficha_de_avaliacao.csv`](ficha_de_avaliacao.csv)).
- **Participação individual** (Aula 20): autoavaliação e avaliação entre pares ([`docs/08`](../../projeto_integrador/docs/08_autoavaliacao_e_avaliacao_entre_pares.md)), histórico de *commits* e respostas orais. Ajuste a nota individual quando houver divergência clara entre a equipe e a contribuição de um integrante.
