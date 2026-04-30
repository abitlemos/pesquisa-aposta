# Frente 4 — Customer Research Integrado ao Buying

## Síntese executiva

A literatura disponível divide Frente 4 em três clusters técnicos distintos: (1) **sinais de demanda pré-lançamento derivados de dados públicos** (Google Trends, search queries), onde há evidência acadêmica sólida de valor preditivo; (2) **análise de feedback de cliente via NLP/ML** (reviews, NPS, devoluções), onde modelos publicados são técnicos mas quase nunca integrados a decisões de buying pré-temporada; e (3) **pesquisa de consumidor formal como input de buying** (conjoint, co-criação, VoC digital), onde a prática industrial está à frente da evidência acadêmica.

O gap central: nenhum paper peer-reviewed integra sistematicamente sinais de consumidor diretamente em decisões de compra pré-temporada para moda. A literatura trata os dois lados (consumer signals e buying decisions) como problemas separados. A integração — o que a Frente 4 quer — é operacional/empresarial, não acadêmica. As plataformas mais avançadas (WGSN TrendCurve, First Insight) não publicam metodologia verificável.

Counter-evidence importante: NPS transacional de cliente existente NÃO prediz crescimento de vendas (Baehre et al. 2022); NPS de mercado amplo (incluindo não-clientes) prediz. Taxa de devolução como proxy de qualidade tem modelo GNN publicado mas com ganho marginal sobre LightGBM (~1% AUC).

---

## Findings por sub-pergunta

### Que sinais de consumidor têm valor preditivo verificado pré-lançamento?

