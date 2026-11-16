# Gabarito — Avaliação prática (Aula 10): cancelamento na academia

**Uso exclusivo do professor.** Solução executável em [`solucao.py`](solucao.py) (células `# %%`; abre no VS Code, Spyder ou Jupyter via jupytext). Os valores abaixo são os mesmos do slide 37 do deck da Aula 10. Enunciado do estudante: [`../../avaliacao_pratica/`](../../avaliacao_pratica/README.md).

## Diagnóstico esperado da base (fictícia)

| Problema | Onde | Tratamento de referência |
|---|---|---|
| 2 linhas duplicadas (602 → 600) | linhas repetidas | `drop_duplicates()` |
| 4 grafias em minúsculas | `plano` (`premium`, `basico`) | `str.capitalize()` |
| Ausentes | `idade` 12 · `visitas_mes` 36 · `distancia_km` 30 | imputação pela **mediana do treino**, no `Pipeline` |
| 3 mensalidades de 899,0 (as demais: 89,9 · 149,9 · 199,9) | `mensalidade` | marcar como ausente e imputar (ou corrigir com justificativa) |
| Alvo | `cancelou` | 187 cancelamentos em 600 (31,2%) → classes **desbalanceadas** |

Depois da limpeza: 600 registros; divisão estratificada 80/20 com `random_state=42` → **480 de treino e 120 de teste (37 cancelamentos no teste)**.

## Valores de referência (120 exemplos de teste)

| Modelo | Treino | Acurácia | Precisão | Recall | F1 | VN / FP / FN / VP |
|---|:--:|:--:|:--:|:--:|:--:|---|
| Dummy (baseline) | 0,688 | 0,692 | 0 | 0 | 0 | 83 / 0 / 37 / 0 |
| Regressão Logística | 0,810 | 0,800 | 0,741 | 0,541 | 0,625 | 76 / 7 / 17 / 20 |
| Random Forest (200) | 1,000 | 0,750 | 0,667 | 0,378 | 0,483 | 76 / 7 / 23 / 14 |
| SVC RBF (C = 1) | 0,821 | 0,792 | 0,833 | 0,405 | 0,545 | 80 / 3 / 22 / 15 |

Leitura esperada: a logística tem o melhor F1; a floresta acerta 100% no treino e só 75% no teste (sobreajuste); o baseline acerta 69,2% e detecta zero cancelamentos (a acurácia engana); o SVC tem a maior precisão, mas perde 22 dos 37 cancelamentos. Variáveis mais importantes na floresta: `distancia_km` (≈ 0,26), `visitas_mes` (≈ 0,26) e `meses_matricula` (≈ 0,19).

Aceite **outros modelos e outros tratamentos** coerentes: os números podem variar um pouco com a versão do scikit-learn. O que se avalia é o procedimento.

## Texto-modelo de interpretação (nota máxima no critério 5)

> Escolho a regressão logística: teve o maior F1 (0,625), com precisão 0,741 e recall 0,541, contra 0,483 da floresta (que acerta 100% no treino e só 75% no teste: sobreajuste) e 0,545 do SVC. O baseline que sempre diz “permanece” acerta 69,2%, mas detecta zero cancelamentos; por isso a acurácia (0,800) sozinha engana. Ainda assim a logística deixa passar 17 dos 37 cancelamentos do teste. Limitação: só 120 exemplos de teste e uma única divisão; diferenças de 2 a 3 exemplos não são conclusivas, e os dados são fictícios.

## Rubrica com níveis de desempenho (10 pontos)

| Critério (pontos) | 100% | 50% | 0–25% |
|---|---|---|---|
| **1. Preparação dos dados (2)** | Quatro problemas tratados (duplicatas, grafia, ausentes, 899) com justificativa | Dois ou três problemas tratados, ou sem justificativa | Nenhum tratamento ou dados descartados sem critério |
| **2. Divisão e escala corretas (2)** | `train_test_split` antes de tudo, `stratify=y`, `random_state=42`; imputação e escala só no treino (`Pipeline`) | Divisão correta, mas imputação/escala fora do `Pipeline` sem vazamento evidente; ou sem estratificar | `fit` do escalador/imputador na base inteira (vazamento) ou sem divisão |
| **3. Dois modelos e baseline (2)** | `Dummy` + dois modelos supervisionados, mesma divisão e semente | Só um modelo, ou sem baseline | Modelos não supervisionados/inadequados ou código que não executa |
| **4. Métricas adequadas (2)** | Precisão, recall e F1 da classe `cancelou` + matriz de confusão | Só acurácia **e** uma métrica extra sem leitura | Apenas acurácia |
| **5. Interpretação (2)** | 5 a 8 linhas com números, comparação com o baseline e uma limitação concreta | Interpretação correta, mas sem números ou sem limitação | Ausente ou contrária aos resultados |

## Erros comuns

1. **Escalar antes de dividir** (`StandardScaler().fit_transform(X)` e depois `train_test_split`). Nesta prova o número final é igual (0,758 nos dois casos), mas o procedimento está errado: não dê nota integral ao critério 2.
2. **Avaliar só pela acurácia**: o baseline já faz 0,692.
3. **Sem semente ou sem divisão fixa**: a acurácia da logística varia de 0,758 a 0,867 só trocando a semente (0 a 4). Compare modelos na mesma divisão.
4. **Imputar com a mediana da base inteira** (mesmo vazamento do item 1).
5. **Deixar o 899 como está** (distorce a média da mensalidade) ou **remover todas as linhas com ausentes** (`dropna` descarta 75 dos 600 registros, 12,5%).
6. **Justificativa sem números** ("a logística é melhor").
7. **Escolher o modelo olhando o teste** e depois "confirmar" no teste.

## Autoavaliação (ficha do slide 39)

Quatro dimensões (autonomia, persistência, foco, próximo passo), nota de 1 a 5 com uma **evidência concreta da prova**. Não vale nota; serve para o retorno individual.

## Segunda chamada

A versão alternativa (base Wine) e seu gabarito estão em [`segunda_chamada/`](segunda_chamada/README.md).
