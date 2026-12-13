# Gabarito · Questão 03 · Aula 3: Dicionário de dados e exploração (EDA)

> Enunciado: [`atividades_avaliativas/notebook_iris/questao03_dicionario_de_dados_e_exploracao_eda.md`](../../../atividades_avaliativas/notebook_iris/questao03_dicionario_de_dados_e_exploracao_eda.md).
> Aceite redações equivalentes e respostas corretas com raciocínio diferente do indicado. Em questões de cálculo, dê pontuação parcial a desenvolvimento correto com erro de arredondamento.

A base `iris.csv` tem 150 flores, 3 espécies de 50 e 4 medidas em cm, sem valores ausentes. A tabela abaixo traz médias e desvios-padrão por espécie. O notebook também comparou o arquivo com a cópia do scikit-learn e encontrou 2 linhas diferentes (linhas 36 e 39 do CSV).

**Dados do notebook (Tabelas 3.3 e 3.4: média e desvio)**

| Espécie | comp_petala (média) | comp_petala (desvio) | larg_petala (média) | larg_petala (desvio) |
|---|---|---|---|---|
| setosa | 1,46 | 0,17 | 0,24 | 0,11 |
| versicolor | 4,26 | 0,47 | 1,33 | 0,20 |
| virginica | 5,55 | 0,55 | 2,03 | 0,27 |

## Itens e respostas esperadas

**a)** Qual medida separa melhor a setosa das demais: `comp_petala` ou `larg_petala`? Justifique comparando a diferença entre médias com os desvios. *(3 pontos)*

> **Resposta esperada**
> 
> - As duas separam bem. Em `comp_petala`, a diferença entre setosa (1,46) e versicolor (4,26) é de 2,80 cm, cerca de 6 desvios da versicolor (0,47) e muito maior que o desvio da setosa (0,17).
> - Em `larg_petala`, a diferença é 1,09 cm, cerca de 5,5 desvios da versicolor (0,20).
> - Conclusão: as medidas da **pétala** separam a setosa **totalmente**; a separação é um pouco mais folgada em `comp_petala`. Aceitar qualquer escolha justificada com números.

**b)** A correlação entre `comp_petala` e `larg_petala` na base toda é 0,96. Isso prova que uma medida causa a outra? Explique usando as médias por espécie. *(3 pontos)*

> **Resposta esperada**
> 
> - **Não.** Correlação não é causa.
> - Parte da correlação vem da **diferença entre espécies**: as médias de ambas crescem de setosa para virginica (1,46 → 5,55 e 0,24 → 2,03). Dentro de uma única espécie a correlação cai bastante.

**c)** O que o notebook concluiu sobre as 2 linhas diferentes do scikit-learn e o que o projeto fez a respeito? Que registro uma boa prática exige? *(2 pontos)*

> **Resposta esperada**
> 
> - A versão do scikit-learn corrige dois registros digitados com erro na cópia do UCI (aviso na documentação do UCI).
> - O projeto usa o arquivo enviado **sem alterá-lo** e registra a diferença.
> - Boa prática: registrar **fonte, versão e correções** feitas nos dados.

**d)** Pelos gráficos (histogramas e boxplots), que par de espécies se sobrepõe? Como isso antecipa onde o modelo terá mais erros? *(2 pontos)*

> **Resposta esperada**
> 
> - **Versicolor e virginica** se sobrepõem, principalmente nas medidas da pétala.
> - Os erros do modelo tendem a ocorrer entre essas duas espécies, nunca na setosa (confirmado na Aula 18).

**Total: 10 pontos.**
