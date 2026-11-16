# Dicionário de dados — exemplo resolvido (Entrega 2)

**Fonte:** Breast Cancer Wisconsin (Diagnostic) · **Autores:** W. Wolberg, O. Mangasarian, N. Street, W. Street (1993) · **Link:** UCI Machine Learning Repository, via `sklearn.datasets.load_breast_cancer` · **Data de acesso:** 06/11/2026 · **Licença:** CC BY 4.0 · **Linhas × colunas:** 569 × 31 (30 features + alvo)

As 30 features resultam de **10 características** do núcleo celular, calculadas em cada imagem de punção aspirativa, cada uma em três versões: **média** (`mean …`), **erro-padrão** (`… error`) e **pior valor** (`worst …`, a média dos três maiores).

| Característica (versões mean / error / worst) | Descrição | Tipo | Unidade | Faixa observada (média) | % ausentes |
|---|---|---|---|---|:-:|
| radius | Média das distâncias do centro ao contorno | numérica contínua | µm (escala da imagem) | 6,98 a 28,11 | 0 |
| texture | Desvio-padrão dos tons de cinza | numérica contínua | adimensional | 9,71 a 39,28 | 0 |
| perimeter | Perímetro do núcleo | numérica contínua | µm | 43,79 a 188,50 | 0 |
| area | Área do núcleo | numérica contínua | µm² | 143,5 a 2.501 | 0 |
| smoothness | Variação local do comprimento dos raios | numérica contínua | adimensional | 0,05 a 0,16 | 0 |
| compactness | perímetro² ÷ área − 1 | numérica contínua | adimensional | 0,02 a 0,35 | 0 |
| concavity | Gravidade das concavidades do contorno | numérica contínua | adimensional | — | 0 |
| concave points | Número de pontos côncavos do contorno | numérica contínua | adimensional | — | 0 |
| symmetry | Simetria do núcleo | numérica contínua | adimensional | — | 0 |
| fractal dimension | “Aproximação da linha de costa” − 1 | numérica contínua | adimensional | — | 0 |
| **maligno** (alvo) | 1 = maligno, 0 = benigno | categórica nominal (binária) | — | 0 ou 1 | 0 |

**Qualidade:** sem ausentes e sem duplicatas; 21 pares de variáveis com |correlação| > 0,9 (raio, perímetro e área medem quase a mesma coisa); escalas muito diferentes (área até 2.501; suavidade até 0,16), logo **padronização é necessária**. Classes: 357 benignos (62,7%) e 212 malignos (37,3%).

## LGPD (resumo; detalhe em `05_lgpd_e_etica.md`)
- **Dados pessoais ou sensíveis?** A base não contém identificadores (nome, CPF, prontuário); são medidas anonimizadas. Contudo, dados de **saúde** são sensíveis (art. 11) se vinculados a uma pessoa.
- **Finalidade:** estudo didático de classificação.
