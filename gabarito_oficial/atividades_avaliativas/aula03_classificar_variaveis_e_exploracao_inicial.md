# Gabarito — Aula 3

## Parte A — Classificação das variáveis

| # | Variável | Tipo | Média faz sentido? |
|:-:|---|---|---|
| 1 | Idade em anos completos | Numérica discreta (ou contínua, se em anos e meses) | Sim |
| 2 | CEP do estudante | Categórica nominal (é um código) | Não |
| 3 | Nota de 0 a 10, uma casa decimal | Numérica contínua | Sim |
| 4 | Escolaridade da mãe | Categórica ordinal | Não (use a moda ou a mediana da ordem) |
| 5 | Turno | Categórica nominal | Não |
| 6 | Data de matrícula | Data e hora | Não (extrair ano ou mês) |
| 7 | Comentário livre | Texto | Não |
| 8 | Número de irmãos | Numérica discreta | Sim |

## Parte B — Rubrica formativa (10 pontos)
Dicionário **4** · ficha da fonte **3** · exploração inicial **2** · comentários **1**.

Sinais de acerto: dicionário com nome, tipo, descrição, unidade e papel (feature, alvo, identificador) de **todas** as colunas; ficha com fonte, licença, data e como obter; `shape`, `dtypes`/`info()` e distribuição do alvo; observações em markdown (ausentes, assimetria, categorias repetidas). Sinais de problema: tipo estatístico confundido com tipo de dado (CEP como número, alvo 0/1 tratado como contínuo).

## Exercício Wine (referência)

| Pergunta | Resposta esperada |
|---|---|
| Quantas amostras e variáveis tem o Wine? | 178 amostras; 14 colunas (13 features e 1 target) |
| Qual é a variável-alvo e de que tipo é? | `target`; categórica nominal (classes 0, 1 e 2), mesmo sendo inteira |
| Qual a classe majoritária e sua proporção? | Classe 1, com 71 de 178 (39,9%) |
| *Proline*: média 746,9 e mediana 673,5. O que sugere? | Assimetria à direita: valores altos puxam a média |
| Há valores ausentes? | Não: `info()` mostra 178 não nulos em todas as colunas |
| Que gráfico compara o álcool entre as classes? | Boxplot (numérica por categoria) |
