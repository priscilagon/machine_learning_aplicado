# Resumo para o público não técnico

1. Criamos um modelo que indica quais clientes têm maior chance de cancelar o serviço (dados fictícios).
2. Ele ajuda a decidir para quem a equipe de retenção deve ligar primeiro; não decide sozinho.
3. No teste, o modelo encontrou 36 dos 48 cancelamentos (12 passaram) e fez 11 alarmes falsos.
4. Atingimos a meta definida (achar pelo menos 70% dos cancelamentos, com precisão mínima de 50%).
5. Recomendamos usar só como apoio e testar com dados reais mais recentes antes de qualquer uso; o teste tem apenas 48 cancelamentos, então os números podem variar.

## Limitações e riscos

- Dados fictícios: o desempenho real pode ser bem diferente.
- Teste pequeno: um cancelamento a mais ou a menos muda o recall em 2,1 pontos.
- Importância das variáveis não é causa: não use para afirmar 'por que' alguém cancela.
- Risco de uso indevido: não negar atendimento, crédito ou benefícios com base na pontuação de risco.
- Os dados envelhecem: monitorar o desempenho e retreinar periodicamente.

## Números da execução (para a equipe técnica)

- Modelo: Regressão Logística · limiar 0,35 · semente 42
- Validação cruzada (treino): F1 0,690 ± 0,070
- Teste: recall 0,750 · precisão 0,766 · F1 0,758 · AUC 0,919
- Matriz no teste: VP 36 · FN 12 · FP 11 · VN 141
- Bibliotecas: scikit-learn 1.9.1 · pandas 3.0.5 · numpy 2.5.3