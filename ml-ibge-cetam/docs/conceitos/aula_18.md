# Aula 18 — Boas práticas e reprodutibilidade: notebooks, seed, rastreio, Git/GitHub e interpretabilidade
**Fase 6 — Documentação e versionamento · Produto: repositório e checklist de reprodutibilidade**

### Reprodutibilidade
Outra pessoa deve conseguir **obter os mesmos resultados**: fixar **sementes**, registrar **versões** das bibliotecas e o **hash dos dados**, **versionar** código (Git/GitHub), guardar o **log de experimentos** (parâmetros + métricas) e **salvar o modelo**. Notebooks devem rodar **do início ao fim, em ordem**.

### Interpretabilidade
Explica **por que** o modelo decide como decide. **Importância por permutação:** embaralha uma variável e mede a queda do desempenho (funciona em qualquer modelo). **Dependência parcial (PDP):** efeito médio de uma variável na previsão.

### Resumo da aula 18
- Reprodutibilidade = **semente + versões + hash dos dados + log + modelo salvo + Git**.
- **Permutação** e **PDP** explicam o modelo; a importância por impureza pode enganar.

**Para pensar:** (1) Por que registrar o hash do CSV? (2) O que a importância por permutação diz que a de impureza não diz?

---
**Onde praticar:** [`Guia_Completo_Machine_Learning_IBGE.ipynb`](../../notebooks/00_guia_completo/Guia_Completo_Machine_Learning_IBGE.ipynb) (seção da Aula 18).

[← Aula 17](aula_17.md) · [Índice](README.md) · [Aula 19 →](aula_19.md)
