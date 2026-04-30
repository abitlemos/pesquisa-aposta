# Frente 6 — Benchmark de IA/ML em Marcas Farm-Análogas

## Síntese executiva

A conclusão mais importante desta frente é também a mais incômoda: **nenhuma marca fashion DTC premium publicou métricas verificadas de sistema de buying por IA**. Todos os cases públicos ou (a) são de empresas de escala radicalmente diferente (Stitch Fix, ASOS, Zalando), (b) são press releases de vendor sem dados primários (o9/URBN), (c) são marketing de plataforma de mídia mascarado de case técnico (Aritzia/Google), ou (d) usam clientes fictícios (42signals/"StyleSphere").

A marca mais próxima do perfil Farm com dado concreto é Aritzia — DTC premium feminina, coleções sazonais, fashion-forward. O case publicado (Think with Google) reporta +55% YOY demand e +42% e-com revenue Q4. Mas os números medem performance de campanha de Google Ads, não de sistema de forecasting de inventário. A confusão é intencional do ponto de vista de marketing; é fatal do ponto de vista de benchmarking técnico.

O case com maior profundidade técnica de arquitetura é Stitch Fix (eng blog), que descreve 500+ features, UMAP, embeddings de CV, NLP e Markov chains. Mas o modelo de negócio (subscription box) é incomparável ao de uma marca sazonal DTC.

**Implicação para Farm**: o espaço de "marca DTC premium com coleções sazonais curtas usando ML para decisão de buying com evidência publicada" está **vazio**. Isso é tanto uma limitação do benchmark quanto uma oportunidade de pioneirismo.

---

## Findings por marca / empresa

### Stitch Fix — "Style Explorer" (algoritmo-assistido de inventário)

