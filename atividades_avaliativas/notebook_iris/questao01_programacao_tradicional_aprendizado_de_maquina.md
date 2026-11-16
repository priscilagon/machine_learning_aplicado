# Questão 01 · Aula 1: Programação tradicional × aprendizado de máquina

> **Notebook:** [`ML_Aplicado_Iris_Completo_Aulas_1_a_20.ipynb`](../../notebooks/iris/ML_Aplicado_Iris_Completo_Aulas_1_a_20.ipynb) · **Consulte:** Células 1.2 e 1.3; Tabelas 1.4 e 1.5.
> Cada questão vale **10 pontos**.

No notebook, a regra escrita à mão (olhando os gráficos) e uma árvore de profundidade 2 aprendida com a metade A da base foram comparadas na metade B. A regra da árvore foi: `comp_petala <= 2,70` → setosa; `2,70 < comp_petala <= 4,95` → versicolor; `comp_petala > 4,95` → virginica.

**Dados do notebook (Tabela 1.5)**

| Abordagem | Quem define os limites? | Acurácia na metade B |
|---|---|---|
| Regra escrita à mão | A pessoa, olhando os gráficos | 0,960 |
| Regra aprendida (árvore, profundidade 2) | O algoritmo, com a metade A | 0,907 |

## Itens

**a)** Classifique cada pergunta do projeto como classificação, regressão, agrupamento ou redução de dimensionalidade: (i) qual é a espécie desta flor? (ii) qual é o comprimento da pétala? (iii) existem grupos naturais de flores? (iv) como resumir 4 medidas em 2 para desenhar um gráfico? *(3 pontos)*

**b)** A regra manual obteve 0,960 e a árvore 0,907. Por que não se pode concluir que a regra manual é melhor? *(3 pontos)*

**c)** Aplique as regras da árvore às flores com `comp_petala` igual a 1,8, 4,6 e 5,3 cm. Qual espécie a árvore prevê para cada uma? *(2 pontos)*

**d)** O notebook afirma que, em ambos os casos, é preciso medir o desempenho em dados que não foram usados para criar a regra. Explique em uma frase por quê. *(2 pontos)*

