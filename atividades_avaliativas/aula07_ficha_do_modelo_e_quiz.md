# Aula 7 — Ficha do modelo (primeiro modelo do projeto) e quiz formativo

**Tipo:** formativa · **Formato:** ficha por equipe (1 página) e quiz individual · **Valor:** 10 pontos (ficha) + quiz de 5 questões

## Parte A — Ficha de uma página do primeiro modelo
Preencha **com números**, em linguagem clara:

| Campo | Pergunta-guia |
|---|---|
| Objetivo do modelo | O que ele prevê e para quem? |
| Dados usados | Fonte, tamanho, divisão treino e teste |
| Pré-processamento | Quais transformações, aplicadas só no treino? |
| Parâmetros | Modelo, hiperparâmetros, limiar e semente |
| Métrica obtida | Valor no teste e comparação com o baseline |
| Limitações percebidas | Onde o modelo erra? O que pode dar errado? |

Pontuação formativa sugerida: 6 campos (6) · baseline (2) · limitações honestas (2).

## Parte B — Quiz formativo (individual)

**Q1.** Por que a regressão linear não é adequada para prever sim ou não? A) Só funciona com dados de texto B) Pode devolver valores abaixo de 0 e acima de 1 C) Não aceita variáveis numéricas D) É lenta demais

**Q2.** A função sigmoide transforma qualquer número em um valor: A) Entre −1 e 1 B) Maior que 1 C) Sempre inteiro D) Entre 0 e 1

**Q3.** Se `predict_proba` dá 0,43 para a classe 1 e o limiar é 0,5, a previsão é: A) Classe 1 B) Indefinida C) Classe 0 D) 0,43

**Q4.** Com razão de chances 3,67 para as horas de estudo, cada hora a mais: A) Soma 3,67 pontos à nota B) Reduz as chances C) Multiplica as chances por 3,67 D) Multiplica a probabilidade por 3,67

**Q5.** Em dados 95/5, o baseline que sempre diz “não” tem 95% de acurácia. Isso mostra que: A) A acurácia pode enganar com classes desbalanceadas B) O modelo é excelente C) Não há desbalanceamento D) O limiar deve ser 0,95
