# Aula 12 — PCA no projeto: ficha de interpretação e quiz formativo

**Tipo:** formativa · **Formato:** equipe (prática) e individual (quiz) · **Valor:** ficha 10 pontos + quiz de 5 questões

## Parte A — Prática em equipe: PCA no projeto
1. **Padronizar** as colunas numéricas (no treino). Colunas categóricas: codifique antes (*one-hot*) ou deixe fora do PCA e justifique.
2. **Aplicar PCA:** gráfico PC1 × PC2 e variância explicada de cada componente.
3. **Comparar** o modelo com e sem PCA, mesma divisão e semente.
4. **Registrar** na tabela de experimentos (modelo, pré-processamento, componentes, teste, observação) e preencher a ficha:

| Campo | Pergunta-guia |
|---|---|
| Gráfico 2D | PC1 × PC2 colorido pelo alvo: há grupos ou sobreposição? |
| Variância explicada | Quanto guardam 2 componentes? E quantos para 90% a 95%? |
| Cargas | Quais variáveis dominam PC1 e PC2? Faz sentido para o problema? |
| Efeito no modelo | Com PCA o modelo melhorou, piorou ou ficou igual? |
| Cuidados | PCA no treino, padronização e limitações da interpretação |

Use números e aponte ao menos **uma limitação**.

## Parte B — Quiz formativo (individual)

**Q1.** Por que padronizar as colunas antes do PCA? A) O PCA só aceita números inteiros B) Para aumentar o número de colunas C) Colunas de maior escala dominariam a variância e os componentes D) Para remover o alvo

**Q2.** Os componentes principais (PC1, PC2...) são: A) Combinações das colunas originais, ordenadas pela variância explicada B) As colunas originais mais importantes C) Grupos de exemplos parecidos D) Previsões do modelo

**Q3.** No Breast Cancer, 10 componentes explicam 95,2%. Isso significa que: A) Perdemos 95% da informação B) O modelo acerta 95% C) 10 variáveis foram descartadas pelo modelo D) Guardamos cerca de 95% da variância com 10 das 30 dimensões

**Q4.** O t-SNE é mais indicado para: A) Pré-processar dados novos em produção B) Visualizar vizinhanças em 2D, sem interpretar a distância entre grupos C) Medir a importância das variáveis D) Substituir o PCA em pipelines

**Q5.** Ao usar PCA antes de um classificador, onde ajustar o PCA? A) Em todo o conjunto, antes de dividir B) No conjunto de teste C) Só no treino, dentro do `Pipeline` D) Tanto faz
