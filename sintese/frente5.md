# Frente 5 — CRM-Driven Assortment

## Síntese executiva

A literatura de Frente 5 divide-se em dois corpos que raramente se tocam: (1) **customer analytics / segmentação**, que tem metodologia sólida (RFM, CLV, Markov chains, latent class models) mas opera no nível do cliente sem descer ao produto; e (2) **assortment planning / personalization**, que tenta conectar dados de cliente a decisões de sortimento mas geralmente é descritivo (casos de uso, plataformas) ou opera em escala de e-commerce gigante (ASOS, Amazon) não diretamente replicável em marca premium de tamanho médio.

O gap central: não existe paper peer-reviewed que feche o loop entre segmentação de cliente CRM → decisão de profundidade de buying por SKU. ASOS (Harvard case study) é o caso mais próximo, mas trata personalização de recomendação — não de buying. O DiVA Halmstad traz segmentação com Markov chains em dados reais de fashion retail, mas sem produto-nível.

A evidência mais acionável para Farm: (1) segmentação por recência + Markov chain para prever qual cohort vai crescer (DiVA/Halmstad); (2) modelo de latent class CLV (Morisada et al.) identificando que mobile-first + brand-conscious = segmento de mais alto valor; (3) Buy It Again (Amazon Science) como framework probabilístico para profundidade de reposição em básicos.

---

## Findings por sub-pergunta

### Como usar histórico de compra CRM para informar decisão de buying?

