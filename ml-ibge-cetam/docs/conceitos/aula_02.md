# Aula 2 — Etapas de um projeto de ML: problema, variáveis e critérios de sucesso
**Fase 1 do projeto — Definição do problema · Produto: Canvas do Projeto de ML**

### Objetivos
Transformar uma necessidade de negócio em um **problema de ML bem definido**: qual decisão será apoiada, qual é o **alvo**, quais **variáveis de entrada (features)** podem ser usadas e como o **sucesso** será medido.

### O Canvas de Proposta de Projeto de ML
O Canvas é um quadro de uma página com 12 blocos que força a equipe a responder, **antes de programar**, às perguntas essenciais. Ele serve como contrato entre quem pede o projeto e quem o executa.

### Conceitos-chave
- **Variável-alvo (target):** o que queremos prever. Deve ser definida de forma **mensurável**.
- **Features:** variáveis de entrada. Só podem ser usadas se estiverem **disponíveis no momento em que a previsão será feita**.
- **Vazamento de dados (data leakage):** usar, como entrada, informação que não existiria na hora da previsão (ou que é o próprio alvo disfarçado). Gera modelos que parecem perfeitos na base e **falham em produção**.
- **Baseline:** o modelo mais simples possível (média, classe mais frequente). Todo modelo precisa **superá-lo** para ter valor.
- **Critério de sucesso:** meta numérica definida antes de modelar (ex.: F1 ≥ 0,75), para evitar escolher a métrica depois de ver o resultado.

### Resumo da aula 2
- Antes de programar, preencha o **Canvas**: problema, decisão, alvo, features, métricas e riscos.
- Defina o **critério de sucesso** e o **baseline** antes de ver resultados.
- **Vazamento de dados** é o erro mais perigoso: modelos "perfeitos" costumam esconder vazamento.

**Para pensar:** (1) Por que `reusos` pode ser uma feature arriscada? (2) O que aconteceria se `downloads` fosse usada como feature? (3) Por que escolher a meta de F1 *antes* de modelar?

---
**Onde praticar:** [`Guia_Completo_Machine_Learning_IBGE.ipynb`](../../notebooks/00_guia_completo/Guia_Completo_Machine_Learning_IBGE.ipynb) (seção da Aula 2).

[← Aula 01](aula_01.md) · [Índice](README.md) · [Aula 03 →](aula_03.md)
