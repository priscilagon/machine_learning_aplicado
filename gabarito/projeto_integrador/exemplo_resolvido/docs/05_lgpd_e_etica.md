# LGPD e ética — exemplo resolvido (Entrega 2)

| Pergunta | Resposta da equipe |
|---|---|
| Há dados pessoais? | Não há identificadores diretos (nome, documento, prontuário, endereço). São 30 medidas numéricas por exame. |
| Há dados sensíveis? | Sim, por natureza: **dados de saúde** (art. 5º, II e art. 11 da LGPD) se puderem ser associados a uma pessoa. Na base usada, estão anonimizados e públicos. |
| Base legal e finalidade | Uso acadêmico com base pública (CC BY 4.0); finalidade exclusiva de ensino. |
| Minimização | Só as medidas necessárias; nenhuma coluna identificadora é copiada para o projeto. |
| Medidas de proteção | Dados não ficam em repositório próprio (carregados pelo scikit-learn); se fossem dados reais, ficariam fora do GitHub, com acesso restrito. |
| Quem pode ser prejudicado por um erro? | Pacientes: falso negativo atrasa diagnóstico; falso positivo gera exames e ansiedade. |
| Viés e representatividade | Base de uma instituição dos EUA, anos 1990: pode não representar outras populações ou equipamentos. |
| Transparência e supervisão humana | O modelo apenas prioriza a revisão; a decisão é do especialista (art. 20 da LGPD: direito à revisão humana). |
| Uso indevido a evitar | Usar o modelo como diagnóstico definitivo ou para negar atendimento. |
