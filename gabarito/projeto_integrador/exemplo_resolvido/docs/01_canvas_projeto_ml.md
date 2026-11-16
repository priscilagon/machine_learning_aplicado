# Canvas do Projeto de ML — exemplo resolvido (Entrega 1)

| Campo | Resposta da equipe |
|---|---|
| **Pergunta de negócio** | Podemos apoiar a triagem de exames de mama indicando, a partir de medidas da imagem de uma amostra, quais têm maior chance de ser **malignas**, para priorizar a revisão do especialista? |
| **Usuários e decisões afetadas** | Equipe de patologia (prioriza a fila de revisão). O modelo **não decide** o diagnóstico; só ordena a atenção humana. |
| **Tipo de problema** | Classificação binária (supervisionado) |
| **Variável-alvo** | `maligno` (1 = maligno, 0 = benigno), definida pelo diagnóstico confirmado da base |
| **Momento da previsão** | Depois da análise da imagem da amostra, quando as 30 medidas já existem; nenhuma medida usa o diagnóstico final |
| **Features candidatas** | 30 medidas numéricas (média, erro-padrão e pior valor de 10 características do núcleo celular) |
| **Dados disponíveis** | Breast Cancer Wisconsin (Diagnostic), UCI, licença CC BY 4.0, 569 exames, distribuída com o scikit-learn |
| **Métrica principal e por quê** | **Recall da classe maligno**: deixar passar um maligno (falso negativo) custa mais que pedir uma revisão extra. Precisão e F1 como apoio. |
| **Critério de sucesso mensurável** | Recall ≥ 95% para a classe *maligno* no conjunto de teste (20%, `random_state=42`), com precisão ≥ 90% |
| **Baseline** | Prever sempre “benigno”: acurácia 62,7% e recall 0 |
| **Riscos e impactos** | Falso negativo atrasa um diagnóstico; falso positivo gera ansiedade e exames extras. Base de uma única instituição (pode não generalizar). Dados de saúde são sensíveis (LGPD, art. 11). Uso **didático**, não clínico. |
| **Fora do escopo** | Diagnóstico automático, imagens brutas, outras doenças |

**Justificativa (parágrafo):** o problema é real, tem custo assimétrico entre os erros e permite um critério objetivo (recall com precisão mínima). O baseline mostra por que a acurácia sozinha não serve: 62,7% sem detectar nenhum maligno.
