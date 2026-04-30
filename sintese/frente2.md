# Frente 2 — Agentes-Persona como Críticos Sintéticos de Coleção

> **Aviso de risco**: esta frente tem o maior risco de alucinação de todo o dossiê. A distinção entre "LLM personas funcionam" e "LLM personas parecem funcionar" é sutil e tecnicamente carregada. O resumo executivo reflete a literatura — não um endosso acrítico da técnica.

## Síntese executiva

A literatura de 2024–2025 convergiu em dois resultados simultâneos que parecem contraditórios mas não são: (1) LLM personas com condicionamento adequado conseguem replicar **distribuições de preferência populacionais** com 80–90% de alinhamento em categorias familiares (PyMC Labs/Colgate, PAARS/Amazon); e (2) LLM personas **falham sistematicamente** quando o objetivo é representar perfis complexos/incongruentes, posições minoritárias ou julgamento estético original (Goli/INFORMS, Liu et al./ACL, Li et al./arXiv).

O mecanismo de falha é consistente através de três papers independentes: LLMs otimizam para a resposta modal ("Das Man") — logo reproduzem bem a moda central da distribuição mas apagam os consumidores de cauda, exatamente os early adopters que definem o sucesso de uma coleção fashion-forward. Para Farm — cuja proposta de valor é exatamente a cauda estética — isso é um risco estrutural, não marginal.

A aplicação defensável não é "substituir consumer panel por personas" mas "usar personas para screening em massa + geração de hipóteses, com validação humana nos finalistas". Há evidência para essa arquitetura parcial; não há para a versão forte.

---

## Findings por sub-pergunta

### LLM personas conseguem replicar preferências de consumidor?

**Evidência positiva:**

