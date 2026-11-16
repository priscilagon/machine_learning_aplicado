# Identificação de espécies de íris (projeto didático)

## O que o projeto faz
Identifica a espécie de uma íris (setosa, versicolor ou virginica) a partir de 4 medidas em cm e estima o comprimento da pétala.
Cenário didático; dados reais da base clássica de Fisher (1936), cópia do repositório UCI (150 flores).

## Resultado no teste (30 flores, aberto uma única vez)
- Classificação (Regressão logística): acurácia 0.933 (IC 95% por bootstrap: 0.83 a 1.00); menor recall por espécie: 0.90.
- Regressão (Regressão linear): R2 = 0.970; erro médio absoluto = 0.23 cm.

## Como reproduzir
1. `pip install -r requirements.txt`
2. Abra o notebook e execute todas as células em ordem (semente fixa = 42).
3. Para usar o modelo: `joblib.load('modelo_classificacao.joblib').predict(tabela)` com as colunas comp_sepala, larg_sepala, comp_petala, larg_petala.

## Limitações
Base pequena (150 flores): o teste tem 30 e o intervalo de confiança é largo. Não generalizar para outras espécies, plantas ou regiões.
Versicolor e virginica se sobrepõem: casos com baixa confiança devem ser conferidos por um especialista.
