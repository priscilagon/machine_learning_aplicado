# Como usar este repositório

## 1. Abrir os notebooks no Colab
1. Entre no repositório no GitHub e abra o `.ipynb` desejado.
2. Clique em **Open in Colab** (ou use o link do README).
3. Execute as células **em ordem** (Ambiente → Executar tudo).
4. Quando pedir, envie `data/raw/conjunto-dados.csv`.

## 2. Fluxo de trabalho do aluno (Git/GitHub)
1. Crie sua cópia (**Fork** ou repositório próprio a partir de `projeto-integrador/modelo-repositorio-do-aluno/`).
2. A cada aula, faça um *commit* com mensagem clara: `aula 07: regressão logística e matriz de confusão`.
3. Guarde seus experimentos em `experimentos_log.csv`.
4. Entregue o link do repositório na Aula 20.

```bash
git clone https://github.com/<usuario>/<repositorio>.git
cd <repositorio>
git checkout -b aula-07
git add .
git commit -m "aula 07: regressão logística"
git push -u origin aula-07
```

## 3. Regras de ouro do projeto
- Divida treino/validação/teste **antes** de ajustar qualquer transformação (sem vazamento).
- Use a **semente 42** em tudo que for aleatório.
- Use o **teste uma única vez**, no final.
- Escolha a métrica pelo **custo do erro**.
- Documente as **limitações**.

## 4. Convenções de pastas e nomes
- Notebooks: `NN_descricao.ipynb`, saídas limpas antes do commit.
- Dados originais ficam em `data/raw/` e **nunca** são editados.
