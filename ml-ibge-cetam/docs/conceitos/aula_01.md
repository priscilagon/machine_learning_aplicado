# Aula 1 — Fundamentos de Machine Learning
**Fase do projeto:** Abertura — ciclo de ML

### Objetivos
Entender o que é Machine Learning, como ele se relaciona com a Inteligência Artificial, quais **tipos de problema** ele resolve e qual é o **ciclo de vida** de um projeto.

### 1. IA, Machine Learning e Deep Learning
- **Inteligência Artificial (IA):** campo amplo que busca criar sistemas capazes de realizar tarefas que associamos à inteligência (raciocinar, perceber, decidir). Inclui sistemas baseados em regras.
- **Machine Learning (ML):** subcampo da IA em que o sistema **aprende padrões a partir de exemplos (dados)** em vez de receber regras escritas à mão.
- **Deep Learning (DL):** subcampo do ML que usa redes neurais com muitas camadas; costuma exigir muitos dados.

A relação é de inclusão: **DL ⊂ ML ⊂ IA**.

### 2. Programação tradicional x Machine Learning
| | Programação tradicional | Machine Learning |
|---|---|---|
| Entrada | dados + **regras** | dados + **respostas conhecidas** |
| Saída | respostas | **regras** (o modelo) |
| Quem escreve a regra? | o programador | o algoritmo, a partir dos dados |

### 3. Tipos de aprendizado
- **Supervisionado:** os dados têm uma resposta conhecida (o **alvo** ou *target*). Duas tarefas: **classificação** (prever uma categoria) e **regressão** (prever um número).
- **Não supervisionado:** não há alvo; o algoritmo procura **estrutura** nos dados (agrupamento/clustering, redução de dimensionalidade).
- **Por reforço:** um agente aprende por tentativa e erro, recebendo recompensas (jogos, robótica). *Não é tratado neste guia.*

### 4. Ciclo de vida de um projeto de ML
1. **Definir o problema** (Canvas — Aula 2) → 2. **Coletar e explorar dados** (Aula 3) → 3. **Preparar os dados** (Aulas 4 e 5) → 4. **Modelar** (Aulas 6 a 10) → 5. **Avaliar e escolher** (Aulas 11 a 13) → 6. **Documentar, comunicar e implantar** (Aulas 18 a 20).
O ciclo é **iterativo**: os resultados da avaliação frequentemente obrigam a voltar à preparação dos dados.

### Resumo da aula 1
- ML aprende regras a partir de **exemplos**; faz parte da IA.
- **Supervisionado** = há alvo (classificação ou regressão); **não supervisionado** = sem alvo (agrupar, reduzir dimensões).
- Um projeto segue um **ciclo iterativo**: problema → dados → preparação → modelo → avaliação → comunicação.

**Para pensar:** (1) Prever o valor de um imóvel é classificação ou regressão? (2) Agrupar clientes por comportamento é supervisionado? (3) Por que a regra humana da célula 1.2 pode ser melhorada pelos dados?

---
**Onde praticar:** [`Guia_Completo_Machine_Learning_IBGE.ipynb`](../../notebooks/00_guia_completo/Guia_Completo_Machine_Learning_IBGE.ipynb) (seção da Aula 1).

 · [Índice](README.md) · [Aula 02 →](aula_02.md)
