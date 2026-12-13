# Gabarito · Questão 20 · Aula 20: Apresentação final e Canvas previsto × realizado

> Enunciado: [`atividades_avaliativas/notebook_iris/questao20_apresentacao_final_e_canvas_previsto_realizado.md`](../../../atividades_avaliativas/notebook_iris/questao20_apresentacao_final_e_canvas_previsto_realizado.md).
> Aceite redações equivalentes e respostas corretas com raciocínio diferente do indicado. Em questões de cálculo, dê pontuação parcial a desenvolvimento correto com erro de arredondamento.

A apresentação tem 10 minutos mais 5 de perguntas. Os pesos da rubrica (proposta didática) são: domínio técnico 2,5; clareza e linguagem 2,0; uso do tempo 1,5; visuais 1,5; respostas às perguntas 1,5; trabalho em equipe 1,0 (total 10). Cada critério recebe de 0 a 4 e a nota é a soma de (nota/4) × peso.

**Dados do notebook (Tabela 20.6: Canvas, previsto × realizado)**

| Critério definido na Aula 2 | Meta | Resultado no teste |
|---|---|---|
| Acurácia >= 0,93 | 0,930 | 0,933 |
| Menor recall por espécie >= 0,90 | 0,900 | 0,900 |
| R² >= 0,90 (comp_petala) | 0,900 | 0,970 |

## Itens e respostas esperadas

**a)** Calcule a nota de uma equipe com notas 3, 4, 4, 3, 2 e 4 (na ordem dos critérios acima). *(2 pontos)*

> **Resposta esperada**
> 
> - 3/4 × 2,5 = 1,875; 4/4 × 2,0 = 2,0; 4/4 × 1,5 = 1,5; 3/4 × 1,5 = 1,125; 2/4 × 1,5 = 0,75; 4/4 × 1,0 = 1,0.
> - Soma = **8,25** em 10.

**b)** Verifique se o roteiro de 10 minutos (1,0; 1,5; 2,0; 2,0; 1,5; 1,5; 0,5 min) soma o tempo. Se a equipe estourar 1 minuto, qual bloco você encurtaria e por quê? *(2 pontos)*

> **Resposta esperada**
> 
> - 1,0 + 1,5 + 2,0 + 2,0 + 1,5 + 1,5 + 0,5 = **10,0 min**.
> - Resposta livre e justificada. Sugestão: encurtar "Dados e preparação" ou "Grupos naturais", mantendo os resultados no teste e as limitações.

**c)** No Canvas previsto × realizado, todas as metas foram atingidas? Aponte a mais frágil e diga o que a equipe deve declarar à plateia. *(3 pontos)*

> **Resposta esperada**
> 
> - Sim, todas: 0,933 >= 0,93; recall mínimo 0,900 >= 0,90; R² 0,970 >= 0,90.
> - A mais frágil são a **acurácia** e o **recall mínimo**: com 1 acerto a menos a acurácia cairia para 0,900 e o recall de uma espécie para 0,80. O IC de 95% da acurácia (0,83 a 1,00) é largo, porque o teste tem só 30 flores.
> - Declarar a limitação e relatar o **intervalo**, não só o ponto.

**d)** Responda, como equipe, à pergunta da plateia: "Por que escolheram o modelo mais simples?" Use os números da comparação de modelos (Tabela 13.7). *(3 pontos)*

> **Resposta esperada**
> 
> - O SVM (busca em grade) teve a maior média (0,972 ± 0,026), mas a regressão logística (0,958 ± 0,031) está **dentro de 1 desvio** do melhor (0,972 − 0,026 = 0,946). Na prática, são equivalentes.
> - Entre equivalentes, escolhemos o **mais simples e explicável** (complexidade 1), com menor risco de overfitting e mais fácil de manter e justificar a quem usa.

**Total: 10 pontos.**