- **Fonte**: [Multithreaded eng blog (2021)](https://multithreaded.stitchfix.com/blog/2021/05/12/algorithm-assisted-inventory-curation/)
- **Farm-análoga?** Não. Subscription box, modelo radicalmente diferente. Sem coleção sazonal.
- **Arquitetura publicada**: >500 features (metadados, imagens via CV, embeddings Style Shuffle, NLP, atributos de tecido). UMAP customizado de ~500 → 8 dimensões. Múltiplos modelos por use-case. Classes A/B/C de item com "lift diferencial". Treinado em dezenas de milhares de styles + dezenas de milhões de interações.
- **Métricas**: nenhuma numérica publicada. O post é rico em arquitetura e deliberadamente omite impacto de negócio quantificado.
- **Algoritmos Tour**: full stack público — collaborative filtering, mixed-effects (preferência longitudinal individual), CNN (imagens Pinterest), NLP (scoring textual), cosine similarity visual, binary optimization (alocação warehouse), genetic algorithms (design de novos items). Sem números de produção.
- **Bias flag**: self-reported, sem peer review.
- **Lição para Farm**: a arquitetura de "merch nodes" (buyer trabalha dentro de espaços definidos por ML, não sobre catálogo completo) é o padrão mais maduro publicado. A ausência de métricas é política deliberada — Stitch Fix trata o stack como vantagem competitiva.

### URBN (Urban Outfitters, Anthropologie, Free People)

- **Fonte 1**: [URBN Engineering / Medium — CV para atribuição de atributos (2019)](https://medium.com/urbn-engineering/exploring-custom-vision-services-for-automated-fashion-product-attribution-part-1-1795457dce9)
- **Fonte 2**: [o9 Solutions press release (2023)](https://o9solutions.com/news/o9-solutions-supports-urbns-digital-transformation-with-next-generation-merchandise-planning-capabilities)
- **Farm-análoga?** Parcialmente — Anthropologie tem price point e estética comparável; operação é multi-brand e muito maior.
- **CV Attribution (2019)**: benchmark de 5 ferramentas comerciais (Google AutoML, Clarifai, Salesforce Einstein, Azure Custom Vision, IBM Watson) + in-house (ResNet50 Keras, ResNet34/50 fast.ai) para classificação de padrão de vestidos (listrado, floral, sólido). Sem accuracy publicada — post é metodologia de avaliação, não resultado.
- **o9 Solutions deployment (2023)**: plataforma cobrindo MFP, assortment planning, demand planning, alocação/reposição. Knowledge graph + agentic AI. Zero métricas. Vendor PR puro.
- **Agentic AI reporting (NRF 2026)**: URBN usa GenAI para condensar relatórios semanais de varejo (anomalias + tendências) de planilhas manuais. Uso operacional, não de buying.
- **Bias flag**: vendor PR + eng blog sem métricas. URBN não divulga impacto de negócio de sistema de ML.

### Aritzia — AI-Driven Demand Sensing

- **Fonte**: [Think with Google (conteúdo removido) + LinkedIn repost](https://www.linkedin.com/posts/think-with-google_how-did-aritzia-achieve-record-breaking-holiday-activity-7378892910697537536-Hi0h)
- **Farm-análoga?** **Sim — a mais próxima no dataset**. DTC premium feminina (~CAD 150–600), fashion-forward, lojas físicas + e-com forte, coleções sazonais, perfil de cliente similar.
- **O que foi construído**: não sistema proprietário de forecasting. Aritzia usou ferramentas Google existentes (Performance Max, Search, YouTube, Local inventory ads) com "AI-powered demand signals" para detecção antecipada de demanda do Super Puff jacket.
- **Métricas reportadas**: +55% YOY demand; +42% e-com revenue Q4; "best online sales day ever on Black Friday".
- **Bias flag crítico**: os números medem performance de campanha de Google Ads, não de sistema de forecasting de inventário. O URL original da Think with Google foi descontinuado. Nenhuma metodologia de isolamento do efeito de AI vs. outros fatores. Google marketing material.
- **Parceiros de tech confirmados**: Microsoft + Altimetrik para supply chain (sem detalhe técnico).
- **Lição para Farm**: Aritzia está usando AI principalmente para otimização de mídia/demanda de mercado — não para buying interno. A confusão entre "AI na campanha" e "AI no buying" é comum nos cases públicos de marcas premium. Farm provavelmente está mais avançada no buying técnico do que Aritzia publicamente aparenta estar.

### Ganni

- **Fonte**: [Lectra/Retviews](https://www.lectra.com/en/library/gannis-strategy), [EDITED blog](https://edited.com/blog/)
- **Farm-análoga?** Sim — premium feminina, DTC + wholesale, moda consciente.
- **O que foi construído**: nada internamente. Ganni usa **Retviews** (Lectra) para inteligência de assortment de concorrentes — ferramenta SaaS que rastreia estoque e preços de competidores. EDITED rastreia Ganni como exemplo (ex.: dobrou opções de leopard print 2022→2024).
- **Métricas**: nenhuma.
- **Lição para Farm**: Ganni opera na frente de inteligência competitiva (monitoring de mercado), não de ML interno. A ferramenta mais relevante é Retviews/EDITED, não um sistema proprietário.

### Reformation

- **Fontes pesquisadas**: sem resultado relevante encontrado.
- **Farm-análoga?** Sim — DTC premium sustentável, forte identidade visual, price point similar.
- **O que foi construído**: nada publicado sobre ML em buying ou forecasting. Comunicação pública foca em sustentabilidade operacional (certificações, materiais), não em tecnologia de previsão.
- **Lição para Farm**: Reformation é um buraco negro técnico. Se tem algo construído internamente, não é público.

### Mejuri

- **Fonte**: [Marqo customer story](https://marqo.ai/customer-stories/mejuri), [NetSuite profile](https://www.netsuite.com/portal/resource/articles/business-strategy/the-mejuri-mystique-how-a-jewelry-startup-built-a-strong-brand-connection-with-customers-from-day-one.shtml)
- **Farm-análoga?** Parcialmente — DTC premium, coleções frequentes, forte presença digital.
- **O que foi construído**: **Marqo vector search** para descoberta semântica de produtos em e-com (metal + pedra + ocasião → busca precisa). **Monday Drop**: lançamento semanal de produtos novos como protocolo de teste de demanda — 4–6 semanas de comprometimento antes de escalar produção. Não é ML — é processo editorial sistemático de product testing.
- **Métricas**: nenhuma de forecasting.
- **Lição para Farm**: Monday Drop é o equivalente qualitativo de um pipeline de cold start — produto novo lançado em pequena escala antes da decisão de profundidade. Mecanismo organizacional, não técnico. Farm tem drops frequentes que poderiam operar de forma similar.

### Sézane

- **Fontes pesquisadas**: nada encontrado.
- **Farm-análoga?** Sim — marca francesa premium DTC, estética forte, coleções sazonais curtas.
- **Lição**: Sézane não publica nada sobre tech stack. Empresa privada, discreta operacionalmente.

---

## Tabela comparativa

| Marca | Farm-análoga | Sistema de buying ML publicado | Métrica verificada | Fonte primária |
|---|---|---|---|---|
| Stitch Fix | Não | Sim (merch node algorithm) | Nenhuma | Eng blog (sem números) |
| URBN/Anthropologie | Parcial | Sim (o9 MFP + demand planning) | Nenhuma | Vendor PR |
| Aritzia | **Sim** | Não (usa ferramentas Google Ads) | +55% demand (campanha, não forecast) | Google marketing |
| Ganni | Sim | Não (usa Retviews terceiro) | Nenhuma | Vendor site |
| Reformation | Sim | Desconhecido | Nenhuma | Nada encontrado |
| Mejuri | Parcial | Não (vector search + protocolo manual) | Nenhuma | Vendor case |
| Sézane | Sim | Desconhecido | Nenhuma | Nada encontrado |

---

## Fontes priorizadas

1. Stitch Fix Eng Blog — *"Algorithm-Assisted Inventory Curation"* — [Multithreaded 2021](https://multithreaded.stitchfix.com/blog/2021/05/12/algorithm-assisted-inventory-curation/)
2. Stitch Fix — *"Algorithms Tour"* — [stitchfix.com](https://algorithms-tour.stitchfix.com/)
3. URBN Engineering — *"CV for Automated Fashion Product Attribution"* — [Medium 2019](https://medium.com/urbn-engineering/exploring-custom-vision-services-for-automated-fashion-product-attribution-part-1-1795457dce9)
4. Think with Google — *"Aritzia Holiday AI Campaign"* — [via LinkedIn](https://www.linkedin.com/posts/think-with-google_how-did-aritzia-achieve-record-breaking-holiday-activity-7378892910697537536-Hi0h)

---

## Gaps e implicações para Farm

1. **O benchmark não existe para o problema de Farm**: nenhuma marca DTC premium de moda sazonal publicou sistema de ML para decisão de buying com métricas verificadas. Farm pode ser a primeira.

2. **Confusão AI-de-mídia vs. AI-de-buying**: cases "with AI" em fashion premium geralmente se referem a otimização de campanhas de mídia (Aritzia/Google), não a previsão de sortimento. A distinção é importante para não comparar laranjas com maçãs.

3. **O modelo Stitch Fix de "merch nodes"** — buyer trabalha dentro de espaços definidos algoritmicamente — é a arquitetura mais madura publicada para buying assistido por ML. Aplicação a Farm requer adaptação para coleções sazonais com cold start (Stitch Fix tem inventário perene, não lançamentos sazonais).

4. **Monday Drop (Mejuri) como benchmark organizacional**: protocolo de lançamento em pequena escala antes de decisão de profundidade resolve o cold start sem ML — é hedge operacional. Farm com drops frequentes tem estrutura similar que poderia ser formalizada como protocolo antes de qualquer sistema preditivo.

5. **URBN como benchmark de plataforma enterprise**: para Farm em escala de grupo (Azzas), o caminho de o9 Solutions para MFP + assortment + demand planning é o benchmark de plataforma mais documentado. Sem ROI publicado, mas a escolha de plataforma é rastreável.