- **Google Trends (Silva et al. 2019, MDPI Social Sciences)**: série mensal de volume de busca prediz comportamento de compra de moda antes de dados de venda. Modelo: SSA (Singular Spectrum Analysis) para denoising + NNAR (Neural Network Autoregression) = **DNNAR**. RRMSE 0.72 em h=1 vs. ARIMA 1.0 (referência) — **28% melhor**. Correlação entre busca web e Google Shopping intent: r = 0.72 para Burberry. SSA denoising é crítico — sem ele o ganho some. ([Silva et al. 2019](https://www.mdpi.com/2076-0760/8/4/111))
- **LinkedIn (Nabavi)**: uso prático de GT por categoria/cor para decisões de buying e redução de markdowns; não é paper — é case operacional. Complementa Silva et al. como evidência de uso real.
- **Wishlists pré-lançamento** (Boutique Hub × Swym): preferências de tamanho/cor/produto capturadas em wishlist são sinais de demanda específica por SKU antes do lançamento. Sem paper acadêmico — prática de plataforma DTC.
- **NPS de mercado amplo (Baehre et al. 2022, Warwick)**: NPS coletado de amostra geral de compradores potenciais (não apenas de clientes existentes) prediz crescimento de vendas (coeficiente p<0.05 em painel de 7 marcas × 5 anos). **NPS transacional de cliente recorrente NÃO prediz** — viés de seleção elimina o sinal. Implicação: pesquisa pré-lançamento com amostra ampla tem mais valor que satisfação do cliente fiel. ([Baehre et al. 2022](https://wrap.warwick.ac.uk/id/eprint/154989/))

### Que técnicas transformam feedback qualitativo em sinal estruturado?

- **NLP pipeline (Tian et al. 2024, arXiv 2405.04692)**: VADER/TextBlob + LDA topic modeling + radar chart comparativo por atributo. Aplicado a 168 reviews de equipamentos industriais. Exportável para reviews de moda: identificar atributos de reclamação (caimento, cor) por cluster de produto na primeira semana pós-lançamento → sinaliza necessidade de ajuste antes de reposição. Pipeline replicável, open-source. ([arXiv 2405.04692](https://arxiv.org/abs/2405.04692))
- **GNN para predição de devoluções (Ma & Wang 2024, MDPI Electronics)**: COP-HGNN (grafo heterogêneo tripartido Cliente–Pedido–Produto). Dataset: 2,6 M transações, varejista online de moda chinês, taxa média de devolução 52,67%. **AUC = 0.6864 vs. LightGBM 0.6801 (+0.93%)**. Para clientes com 5+ compras: AUC 0.7311. Ganho marginal mas estrutura do grafo é relevante: identifica combinações produto×cliente com alto risco de devolução antes do envio — proxy inverso de aceitação de atributo. ([MDPI 2024](https://www.mdpi.com/2079-9292/13/17/3496))
- **NLP em feedback de moda**: paper de NLP genérico (arXiv 2405.04692) é o único com pipeline verificável. Não há paper peer-reviewed que aplique NLP a reviews de moda e valide ligação com decisão de buying.

### Que métodos de pesquisa formal de consumidor informam o buying?

- **Conjoint analysis para seleção de coleção**: metodologia estabelecida em pesquisa de marketing. Captura trade-offs de preferência por atributo (cor × silhueta × faixa de preço × estampa) antes de lançamento. Plataformas como Conjointly automatizam. Não há paper peer-reviewed ligando resultado de conjoint a decisão de buying em moda — gap direto.
- **Co-criação (UBI, Dissertação)**: modelo acadêmico propondo integração de consumidor no processo de fabricação em moda. Case de Betabrand: modelo de negócio inteiramente baseado em co-criação — produtos passam por validação de comunidade antes de produção. Evidência de que co-criação reduz risco de buying, mas sem lift quantificado.
- **VoC digital (First Insight)**: plataforma comercial que pontua produtos novos antes do buy via micro-pesquisas com consumidores reais. Não publica metodologia verificável. Posição de mercado sugere demanda real.
- **Revisão sistemática 2022–2025 (Zhang & Liu 2026, MDPI JTAER)**: 50 papers de IA em pesquisa de consumidor de moda. Constatação-chave: **68% usam dados de survey/experimento, não dados transacionais reais**; ~40% focados em chatbots. **Nenhum paper revisado integra sinais de consumidor diretamente a decisões de compra pré-temporada** — gap explicitado pela revisão mais recente disponível. ([MDPI JTAER 2026](https://www.mdpi.com/0718-1876/21/3/74))

### Que sinais de retorno/qualidade informam o buying antes de novos pedidos?

- **Taxa de devolução por atributo como early warning**: modelo GNN (Ma & Wang 2024) identifica padrões de devolução por combinação produto×cliente antes do envio. Aplicação downstream: comparar taxa de devolução de SKU por atributo (cor, tamanho, fit) entre temporadas para sinalizar riscos de buying repetido.
- **Gap identificado**: nenhum paper fecha o loop entre taxa de devolução e decision de recompra/profundidade de buying. Zalando e ASOS operam isso internamente mas não publicam metodologia.

---

## Tabela comparativa de abordagens

| Técnica | Autor / Org | Ano | Input | Output | Métrica | Lift |
|---|---|---|---|---|---|---|
| DNNAR (SSA+NNAR) em GT | Silva et al. (Bristol/Hull) | 2019 | Google Trends mensal | Forecast de busca fashion | RRMSE | −28% vs. ARIMA |
| NPS de mercado amplo | Baehre et al. (Warwick) | 2022 | NPS survey amostra geral | Predição de crescimento de vendas | Coeficiente p<0.05 | Signif. (NPS transacional: n.s.) |
| COP-HGNN (retornos) | Ma & Wang | 2024 | Grafo C-O-P | Predição de devolução por item | AUC 0.6864 | +0.93% vs. LightGBM |
| NLP pipeline (reviews) | Tian et al. | 2024 | Reviews texto livre | Score de sentimento + temas por atributo | Score composto | Descritivo — sem lift preditivo |
| Conjoint analysis | Metodologia estabelecida | — | Pesquisa de preferência | Utilidade por atributo | Parti-worth utilities | Sem lift publicado em moda |
| Revisão sistemática IA-consumer | Zhang & Liu | 2026 | 50 papers | Gap map | — | Gap identificado: integração a buying não existe na literatura |

---

## Fontes Tier 1 priorizadas

1. Silva et al. — *"Googling Fashion"* — [MDPI Social Sciences 2019](https://www.mdpi.com/2076-0760/8/4/111)
2. Baehre et al. — *"NPS to predict sales growth"* — [Warwick 2022](https://wrap.warwick.ac.uk/id/eprint/154989/)
3. Ma & Wang — *"Proactive Return Prediction using HGNN"* — [MDPI Electronics 2024](https://www.mdpi.com/2079-9292/13/17/3496)
4. Tian et al. — *"NLP for User Feedback Analysis"* — [arXiv 2405.04692](https://arxiv.org/abs/2405.04692)
5. Zhang & Liu — *"AI-Driven Consumer Research in Fashion: Systematic Review 2022–2025"* — [MDPI JTAER 2026](https://www.mdpi.com/0718-1876/21/3/74)

---

## Gaps onde a evidência é fraca ou inexistente

1. **Integração direta sinal-de-consumidor → decisão-de-buying**: nenhum paper fecha esse loop. A revisão sistemática de 2026 confirma explicitamente o gap.
2. **Conjoint em moda para buying**: uso de conjoint para validar coleção antes do buy é prática industrial, não acadêmica — sem lift publicado.
3. **Wishlist/waitlist como sinal de profundidade**: lógica clara (SKU com alta taxa de wishlist pré-lançamento merece compra mais profunda) mas sem paper validando predição de sell-through a partir de wishlists.
4. **NLP em reviews de moda ligado a buying**: pipeline NLP de arXiv 2405.04692 é genérico. Aplicação a moda com validação de link com recompra/profundidade é gap aberto.
5. **NPS de mercado em fashion premium brasileiro**: evidência de Baehre et al. é em sportswear EUA. Transferência para DTC premium brasileiro requer validação.

---

## Aplicação ao caso Farm

**O que tem evidência para implementar:**

1. **Google Trends por categoria/cor/estampa como sinal pré-lançamento** (complementar a Frente 1). Farm tem presença digital crescente no Brasil e EUA — busca por "Farm Rio" + categorias de produto pode ser um sinal. Metodologia: SSA denoising + NNAR (código disponível em R). Custo: zero (dado público). Risco: volume de busca ainda baixo para categorias específicas.

2. **NLP em reviews de primeira semana pós-lançamento** → early warning de atributo antes de decisão de reposição. Pipeline arXiv 2405.04692 é replicável: sentiment VADER + LDA topic modeling. Útil mesmo sem validação preditiva formal — estrutura o feedback não-estruturado que já existe.

3. **NPS de mercado amplo** (não só de cliente recorrente) como proxy de intenção de compra de nova coleção. Baehre et al. sugere coletar NPS de amostra que inclui não-clientes antes do lançamento — mais preditivode vendas que NPS de cliente fiel.

4. **Taxa de devolução por atributo** como sinal de ajuste de buying entre temporadas. Modelo GNN é overkill para o dataset provável da Farm — LightGBM por (atributo × cluster de cliente) provavelmente atinge 90% do ganho.

**Onde Farm pode ser pioneira:**
- Integração wishlist DTC → profundidade de buying: se Farm capturar wishlist/favoritos no e-commerce pré-lançamento por drop, pode construir o primeiro pipeline público de "wishlist-to-buy-depth" em moda DTC premium.
- Conjoint digital pré-temporada: micro-pesquisa com amostra de cliente (não painel externo) para validar 2-3 opções de print/cor/silhueta antes do buy final.
