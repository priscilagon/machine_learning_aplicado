# Diário de transformações (Aulas 4 e 5 · Questão 4 do projeto final)

Registre **toda** decisão de limpeza e transformação, com o motivo. Isso garante rastreabilidade e evita vazamento de dados.

| Nº | Data | Coluna(s) | O que foi feito | Por quê | Ajustado só no treino? | Quem |
|---|---|---|---|---|---|---|
| 1 | | | *(ex.: imputação pela mediana)* | *(ex.: 8% de ausentes e distribuição assimétrica)* | sim / não se aplica | |

## Perguntas de revisão antes de fechar a etapa

- [ ] A divisão treino/teste foi feita **antes** de qualquer ajuste (`fit`)?
- [ ] Imputador, escalonador e codificador estão dentro de um `Pipeline`?
- [ ] Os *outliers* removidos têm justificativa registrada?
- [ ] A semente (`SEED`) está fixa?
