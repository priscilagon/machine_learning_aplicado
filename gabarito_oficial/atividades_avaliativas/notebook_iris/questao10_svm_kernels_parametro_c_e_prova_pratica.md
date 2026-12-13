# Gabarito · Questão 10 · Aula 10: SVM, kernels, parâmetro C e prova prática

> Enunciado: [`atividades_avaliativas/notebook_iris/questao10_svm_kernels_parametro_c_e_prova_pratica.md`](../../../atividades_avaliativas/notebook_iris/questao10_svm_kernels_parametro_c_e_prova_pratica.md).
> Aceite redações equivalentes e respostas corretas com raciocínio diferente do indicado. Em questões de cálculo, dê pontuação parcial a desenvolvimento correto com erro de arredondamento.

Em dados artificiais em formato de luas (Célula 10.1), o SVM linear teve acurácia de validação 0,856 e o RBF 0,933. Nas íris, a varredura de kernel e C está resumida abaixo. Na prova prática simulada com a base Wine (178 vinhos), o baseline teve 0,389 e o modelo escolhido, a regressão logística, teve 0,972 no teste.

**Dados do notebook (Tabela 10.2, trechos)**

| Kernel | C | Acurácia treino | Acurácia validação | Vetores de suporte |
|---|---|---|---|---|
| poly | 0,1 | 0,833 | 0,800 | 66 |
| poly | 10 | 0,989 | 0,967 | 20 |
| poly | 100 | 0,989 | 0,967 | 12 |
| linear | 100 | 0,989 | 0,900 | 10 |

## Itens e respostas esperadas

**a)** O que o parâmetro C controla? Use o número de vetores de suporte e as acurácias das linhas `poly` para ilustrar. *(2 pontos)*

> **Resposta esperada**
> 
> - C controla a **penalidade** pelos erros no treino. C pequeno = margem larga e modelo mais simples; C grande = ajuste mais fiel ao treino.
> - Com C = 0,1: 66 vetores de suporte e acurácia 0,800 na validação (modelo simples demais). Com C = 10 e 100: 20 e 12 vetores e 0,967.

**b)** Por que o kernel RBF superou o linear nos dados em formato de lua? Por que esses dados não provam que o RBF é melhor para as íris? *(2 pontos)*

> **Resposta esperada**
> 
> - Luas **não são separáveis por uma reta**; o RBF cria fronteiras curvas.
> - Esses dados são **artificiais**, criados para a demonstração. Nas íris as classes já são quase separáveis por retas, e a diferença entre kernels não é conclusiva.

**c)** Por que o notebook diz que as diferenças entre kernels na validação das íris "não são conclusivas"? O que usar no lugar de uma única validação? *(3 pontos)*

> **Resposta esperada**
> 
> - A validação tem 30 flores: **1 flor** muda a acurácia em 3,3 pontos percentuais; diferenças de 0,967 para 0,933 correspondem a uma flor.
> - Usar **validação cruzada** (Aula 12), que é mais estável.

**d)** Liste, na ordem, os passos do fluxo da prova prática simulada (Wine) e explique por que o resultado 0,972 no teste é confiável. *(3 pontos)*

> **Resposta esperada**
> 
> - 1) separar treino, validação e teste (estratificado); 2) calcular o **baseline** (0,389); 3) montar **pipeline** com escala; 4) comparar modelos **na validação**; 5) escolher o modelo; 6) abrir o **teste uma única vez**.
> - É confiável porque o teste ficou no cofre até o fim e o pré-processamento foi ajustado só no treino.

**Total: 10 pontos.**
