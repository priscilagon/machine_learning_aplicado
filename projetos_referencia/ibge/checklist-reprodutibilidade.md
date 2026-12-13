# Checklist de reprodutibilidade

- [ ] Semente (42) fixada em todas as etapas aleatórias
- [ ] Versões das bibliotecas registradas (`requirements.txt`)
- [ ] Hash (md5) do arquivo de dados registrado
- [ ] Divisão treino/validação/teste feita antes de qualquer ajuste
- [ ] Scaler ajustado somente no treino
- [ ] Log de experimentos salvo (`experimentos_log.csv`)
- [ ] Modelo salvo e recarregado com as mesmas previsões
- [ ] Notebook executa do início ao fim, em ordem
- [ ] README explica como reproduzir
- [ ] Teste usado uma única vez