- **SSR method (Maier et al. 2025, PyMC Labs + Colgate-Palmolive, arXiv 2510.08338)**: Semantic Similarity Rating — LLM gera texto livre sobre intenção de compra → embedding → cosine similarity com âncoras Likert → distribuição probabilística. Resultado: **KS=0.88** de similaridade com distribuições humanas (vs. 0.26 com Likert direto). Atinge 90% do "teto de test-retest" humano. Condicionamento demográfico é obrigatório — sem ele, KS=0.91 de aparência mas 50% de alinhamento correto. Dataset: 9.300 respostas humanas em 57 surveys de produtos Colgate-Palmolive. ([arXiv 2510.08338](https://arxiv.org/abs/2510.08338))
- **PAARS (Mansour et al. 2025, Amazon, arXiv 2503.24228)**: framework de agentes com persona derivada de histórico real de transações. Item selection: baseline 25,46% → full persona 47,26% (+21,8 pp). KL divergence de distribuições populacionais: −55% (item selection), −68% (session generation). A/B test direcional: 2/3 corretos — mas magnitude 10–30x inflada. Visual modality: **ausente** — sistema só processa texto. ([arXiv 2503.24228](https://arxiv.org/abs/2503.24228))
- **HBS WP 23-062 (Brand, Israeli & Ngwe 2023)**: GPT-3.5 para simulação de conjoint — WTP toothpaste $3.40 vs. $3.27 humano (1,5% diferença). Fine-tuning melhora alinhamento dentro de categoria mas não entre categorias ou em segmentos heterogêneos. ([SSRN 4395751](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4395751))

**Counter-evidence:**

- **Goli & Singh 2024 (Marketing Science, INFORMS)**: "Directly using LLMs in place of human respondents for preference elicitation may be misleading." GPT-3.5 tem preferências lexicográficas (extremo ausente em humanos). GPT-4 melhora mas discount rates muito acima do humano. Conclusão: bom para geração de hipóteses, não para substituição de respondente. ([Mktg Science 43(4), 2024](https://pubsonline.informs.org/doi/10.1287/mksc.2023.0306))
- **Liu, Diab & Fried 2024 (ACL Findings)**: LLMs 9,7% menos "steerable" para personas incongruentes (perfis com traços contraditórios) que para estereótipos. RLHF-tuned: mais alinhado em alguns casos mas **menos diverso** na distribuição de respostas. Implicação para moda: consumidor que compra minimalismo E peças maximalist de vez em quando = persona incongruente → o LLM vai achatar para o estereótipo. ([ACL 2024](https://aclanthology.org/2024.findings-acl.586/))
- **Li, Li & Qiu 2025 (arXiv 2507.02919)**: GPT-4 e Llama 3.1 (8B/70B/405B) têm "severe homogenization" e "significant structural inconsistencies" vs. ANES humano. Hipótese dos autores: "accuracy-optimization hypothesis" — o modelo foi treinado para dar a resposta mais provável, logo reproduz a moda, não a distribuição. Nenhum tamanho de modelo resolve o problema. ([arXiv 2507.02919](https://arxiv.org/abs/2507.02919))
- **MRS Delphi Report 2024**: UK Market Research Society identifica "normative flattening" como risco central; recomenda uso apenas para screening inicial, nunca como substituto de pesquisa primária humana em categorias de produto novas ou com forte componente emocional/irracional. ([MRS 2024](https://www.mrs.org.uk/pdf/MRS_Delphi_synthetic.pdf))

### Existe evidência específica de LLM personas avaliando produtos de moda?

Não. Nenhum paper peer-reviewed testa personas LLM avaliando coleções de moda como críticos qualitativos de sortimento. Os papers mais próximos:
- **PAARS (Amazon 2025)**: agentes compradores, não críticos de coleção. Sem visual. Categoria: e-commerce geral.
- **Frontiers / AODR (Aalto 2025)**: GenAI em processo de design de moda — foco em geração, não em crítica de coleção existente.
- **DALL-E 3 + moda (Pusan National University)**: 67,6% de fidelidade na implementação de prompts fashion. Modelo "inclina para ready-to-wear" e falha em elementos de trend específicos — relevante como evidência de viés estético sistemático.

**O gap é claro**: a aplicação específica de LLM personas como críticos de sortimento pré-lançamento em moda **não existe na literatura**. É, por definição, território de pioneirismo com risco alto.

### Qual metodologia minimiza o risco de alucinação?

Combinando os papers positivos (PAARS + SSR + HBS):

1. **Persona derivada de dados reais** (histórico transacional do CRM), não de descrição textual ad hoc. PAARS: persona mined from 6 months of purchase history > self-described persona.
2. **Elicitação indireta via SSR** (texto livre → embedding → Likert), não pergunta direta de rating. Maier et al.: KS de 0.26 → 0.88 só mudando o método de pergunta.
3. **Avaliação em nível de população**, não de indivíduo. PAARS: KL divergence de distribuição > individual accuracy.
4. **Uso como screening/hipótese**, com validação humana em finalistas. MRS Delphi, HBS WP.
5. **Flagging explícito de early adopter / cauda estética como não-confiável** — o Das Man effect (Li et al.) torna persona de nicho intrinsecamente não-confiável.

---

## Tabela comparativa de abordagens

| Técnica | Autor / Org | Ano | Stance | Métrica central | Limitação crítica para moda |
|---|---|---|---|---|---|
| SSR via embedding | Maier et al. (PyMC + Colgate) | 2025 | PRO | KS=0.88; 90% test-retest ceiling | Domínio novo (moda sazonal) pode não estar no training data |
| PAARS agentic shoppers | Mansour et al. (Amazon) | 2025 | PRO | +21.8pp item selection; −68% KL | Sem visual; magnitude A/B 10–30x inflada |
| LLM conjoint (GPT-3.5) | Brand, Israeli, Ngwe (HBS) | 2023 | PRO (condicional) | WTP 1.5% diferença | Fine-tuning não funciona cross-category |
| Direct preference elicitation | Goli & Singh (INFORMS) | 2024 | COUNTER | Discount rate muito > humano | Elicitação direta é misleading |
| Incongruous persona steering | Liu, Diab, Fried (ACL) | 2024 | COUNTER | 9.7% steerability gap | Perfis complexos de moda → estereótipo |
| Silicon sampling / Das Man | Li, Li, Qiu (arXiv) | 2025 | COUNTER | Severe homogenization (todos os modelos) | Early adopters invisíveis |
| MRS guidance | Market Research Society | 2024 | CAUTIONARY | Normative flattening | Categoria nova + emocional = risco alto |

---

## Fontes Tier 1 priorizadas

1. Maier et al. — *"LLMs Reproduce Human Purchase Intent via SSR"* — [arXiv 2510.08338](https://arxiv.org/abs/2510.08338)
2. Mansour et al. — *"PAARS: Persona Aligned Agentic Retail Shoppers"* — [arXiv 2503.24228](https://arxiv.org/abs/2503.24228)
3. Goli & Singh — *"Can LLMs Capture Human Preferences?"* — [Marketing Science 2024](https://pubsonline.informs.org/doi/10.1287/mksc.2023.0306)
4. Liu, Diab & Fried — *"Evaluating LLM Biases in Persona-Steered Generation"* — [ACL Findings 2024](https://aclanthology.org/2024.findings-acl.586/)
5. Li, Li & Qiu — *"Representativeness and Structural Consistency of Silicon Samples"* — [arXiv 2507.02919](https://arxiv.org/abs/2507.02919)
6. Brand, Israeli & Ngwe — *"Using LLMs for Market Research"* — [HBS WP 23-062](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4395751)

---

## Gaps onde a evidência é fraca ou inexistente

1. **Critica qualitativa de coleção por LLM**: zero papers avaliando coerência estética de coleção via personas. É território virgem.
2. **Visual modality em personas de moda**: PAARS não tem visual. Sem benchmark de "persona + imagem de produto → julgamento estético confiável".
3. **Early adopter / nicho de moda**: Das Man effect torna esse segmento exatamente o menos confiável — e é o mais valioso para uma marca fashion-forward.
4. **Validação longitudinal**: nenhum paper testa se personas LLM acertam o sell-through real depois que a coleção vai ao mercado.
5. **Moda não-ocidental / brasileira**: training data LLM tem viés anglófono/euro. Mercado brasileiro de moda premium tem especificidades (cores, prints, tropicalidade) possivelmente sub-representadas.

---

## Aplicação ao caso Farm

**O que é defensável hoje:**

1. **Screening de coleção em massa** (quais peças têm problemas óbvios de apelo) via personas simples condicionadas a perfil de cliente Farm (demográfico + histórico de compra). Usar SSR para elicitar distribuições, não Likert direto. Aceitar que o output é "o que a cliente média acha" — útil para eliminar outliers negativos, não para identificar winners.

2. **Geração de hipóteses sobre drivers de preferência** (por que este print pode ser mais ou menos receptivo que aquele). HBS WP valida esse uso — LLMs são bons para articular trade-offs de atributo.

3. **Síntese de feedback textual de coleções anteriores** (reviews, SAC, devoluções com comentário) via NLP para alimentar o perfil da persona. Isso ancora a persona em comportamento real da cliente Farm, reduzindo o gap de domínio.

**O que NÃO fazer:**

- Usar personas LLM para prever sell-through numérico — magnitude A/B é 10–30x inflada (PAARS)
- Depender de personas LLM para identificar potencial de peças de nicho / trend de cauda — Das Man effect as apaga
- Substituir pesquisa qualitativa com clientes reais na validação final de coleção

**Onde Farm pode ser pioneira:**
- Construir o primeiro benchmark público de "LLM persona vs. sell-through real em moda DTC premium brasileira" — validar se personas LLM acertam a direção de performance de coleção. Hoje não existe esse dado.
- Pipeline: persona derivada de CRM Farm → SSR elicitation sobre imagens de coleção → comparação com sell-through 30 dias → calibração do modelo de persona.
