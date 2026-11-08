# Aula 3 — Classifique as variáveis e faça a exploração inicial (Checkpoint 2)

**Tipo:** formativa — Checkpoint 2 · **Formato:** individual (parte A) e em equipe (parte B) · **Valor:** 10 pontos

## Parte A — Classifique as variáveis
Para cada item, diga o **tipo** (numérica contínua/discreta, categórica nominal/ordinal, data, texto) e se **faz sentido calcular a média**.

| # | Variável | Tipo | Média faz sentido? |
|:-:|---|---|---|
| 1 | Idade em anos completos | | |
| 2 | CEP do estudante | | |
| 3 | Nota de 0 a 10 com uma casa decimal | | |
| 4 | Escolaridade da mãe: fundamental, médio ou superior | | |
| 5 | Turno: matutino ou noturno | | |
| 6 | Data de matrícula | | |
| 7 | Comentário livre sobre o curso | | |
| 8 | Número de irmãos | | |

## Parte B — Exploração inicial da base da equipe
Cada equipe fixa o conjunto de dados definitivo do projeto, carrega-o no notebook e entrega:

1. **Dimensões:** número de linhas e colunas (`shape`).
2. **Tipos:** `dtype` de cada coluna **e** tipo estatístico.
3. **Distribuição da variável-alvo** (`value_counts` ou histograma).
4. **Primeiras observações:** ausentes, valores estranhos, categorias repetidas. Escreva em células markdown, com suas palavras; cite o que chamou atenção, mesmo sem saber resolver ainda.
5. **Dicionário de dados** ([`02_dicionario_de_dados.md`](../projeto_integrador/docs/02_dicionario_de_dados.md)) e **ficha da fonte** preenchidos: nome, tipo, descrição e papel de cada coluna; fonte, licença e data.
6. `describe()` e **dois gráficos**.

Os problemas encontrados hoje viram o ponto de partida da Aula 4.

## Rubrica formativa (10 pontos)
Dicionário de dados 4 · ficha da fonte 3 · exploração inicial 2 · comentários 1.

## Exercício de aquecimento com a base Wine (opcional)
`from sklearn.datasets import load_wine` e responda: quantas amostras e variáveis? qual é o alvo e de que tipo? qual a classe majoritária e sua proporção? o que sugere *proline* ter média 746,9 e mediana 673,5? há ausentes? que gráfico compara o álcool entre as classes?