- **Segmentação RFM + Markov chains (DiVA Halmstad 2020)**: dataset real de 5,77 M transações / 1,02 M clientes em fashion retail, 14 meses. 5 segmentos baseados em recência. Markov chain prevê migração entre segmentos e receita esperada por cohort nos próximos 6 e 12 meses. Aplicação direta a buying: cohort "Highly Active" (recência 26,7 dias, frequência 175,75) define referência de demanda para produtos que devem receber profundidade maior. Segmento crescendo → comprar mais fundo. Segmento em queda → comprar raso. Limitação: sem produto-nível, sem atributo. ([DiVA Halmstad](https://hb.diva-portal.org/smash/get/diva2:1393433/FULLTEXT01.pdf))
- **Latent class CLV + tier programs (Morisada, Miwa & Dahana 2019, Electronic Commerce Research)**: dataset fashion japonês online, multi-cohort. Modelo conjunto de frequência de compra, duração de cliente e valor de compra → CLV por segmento. Preditores de segmento mais valioso: **fashion innovativeness** (β>0, signif.), **brand consciousness** (β>0, signif.), **mobile device usage** (β>0, signif.), **shop loyalty** (β>0, signif.); need for uniqueness e relationship duration: não significativos. Implicação: sinal de CRM de cliente fashion-forward + mobile + brand-loyal → profundidade de buying mais defensável. ([Elsevier ECRA 2019](https://www.sciencedirect.com/science/article/abs/pii/S1567422318300887))
- **ASOS ML preference profiling (Harvard DIT case 2022)**: 26,4 M clientes, 100 K SKUs ativos, 5.000 SKUs novos/semana. Profile Builder: collaborative filtering → projeção em 36 clusters de produto → 1 representante por cluster mostrado ao cliente para elicitar preferência com ganho máximo de informação. Resultado: crescimento de 329% de lucro antes de impostos e +19% de vendas globais no período de deployment (2020 — contexto e-commerce boom). Time-to-market de novo modelo: 6 meses → 6 semanas. Limitação: estudo de caso estudantil, sem experimento controlado, sem isolação causal. ([Harvard DIT 2022](https://d3.harvard.edu/platform-digit/submission/asos-optimizing-customer-preference-using-machine-learning/))

### Modelos preditivos de comportamento de recompra/estilo

- **Buy It Again (Bhagat et al., Amazon KDD 2018)**: problema — prever quais produtos um cliente comprará de novo e quando. Modelos comparados: NBD (Negative Binomial), Poisson-Gamma, **Log-Normal** (melhor — inter-purchase time segue distribuição log-normal em produtos consumíveis). Resultado: **>7% aumento de CTR** em páginas de recomendação personalizada. Aplicação a moda: framework diretamente aplicável a básicos/replenishment (t-shirts, meias, essentials). Não aplicável a moda sazonal/trend — cliente abandona SKU mesmo tendo comprado antes. ([Amazon Science 2018](https://www.amazon.science/publications/buy-it-again-modeling-repeat-purchase-recommendations))
- **ResNet50-GCN para preferência de moda (Dinh & Vu 2025, ACR Journal)**: ResNet50 extrai features visuais (2048→512d) + GCN de 5 camadas modela dependências relacionais entre produtos (label-based + similarity-based edges, threshold 0.75). Top-1 accuracy 88.96% vs. ResNet50 baseline 65.90% (+23 pp). Aplicação: substituir nodes do grafo por vetores de preferência de cliente → detectar quais clusters de atributo visual têm demanda relacional (produtos que se compram juntos, complementaridade). ([ACR Journal 2025](https://acr-journal.com/article/an-integrated-ai-model-for-analyzing-consumer-fashion-preferences-implications-for-marketing-and-consumer-behavior-1628/))

### Como usar sinais CRM para validar tendência pré-temporada?

- **EDITED — trend validation com dados de sell-out**: fonte de referência de mercado. Distingue trend identification (detectar sinal cedo) de trend validation (confirmar com dados de sell-through reais, não só social). Ferramenta comercial, sem metodologia pública. Relevante como benchmark de prática de mercado.
- **WGSN TrendCurve AI**: plataforma que combina social, retail, runway → projeta trajetória de trend por item/silhueta/cor. Claim: >90% accuracy. Não verificável independentemente. Assortment Builder + Opportunity Calculator — white-space por segmento de mercado. ([WGSN 2024](https://www.wgsn.com/en/blog/future-assortment-planning-ai-predictive-analytics))
- **CRM + trend validation**: nenhum paper fechar o loop entre CRM (o que seus clientes específicos compram) e trend validation. Plataformas como WGSN operam em nível de mercado agregado, não de base de clientes específica de uma marca.

### Que métricas de cliente devem guiar a profundidade de buying?

Com base na literatura combinada:

| Métrica CRM | Papel na decisão de buying | Fonte |
|---|---|---|
| Recência média do segmento-alvo | Profundidade proporcional ao engajamento corrente | DiVA Halmstad |
| CLV por tier | Investimento de buying concentrado em itens preferidos por tier de alto CLV | Morisada et al. |
| Fashion innovativeness score | Sinal de early adopter — compra mais fundo para itens de trend | Morisada et al. |
| Mobile + brand loyalty | Correlato de alto CLV — cliente digital-first + fiel = profundidade defensável | Morisada et al. |
| Inter-purchase interval (Log-Normal) | Profundidade de reposição em básicos — modelo probabilístico by SKU | Amazon Buy It Again |
| Taxa de wishlist/favoritos | Demanda específica por SKU pré-lançamento — sem paper, mas prática DTC | — |
| Taxa de devolução por atributo | Sinal negativo — reduzir compra de combinações com alta devolução histórica | Ma & Wang 2024 |

---

## Tabela comparativa de abordagens

| Técnica | Autor / Org | Ano | Input | Output para buying | Tier |
|---|---|---|---|---|---|
| RFM + Markov chain | DiVA Halmstad | 2020 | Histórico transacional | Receita prevista por segmento 6/12m | 1 |
| Latent class CLV | Morisada et al. (ECRA) | 2019 | Transações + survey | Tiers de CLV + preditores de segmento | 1 |
| Profile Builder + 36 clusters | ASOS / Harvard | 2022 | Collaborative filtering | Preferências por cluster de produto | 1/case |
| Buy It Again (Log-Normal) | Amazon Science (KDD) | 2018 | Inter-purchase intervals | Probabilidade de recompra por SKU | 1 |
| ResNet50-GCN | Dinh & Vu (ACR) | 2025 | Imagens + grafo relacional | Clusters de preferência visual | 1 |
| TrendCurve AI + Assortment Builder | WGSN | 2024 | Multi-source (propietário) | White-space + SKU mix sugerido | 2/vendor |

---

## Fontes Tier 1 priorizadas

1. Bhagat et al. — *"Buy It Again: Modeling Repeat Purchase Recommendations"* — [Amazon Science / KDD 2018](https://www.amazon.science/publications/buy-it-again-modeling-repeat-purchase-recommendations)
2. Morisada, Miwa & Dahana — *"Identifying Valuable Customer Segments in Online Fashion Markets"* — [Electronic Commerce Research and Applications 2019](https://www.sciencedirect.com/science/article/abs/pii/S1567422318300887)
3. DiVA Halmstad — *"Customer Analytics in Fashion Retail Industry"* — [ICDS 2019 / Halmstad](https://hb.diva-portal.org/smash/get/diva2:1393433/FULLTEXT01.pdf)
4. Harvard DIT — *"ASOS: Optimizing Customer Preference Using Machine Learning"* — [Harvard 2022](https://d3.harvard.edu/platform-digit/submission/asos-optimizing-customer-preference-using-machine-learning/)
5. Dinh & Vu — *"An Integrated AI Model for Analyzing Consumer Fashion Preferences"* — [ACR Journal 2025](https://acr-journal.com/article/an-integrated-ai-model-for-analyzing-consumer-fashion-preferences-implications-for-marketing-and-consumer-behavior-1628/)

---

## Gaps onde a evidência é fraca ou inexistente

1. **Segmentação CRM → profundidade de buying por SKU**: o loop está aberto. DiVA Halmstad prediz receita por segmento mas não por produto. Nenhum paper mapeia "cohort X prefere atributo Y → buying mais fundo em SKU com atributo Y".
2. **CLV → assortment depth em fashion premium**: Morisada et al. identifica preditores de alto CLV mas não conecta isso a buying. ASOS conecta preferência a recomendação de produto existente — não a buying de produto novo.
3. **Modelo de recompra em moda sazonal**: Buy It Again funciona para básicos/consumíveis. Moda sazonal com trend alta (= Farm) tem padrão de abandono mesmo para cliente fiel ao estilo — nenhum paper modela "mesmo cliente, produto similar mas diferente".
4. **Integração CRM + cold start**: o cliente tem histórico de preferência de atributo mas o produto não tem histórico de venda. Nenhum paper combina segmentação CRM com Locational Choice Model ou Fisher & Vaidyanathan para informar buying de produto novo.
5. **Validação do claim WGSN 90% accuracy**: número relevante mas não verificável — gap para pesquisa independente.

---

## Aplicação ao caso Farm

**O que tem evidência para implementar:**

1. **Segmentação por recência + Markov chain em CRM** (DiVA Halmstad). Pipeline: (a) classificar clientes em 5 segmentos por recência; (b) calcular matriz de transição semestral; (c) projetar receita por segmento em 6 meses; (d) usar projeção como índice de profundidade de buying por categoria. Se "Highly Active" crescendo → comprar mais fundo na categoria que esse segmento prefere.

2. **Identificar preditores de alto CLV** (Morisada et al.) no CRM da Farm: mobile-first + brand-loyal + fashion-forward. Esses clientes definem a "vanguarda" da coleção — buying de peças de trend deve ser calibrado por tamanho desse segmento (não pelo histórico de venda de produtos similares).

3. **Log-Normal inter-purchase model para básicos** (Buy It Again). Farm tem básicos (t-shirts, macacões, peças core) onde recompra é previsível. Pipeline: (a) extrair inter-purchase intervals do CRM por categoria básica; (b) ajustar Log-Normal por cliente; (c) gerar probabilidade de recompra nos próximos 90/180 dias → informa profundidade de buying de reposição.

4. **Cluster de 36 preferências estilo ASOS** adaptado a Farm: Farm tem ~36 "mundos estéticos" no catálogo (praia, festa, trabalho, casual, etc.). Collaborative filtering sobre histórico de compra → projeção em clusters → tamanho de cada cluster na base ativa → profundidade de buying por mundo estético.

**Onde Farm pode ser pioneira:**
- **Loop fechado CRM → buying**: combinar Markov chain de segmento (DiVA) com Locational Choice Model de atributo (Fisher & Vaidyanathan) — o primeiro prediz o tamanho de cada cohort; o segundo prediz quanto de demanda um novo SKU com dado atributo vai capturar dentro de cada cohort. Essa combinação não está publicada.
- **Fashion innovativeness score derivado de CRM sem survey**: Morisada et al. usa survey para medir fashion innovativeness. Farm pode inferir esse score de comportamento (compra na primeira semana do drop, alta proporção de peças de trend vs. básicos, alta recência pós-lançamento) — sem custo de survey.
