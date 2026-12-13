# Gabarito · Questão 18 · Aula 18: Reprodutibilidade, interpretabilidade e análise de erros

> Enunciado: [`atividades_avaliativas/notebook_iris/questao18_reprodutibilidade_interpretabilidade_e_analise_d.md`](../../../atividades_avaliativas/notebook_iris/questao18_reprodutibilidade_interpretabilidade_e_analise_d.md).
> Aceite redações equivalentes e respostas corretas com raciocínio diferente do indicado. Em questões de cálculo, dê pontuação parcial a desenvolvimento correto com erro de arredondamento.

Cinco execuções da mesma floresta pequena deram, sem semente, 0,933; 0,933; 0,933; 0,900; 0,900 e, com semente 42, 0,933 em todas. Pela validação cruzada nas 120 flores de desenvolvimento, os acertos foram 40 de 40 (setosa), 38 de 40 (versicolor) e 37 de 40 (virginica). A pasta de entrega tem seis arquivos.

**Dados do notebook (Tabela 18.4: importância das medidas)**

| Medida | Logística: \|coef.\| médio | Floresta: impureza | Permutação: queda da acurácia |
|---|---|---|---|
| larg_petala | 1,622 | 0,440 | 0,202 |
| comp_petala | 1,081 | 0,419 | 0,186 |
| larg_sepala | 0,529 | 0,006 | 0,071 |
| comp_sepala | 0,661 | 0,136 | 0,061 |

## Itens e respostas esperadas

**a)** Quantos valores distintos de acurácia aparecem sem semente e com semente? Por que fixar a semente é indispensável para reproduzir um resultado? *(2 pontos)*

> **Resposta esperada**
> 
> - Sem semente: **2** valores distintos (0,933 e 0,900). Com semente: **1**.
> - A semente fixa o sorteio (divisões, bootstrap, inicializações): sem ela, o mesmo código dá resultados diferentes e ninguém consegue repetir o estudo.

**b)** Liste os seis arquivos da pasta `entrega_projeto_iris/` e a função de cada um. Cite um item que deve ir no `.gitignore` e um que nunca pode subir ao GitHub. *(3 pontos)*

> **Resposta esperada**
> 
> - `README.md` (documentação); `iris.csv` (dados usados); `metricas.json` (números do teste); `modelo_classificacao.joblib` e `modelo_regressao.joblib` (modelos salvos); `requirements.txt` (versões das bibliotecas).
> - `.gitignore`: `__pycache__/`, `.ipynb_checkpoints/` ou `*.joblib` (modelos grandes).
> - Nunca subir: senhas, chaves de API ou dados pessoais reais (LGPD).

**c)** Compare as três importâncias da tabela. Elas concordam? Por que podem discordar e por que importância não é causa? *(2 pontos)*

> **Resposta esperada**
> 
> - Concordam no essencial: `larg_petala` e `comp_petala` lideram em todos os métodos. A ordem de `larg_sepala` e `comp_sepala` varia (a logística pesa mais `comp_sepala`; a floresta quase ignora `larg_sepala`).
> - Cada método responde a uma pergunta diferente (coeficiente padronizado, divisões da árvore, queda de desempenho ao embaralhar a coluna).
> - Importância mostra o que o modelo **usa**, não o que "faz" a flor ser de uma espécie; variáveis correlacionadas dividem a importância.

**d)** Calcule a acurácia global em validação cruzada e o recall de cada espécie. Onde estão os erros e o que o projeto deve fazer com eles? *(3 pontos)*

> **Resposta esperada**
> 
> - Acurácia = (40 + 38 + 37)/120 = 115/120 = **0,958**; recall: setosa 1,000; versicolor 38/40 = **0,950**; virginica 37/40 = **0,925**.
> - Os 5 erros estão no par **versicolor/virginica**; nunca na setosa.
> - Ação: encaminhar os casos dessa região (confiança baixa) para **conferência do botânico**.

**Total: 10 pontos.**
