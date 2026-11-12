# Canvas de proposta de projeto de ML

Preencha antes de modelar. Versão executável no guia (Aula 2, célula 2.2).

| Bloco | Pergunta orientadora | Sua resposta |
|---|---|---|
| 1. Problema | Qual decisão o modelo apoia? | |
| 2. Usuários | Quem usa o resultado? | |
| 3. Alvo (y) | O que será previsto? Como é definido? | |
| 4. Tipo de tarefa | Classificação, regressão ou agrupamento? | |
| 5. Dados | Fonte, tamanho, período, limitações | |
| 6. Variáveis (X) | Quais entram? Alguma vaza o alvo? | |
| 7. Baseline | Qual o desempenho "ingênuo"? | |
| 8. Métrica | Qual métrica e por quê (custo do erro)? | |
| 9. Validação | Divisão e validação cruzada | |
| 10. Critério de sucesso | Meta numérica mínima | |
| 11. Riscos e vieses | O que pode dar errado? | |
| 12. Entrega | Relatório, apresentação, repositório | |

**Exemplo (IBGE):** alvo = `downloads > mediana`; baseline = classe majoritária (≈ 50%); métrica = F1 (classes equilibradas, FN e FP com custo semelhante); meta = acurácia ≥ 70% **e** superior ao baseline em validação cruzada.
