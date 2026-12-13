# Guia da professora

## Rotina de trabalho

| Quando | O que fazer | Onde |
|---|---|---|
| Antes da aula | Ler a anotação, abrir o deck e o código da aula | [`docs/anotacoes/`](../anotacoes/README.md), [`slides/`](../../slides/README.md), `src/aulas/` |
| Na aula | Conduzir pelo plano de ensino (fases e 3 h detalhadas) | [`plano-de-ensino/`](plano-de-ensino/Procedimentos_Didaticos_Machine_Learning_Aplicado.docx) |
| Depois da aula | Aplicar a atividade avaliativa da aula | [`atividades_avaliativas/`](../../atividades_avaliativas/README.md) |
| Correção | Usar o gabarito do **mesmo caminho** em `gabarito_oficial/` | [`gabarito_oficial/`](../../gabarito_oficial/README.md) |
| Fim de ciclo | Conferir o projeto integrador com guia, ficha e exemplo resolvido | [`gabarito_oficial/projeto_integrador/`](../../gabarito_oficial/projeto_integrador/README.md) |

## Mexer no repositório sem quebrar nada

1. Edite **só o repositório completo** (este).
2. Rode `pytest -q`: ele confere links, notebooks, bases, gabarito, duplicatas e a versão do estudante.
3. Atualize `CHANGELOG.md` com uma linha sobre o que mudou.
4. Gere a versão do estudante: `python scripts/exportar.py aluno ../machine_learning_aplicado-aluno` (veja [como publicar](publicar-no-github.md)).

## Cuidados

- O gabarito, os slides e o plano de ensino **não** vão para o estudante (o script remove).
- Pesos, metas e rubricas são propostas didáticas: ajuste ao plano de ensino.
- Slides das Aulas 1 a 20: o deck da Aula 12 segue PCA e t-SNE; o cronograma da primeira versão previa métricas de regressão e validação cruzada nessa data (veja [`slides/README.md`](../../slides/README.md)).
- Preencha o titular em [`LICENSE`](../../LICENSE) e confirme a licença do texto didático com a coordenação.
