# Aula 1 — Quiz diagnóstico e atividade “Classificando problemas”

**Tipo:** diagnóstica e formativa.

**Formato:** individual (quiz) e em equipes de 4 (cartões).

**Peso:** quiz não vale nota; cartões valem 10 pontos formativos.

## Parte A — Quiz diagnóstico (6 questões, ~15 min, sem consulta)

**1 · Python.** O que será impresso?
```python
for i in range(3):
    print(i)
```
A) 1 2 3  
B) 0 1 2 3  
C) 0 1 2  
D) 0 1

**2 · pandas.** Um DataFrame tem 150 linhas e 5 colunas. O que `df.shape` retorna?

A) (5, 150)  
B) (150, 5)  
C) 150  
D) [150, 5]

**3 · Mediana.** Qual é a mediana dos valores 2, 4, 4 e 10?

A) 4  
B) 5  
C) 6  
D) 10

**4 · Outliers.** Qual medida é mais afetada por um valor extremo?

A) Mediana  
B) Moda  
C) Média  
D) Quartis

**5 · Exemplos.** Qual destes sistemas aprende com exemplos?

A) Calculadora que soma dois números  
B) Filtro de spam treinado com e-mails já marcados  
C) Planilha com fórmula fixa  
D) Relógio digital

**6 · Modelo.** Em Machine Learning, o que é um modelo?

A) Um banco de dados  
B) Uma regra escrita à mão  
C) Um gráfico de resultados  
D) Uma função aprendida dos dados que faz previsões

## Parte B — Classificando problemas (12 cartões)

Para **cada cartão**: 

(1) o problema é supervisionado ou não supervisionado? 

(2) É classificação, regressão ou agrupamento? 

(3) Qual é a variável-alvo?

Depois, a equipe escolhe 
**2 cartões** e os defende em 1 minuto cada, usando a pergunta-chave “o que quero prever?”.

| Nº | Cartão | Descrição |
|:-:|---|---|
| 1 | E-mail | Prever se uma mensagem é spam, usando milhares de e-mails já marcados como spam ou não. |
| 2 | Rio Negro | Estimar a cota diária do Rio Negro em Manaus a partir da chuva e das cotas dos últimos anos. |
| 3 | Supermercado | Separar clientes em grupos de comportamento parecido, sem categorias definidas antes. |
| 4 | Evasão | Prever se um estudante vai evadir do curso, com o histórico de turmas anteriores. |
| 5 | Imóveis | Estimar o preço de venda de um imóvel em Manaus pela área, bairro e número de quartos. |
| 6 | Notícias | Agrupar notícias por assunto parecido, sem uma lista prévia de assuntos. |
| 7 | Flores | Reconhecer a espécie de uma flor a partir das medidas das pétalas e sépalas. |
| 8 | Energia | Prever o consumo de energia (kWh) de um prédio no próximo mês. |
| 9 | Cartão de crédito | Detectar se uma transação é fraude, com transações já rotuladas pelo banco. |
| 10 | Clínica | Identificar grupos de pacientes com perfis de atendimento semelhantes. |
| 11 | Notas | Prever a nota final de um estudante a partir da frequência e das notas parciais. |
| 12 | Imagens de pele | Indicar se uma lesão parece benigna ou maligna, com imagens já avaliadas por médicos. |

Tempo sugerido: 25 min para os 12 cartões e 10 min para as defesas.

## Como será avaliado (Parte B, 10 pontos)

| Critério | Pontos |
|---|:--:|
| Coerência da classificação (supervisionado ou não; tipo) | 4 |
| Variável-alvo correta | 3 |
| Qualidade da justificativa na defesa | 2 |
| Participação da equipe | 1 |
