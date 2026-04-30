# Frente 1 — URLs com fetch falho ou parcial

| URL | Status | Motivo | Mitigação aplicada |
|---|---|---|---|
| https://arxiv.org/pdf/2109.09824 | Parcial | PDF binário — texto codificado em FlateDecode não-parseável pelo WebFetch | Substituído pela versão `arxiv.org/html/2109.09824v6` (sucesso integral) e `arxiv.org/abs/2109.09824` |
| https://arxiv.org/pdf/2506.05941 | Parcial | PDF parcialmente parseado; metadados extraídos mas tabelas de resultados ilegíveis | Mantido com nota explícita de "números específicos não extraídos" |
| https://arxiv.org/pdf/2103.08250 | Falhou | PDF binário ilegível | Substituído por `arxiv.org/abs/2103.08250` + WebSearch para detalhes |
| https://arxiv.org/pdf/2305.14406 | Falhou | PDF binário ilegível | Substituído por `ar5iv.labs.arxiv.org/html/2305.14406` (extração rica e completa) |
| https://link.springer.com/article/10.1007/s41060-025-00888-8 | Falhou (303 redirect) | Springer paywall + redirect não seguido pelo WebFetch | WebSearch + ResearchGate; conteúdo qualitativo recuperado, mas números de avaliação ficaram atrás do paywall |
| https://www.nature.com/articles/s41598-022-23052-9 | Falhou (303 redirect) | Nature paywall/redirect | WebSearch identificou paper como FashionCLIP (Chia et al. 2022); detalhes técnicos via blog/HF/GitHub |
| https://www.nature.com/articles/s41598-022-23052-9.pdf | Falhou (303) | Mesmo motivo | Idem |
| https://www.sciencedirect.com/science/article/abs/pii/S0169207023000134 | Falhou (403 Forbidden) | Elsevier bloqueia bots | Substituído por `ideas.repec.org/a/eee/intfor/v40y2024i1p247-267.html` (sucesso) |
| https://www.researchgate.net/publication/399578690_... | Falhou (403) | ResearchGate exige login | Conteúdo recuperado via WebSearch (snippet expandido) |
| https://dspace.mit.edu/handle/1721.1/136919.2 | Parcial | Apenas abstract público; metadados úteis limitados | Mantido com nota "extração limitada" |

## Observações

- Padrão de falha: **PDFs grandes (>500 KB)** em `arxiv.org/pdf/*` raramente são parseáveis via WebFetch — preferir sempre as variantes `arxiv.org/html/*` ou `ar5iv.labs.arxiv.org/html/*` quando existirem.
- Editores comerciais (Springer, Nature, ScienceDirect) retornam 303/403 — usar mirrors institucionais (repec, pure.uva.nl, mit dspace) ou OpenReview/arXiv preprints quando disponíveis.
- ResearchGate é hostil a bots não-autenticados; usar WebSearch que extrai snippets já indexados.
