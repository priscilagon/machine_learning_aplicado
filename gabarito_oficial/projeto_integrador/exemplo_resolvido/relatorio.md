# Relatório do projeto — Triagem de exames de mama com Machine Learning (exemplo resolvido)

**Equipe:** gabarito do professor · **Data:** 06/11/2026 · **Componente:** Machine Learning Aplicado (Técnico em IA)

## Resumo

Construímos um modelo que indica quais exames têm maior chance de ser malignos, para ajudar a priorizar a revisão do especialista. Com 569 exames públicos, a regressão logística identificou 39 dos 42 casos malignos do teste (recall 92,9%) com 1 alarme falso (precisão 97,5%). **Não atingimos a meta de 95% de recall**: ficamos 2 pontos percentuais abaixo (equivale a 1 caso). O modelo é didático e não deve ser usado para diagnosticar.

## 1. Problema e critério de sucesso

Classificar cada exame como maligno (1) ou benigno (0). **Critério:** recall ≥ 95% para maligno no teste, com precisão ≥ 90%. **Baseline:** prever sempre “benigno” acerta 62,7% e detecta zero malignos.

## 2. Dados

Breast Cancer Wisconsin (Diagnostic), UCI, CC BY 4.0: 569 exames, 30 medidas numéricas, sem ausentes nem duplicatas; 357 benignos e 212 malignos (37,3%). 21 pares de medidas têm correlação acima de 0,9. Dados anonimizados, mas de **saúde** (LGPD, art. 11). Detalhes em `docs/02_dicionario_de_dados.md` e `docs/05_lgpd_e_etica.md`.

## 3. Método

Divisão estratificada 80/20 (455 treino, 114 teste, `random_state=42`). Imputação (mediana) e padronização dentro de `Pipeline`, ajustadas só no treino. Comparação de baseline, regressão logística, Random Forest e SVC por validação cruzada estratificada de 5 folds **no treino**, com F1 da classe maligno. Ajuste da Random Forest por `GridSearchCV` (12 combinações). O limiar de decisão foi escolhido **por validação cruzada no treino** (maior limiar com recall ≥ 95%): ficou em 0,5. O teste foi usado **uma única vez**.

## 4. Resultados

| Modelo | F1 na validação cruzada (média ± desvio) | Teste |
|---|---|---|
| Baseline (sempre benigno) | 0,000 ± 0,000 | acurácia 0,632 |
| Regressão Logística | 0,964 ± 0,021 | recall 0,929 · precisão 0,975 · F1 0,951 |
| Random Forest (200) | 0,949 ± 0,021 | não avaliado no teste |
| Random Forest ajustada (prof. 5) | 0,955 ± 0,028 | não avaliado no teste |
| SVC RBF | 0,961 ± 0,008 | não avaliado no teste |

**Escolha do modelo:** a regressão logística teve a melhor média de F1 (0,964), é simples e interpretável; as diferenças para o SVC e a floresta (≤ 1,5 ponto) são menores que o desvio da validação cruzada. Matriz de confusão no teste: VN 71, FP 1, FN 3, VP 39.

**Overfitting:** uma árvore de profundidade 10 acerta 100% no treino e 92,3% na validação cruzada; o ajuste da floresta (profundidade 5) subiu o F1 de 0,949 para 0,955, ainda abaixo da logística. O teste confirmou 0,965 de acurácia contra 0,632 do baseline (`reports/figures`: curva de profundidade, matriz de confusão).

## 5. Interpretação e análise de erros

Variáveis de maior peso na logística (padronizadas): `worst texture`, `radius error`, `worst symmetry`, `mean concave points` e `worst concavity`. **Peso alto não é causa**, e como há 21 pares muito correlacionados, o peso se divide entre variáveis parecidas.

**Erros:** 3 falsos negativos e 1 falso positivo. Os malignos não detectados têm `worst perimeter` médio de 111,5, bem abaixo da média dos malignos (141,4) e mais perto da dos benignos (87,0): são tumores “discretos” em tamanho. *Hipótese:* medidas de tamanho sozinhas não os distinguem; vale investigar textura e concavidade e a revisão desses casos pelo especialista.

## 6. Agrupamento (K-Means + PCA)

Sem usar o alvo, com variáveis padronizadas. **Escolha de k:** a silhueta é máxima em k = 2 (0,343, contra 0,314 em k = 3) e o cotovelo não é nítido (a inércia cai de forma gradual); adotamos k = 2. O plano das duas primeiras componentes guarda 63,2% da variância (PC1 44,3% e PC2 19,0%).

| Cluster | Tamanho | Perfil (em uma frase) | Nome | Ação sugerida |
|---|--:|---|---|---|
| 0 | 375 | Núcleos menores (raio médio 12,4; pior perímetro 89,4) e contorno regular (pontos côncavos 0,03); 90% benignos | “Perfil de baixa atenção” | Revisão de rotina |
| 1 | 194 | Núcleos maiores (raio 17,4; pior perímetro 141,8) e contorno irregular (pontos côncavos 0,09); 91% malignos | “Perfil de alta atenção” | Prioridade na fila de revisão |

Os grupos **não substituem** o diagnóstico: 36 malignos caem no cluster 0 e 18 benignos no cluster 1. Os nomes descrevem o perfil das medidas, sem rotular pessoas.

## 7. Limitações, riscos e próximos passos

- Só 42 malignos no teste: um caso muda o recall em 2,4 pontos; o resultado de 92,9% é compatível com a meta de 95%, mas não a comprova. *Próximo passo:* validação cruzada repetida e intervalo de confiança.
- Base de uma única origem; sem validação externa.
- Falsos negativos têm custo clínico alto: em uso real, reduzir o limiar e aceitar mais alarmes falsos, decidido com especialistas.
- Uso didático; dados de saúde exigem governança (LGPD).
