# Gabarito · Questão 01 · Aula 1: Programação tradicional × aprendizado de máquina

> Enunciado: [`atividades_avaliativas/notebook_iris/questao01_programacao_tradicional_aprendizado_de_maquina.md`](../../../atividades_avaliativas/notebook_iris/questao01_programacao_tradicional_aprendizado_de_maquina.md).
> Aceite redações equivalentes e respostas corretas com raciocínio diferente do indicado. Em questões de cálculo, dê pontuação parcial a desenvolvimento correto com erro de arredondamento.

No notebook, a regra escrita à mão (olhando os gráficos) e uma árvore de profundidade 2 aprendida com a metade A da base foram comparadas na metade B. A regra da árvore foi: `comp_petala <= 2,70` → setosa; `2,70 < comp_petala <= 4,95` → versicolor; `comp_petala > 4,95` → virginica.

**Dados do notebook (Tabela 1.5)**

| Abordagem | Quem define os limites? | Acurácia na metade B |
|---|---|---|
| Regra escrita à mão | A pessoa, olhando os gráficos | 0,960 |
| Regra aprendida (árvore, profundidade 2) | O algoritmo, com a metade A | 0,907 |

## Itens e respostas esperadas

**a)** Classifique cada pergunta do projeto como classificação, regressão, agrupamento ou redução de dimensionalidade: (i) qual é a espécie desta flor? (ii) qual é o comprimento da pétala? (iii) existem grupos naturais de flores? (iv) como resumir 4 medidas em 2 para desenhar um gráfico? *(3 pontos)*

> **Resposta esperada**
> 
> - (i) **classificação** (supervisionado): a resposta é uma categoria.
> - (ii) **regressão** (supervisionado): a resposta é um número em cm.
> - (iii) **agrupamento** (não supervisionado): não há resposta conhecida.
> - (iv) **redução de dimensionalidade** (não supervisionado).
> Critério: 0,75 por classificação correta; a justificativa pelo tipo da resposta (categoria, número, sem rótulo) deve aparecer.

**b)** A regra manual obteve 0,960 e a árvore 0,907. Por que não se pode concluir que a regra manual é melhor? *(3 pontos)*

> **Resposta esperada**
> 
> - A regra manual foi escrita olhando os gráficos da base **inteira**, inclusive da metade B. Ela já "viu" os dados de conferência: sua nota é **otimista** (um tipo sutil de vazamento).
> - A árvore só viu a metade A: sua nota é **honesta**.
> - A comparação justa exige que ambas as regras sejam criadas sem olhar a metade de conferência.

**c)** Aplique as regras da árvore às flores com `comp_petala` igual a 1,8, 4,6 e 5,3 cm. Qual espécie a árvore prevê para cada uma? *(2 pontos)*

> **Resposta esperada**
> 
> - 1,8 ≤ 2,70 → **setosa**.
> - 4,6: maior que 2,70 e menor ou igual a 4,95 → **versicolor**.
> - 5,3 > 4,95 → **virginica**.

**d)** O notebook afirma que, em ambos os casos, é preciso medir o desempenho em dados que não foram usados para criar a regra. Explique em uma frase por quê. *(2 pontos)*

> **Resposta esperada**
> 
> - Porque o desempenho nos dados usados para criar a regra é otimista: a regra pode ter "decorado" esses casos. Só dados novos mostram se ela **generaliza**.

**Total: 10 pontos.**
