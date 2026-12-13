# Exemplo resolvido do projeto integrador (gabarito oficial)

**Uso exclusivo do professor.** Projeto completo, com a base *Breast Cancer Wisconsin (Diagnostic)* (já vem no scikit-learn), que mostra o que uma equipe nota 10 entrega em cada uma das 10 entregas. Os números são **reais**: saem da execução do `projeto_exemplo.py`.

| Entrega | Onde está neste exemplo |
|---|---|
| 1 · Problema e Canvas | [`docs/01_canvas_projeto_ml.md`](docs/01_canvas_projeto_ml.md) |
| 2 · Dados, licença, dicionário e LGPD | [`docs/02_dicionario_de_dados.md`](docs/02_dicionario_de_dados.md), [`docs/05_lgpd_e_etica.md`](docs/05_lgpd_e_etica.md) |
| 3 · Análise exploratória | `projeto_exemplo.py` (seção 2) e `saida/figuras/01` a `04` |
| 4 · Pré-processamento sem vazamento | [`docs/03_diario_de_transformacoes.md`](docs/03_diario_de_transformacoes.md) e seção 3 do script |
| 5 · Baseline e comparação de modelos | `saida/04_tabela_de_experimentos.csv` e seção 4 do script |
| 6 · Validação cruzada e métricas | seções 4, 6 e 7 do script; `saida/figuras/06_matriz_confusao.png` |
| 7 · Overfitting e hiperparâmetros | seção 5 do script; `saida/figuras/05_curva_profundidade.png` |
| 8 · Interpretação, erros e limitações | seção 8 do script; [`relatorio.md`](relatorio.md) (seção 5) |
| 9 · K-Means e PCA | seção 9 do script; `saida/figuras/08` e `09`; [`relatorio.md`](relatorio.md) (seção 6) |
| 10 · Reprodutibilidade, relatório e apresentação | [`relatorio.md`](relatorio.md), `saida/resultados.json`, o próprio script (semente 42, mesmo código de apoio `projeto_ml`) |

## Como executar

```bash
python gabarito_oficial/projeto_integrador/exemplo_resolvido/projeto_exemplo.py            # grava em ./saida
python gabarito_oficial/projeto_integrador/exemplo_resolvido/projeto_exemplo.py /tmp/saida # outra pasta
```

## Resultado em uma linha

Regressão logística (limiar 0,5): no teste, recall 0,929, precisão 0,975, F1 0,951 (VN 71, FP 1, FN 3, VP 39). **A meta de recall ≥ 95% não foi atingida**, e o relatório diz isso com honestidade: é um ótimo exemplo de critério de sucesso reportado sem “maquiar” o resultado. Cuidados que o exemplo demonstra: limiar escolhido por validação cruzada (não no teste), teste usado uma vez, baseline, variáveis correlacionadas e limitações assumidas.

> Os valores podem variar um pouco com a versão das bibliotecas. As equipes **não** devem copiar este exemplo: o projeto delas deve ser outro problema e outra base.
