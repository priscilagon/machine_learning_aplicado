# Gabarito · Questão 12 · Aula 12: Métricas de regressão e validação cruzada

> Enunciado: [`atividades_avaliativas/notebook_iris/questao12_metricas_de_regressao_e_validacao_cruzada.md`](../../../atividades_avaliativas/notebook_iris/questao12_metricas_de_regressao_e_validacao_cruzada.md).
> Aceite redações equivalentes e respostas corretas com raciocínio diferente do indicado. Em questões de cálculo, dê pontuação parcial a desenvolvimento correto com erro de arredondamento.

O notebook calculou MAE = 0,1739, RMSE = 0,2331 e R² = 0,9824 para a regressão da validação, e mostrou cinco linhas do cálculo (erro = real − previsto: −0,161; 0,001; 0,028; −0,274; 0,012). Também repetiu 100 divisões treino/validação do k-NN.

**Dados do notebook (Tabela 12.3: acurácia do k-NN em 100 divisões)**

| Estatística | Valor |
|---|---|
| Média | 0,945 |
| Desvio-padrão | 0,038 |
| Mínimo | 0,833 |
| Máximo | 1,000 |
| Amplitude (máx − mín) | 0,167 |

## Itens e respostas esperadas

**a)** Com os cinco erros mostrados, calcule o MAE e o RMSE dessas cinco flores. Por que o RMSE é maior que o MAE? *(3 pontos)*

> **Resposta esperada**
> 
> - |erros|: 0,161; 0,001; 0,028; 0,274; 0,012 → soma 0,476 → MAE = 0,476/5 ≈ **0,095**.
> - Quadrados: 0,0259; 0,0000; 0,0008; 0,0751; 0,0001 → soma ≈ 0,1019 → média 0,0204 → RMSE ≈ **0,143**.
> - RMSE >= MAE sempre: elevar ao quadrado faz os **erros grandes pesarem mais** (aqui, o erro de 0,274).

**b)** Interprete R² = 0,982 e explique como ele é calculado a partir das somas de quadrados. *(2 pontos)*

> **Resposta esperada**
> 
> - R² = 1 − (soma dos quadrados dos resíduos) / (soma dos quadrados totais em torno da média): é a fração da variação do comprimento da pétala **explicada** pelo modelo (98,2%).
> - O baseline (prever a média) tem R² ≈ 0.

**c)** Na tabela, a acurácia do k-NN variou de 0,833 a 1,000. Quantas flores a mais ou a menos isso representa em 30? Que lição o notebook tira? *(2 pontos)*

> **Resposta esperada**
> 
> - 0,167 × 30 = **5 flores** de diferença entre a pior e a melhor divisão.
> - Lição: com bases pequenas **não se deve confiar em uma única divisão**; usar validação cruzada.

**d)** Na validação cruzada de 5 dobras (120 flores), a logística teve acurácia média 0,958 (desvio 0,029) e o k-NN 0,925 (desvio 0,019); na validação única, o k-NN tinha 0,967. O que isso mostra? Quantas flores há em cada dobra? *(3 pontos)*

> **Resposta esperada**
> 
> - Cada dobra tem 120 / 5 = **24 flores**.
> - O k-NN caiu de 0,967 (uma validação de 30 flores, otimista) para 0,925 (média de 5 dobras): a validação cruzada é **mais estável e honesta**.
> - O desvio entre dobras mostra o quanto confiar na média.

**Total: 10 pontos.**
