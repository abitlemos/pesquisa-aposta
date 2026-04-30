# Frente 1 — Cold Start de Coleção e Canibalização Cross-SKU

## Síntese executiva

O problema de buying em moda é cold start absoluto: produtos que nunca foram vendidos precisam ter demanda estimada antes de qualquer observação de venda. A literatura relevante divide-se em dois corpos que raramente conversam entre si: (1) **Operations Research / choice models**, que trata canibalização e substituição cross-SKU com rigor teórico mas geralmente assume algum histórico de produtos similares; (2) **ML/DL**, que trata cold start via transferência multimodal (visual, texto, séries de tendência) mas quase sempre modela SKUs como independentes — ignorando que produtos co-lançados competem pela mesma cesta de cliente.

A evidência mais sólida para o problema da Farm combina os dois corpos: **estimação de demanda pré-lançamento via similaridade visual/atributos** (Fisher & Vaidyanathan, GTM-Transformer, Springer DSAA) com **modelagem de substituição intra-coleção** (Locational Choice, Nested MNL, DAC de Cohen, Amazon GNN). Nenhum paper público integra os dois de forma end-to-end para lançamentos simultâneos — essa é a lacuna central.

Counter-evidence relevante: o único paper ML que modela substituição explicitamente (Amazon GNN) é vendor-only sem peer review; os modelos OR canônicos de substituição não usam sinal visual; e a visão de conjunto da Zalando (1,6 M artigos) confirma que erros são dominados pela cauda esparsa que nenhum modelo corrente trata bem.

---

## Findings por sub-pergunta

### Como estimar demanda de produto sem qualquer histórico de venda?

- **GTM-Transformer (Skenderi et al. 2024)**: opera 100% pré-launch. Inputs: imagem + metadados (categoria, cor, tecido) + Google Trends 52 semanas por query derivada de categoria/cor. WAPE 55,2% em horizonte de 6 semanas para 5.577 SKUs novos (VISUELLE / Nunalie, fast-fashion italiana). Lift documentado: −1,5 p.p. WAPE vs. melhor baseline sem GT; erro de inventário inicial US$ 3,24 M vs. US$ 3,92 M do baseline da empresa sobre US$ 12 M de mercado (~17% de redução). ([Skenderi 2024](https://arxiv.org/abs/2109.09824))
- **Springer DSAA 2025**: visual similarity clustering — ResNet-50 + autoencoder + K-Means; SKU novo mapeado ao centroide histórico mais próximo via cosine similarity; EM corrige censura de stockout na transferência de demanda. Lift quantitativo não recuperado (paywall). ([Springer 2025](https://link.springer.com/article/10.1007/s41060-025-00888-8))
- **Fisher & Vaidyanathan 2014 (Locational Choice Model)**: demanda de SKU novo estimada pela sua posição no espaço de atributos — sem nenhuma venda prévia do próprio item, usando apenas features observáveis (cor, material, silhueta). Modelo EM para estimação de demanda latente (censura por stockout). ([Fisher & Vaidyanathan, *Mgmt Sci* 2014](https://faculty.wharton.upenn.edu/wp-content/uploads/2012/07/Demand-estimation---assortment-optimization.pdf))
- **FashionCLIP 2.0 (Chia et al. 2022, Nature)**: representação joint image-text fine-tuned em 800 K pares de moda (Farfetch). Weighted macro F1 zero-shot 0,83 (FMNIST) vs. 0,73 CLIP genérico (+8 p.p.). Não é forecaster — é backbone para downstream de cold start por similaridade. ([Chia 2022](https://www.nature.com/articles/s41598-022-23052-9))

### Como modelar canibalização e substituição entre SKUs co-lançados?

Esta é a sub-pergunta mais sub-servida na literatura ML/DL — quase todos os papers tratam SKUs como independentes. A literatura OR trata isso com rigor mas geralmente em contexto de produtos com algum histórico.

- **Locational Choice Model (Fisher & Vaidyanathan 2014)**: mecanismo mais realista para moda. Demanda de SKU indisponível transfere para o produto disponível **mais similar no espaço de atributos** — não proporcional a todo o sortimento (como no MNL). Dois vestidos florais substituem-se entre si antes de substituir calças jeans. Em coleção com lançamentos simultâneos: o mesmo mecanismo define quanto um novo SKU canibaliza de um vizinho próximo no catálogo histórico.
- **Nested Logit (Gallego & Topaloglu 2014, *Mgmt Sci*)**: extensão do MNL que agrupa produtos similares em "ninhos" — substitutos dentro do mesmo ninho competem mais fortemente entre si (alta correlação de utilidade) do que com produtos de ninhos distintos. Formulação LP para assortment optimization sob restrições. O nested MNL é a ferramenta padrão para modelar canibalização assimétrica: dois vestidos florais no mesmo ninho têm elasticidade cruzada mais alta do que vestido floral vs. blazer. ([Gallego & Topaloglu, *Mgmt Sci* 2014](http://www.columbia.edu/~wm2428/lec5.pdf))
- **DAC (Cohen, Zhang, Jiao 2022, *Operations Research*)**: agrupa SKUs por similaridade dos *coeficientes de demanda estimados* (não apenas features). Para novo SKU: usa coeficientes do cluster mais próximo. Termos de elasticidade cruzada no modelo de demanda capturam quanto um produto rouba demanda de outro no mesmo cluster — modelagem explícita de cross-SKU cannibalization. Aplicável a coleções co-lançadas. ([Cohen et al., *OR* 2022](https://pubsonline.informs.org/doi/10.1287/opre.2022.2301))
- **Amazon Spatio-Temporal GNN (Gandhi 2021)**: grafo bipartido produto-seller com **substitute edges** (binary substitutability) entre produtos. +25% accuracy em cold-start (<3 meses histórico); +30% em multi-seller. É o único paper ML/DL que modela substituição/complementaridade explicitamente via estrutura de grafo, aprendendo representações conjuntas de produtos que se substituem. Limitação crítica: [VENDOR] Amazon Science blog sem peer review, dados proprietários não replicáveis. ([Amazon Science 2021](https://www.amazon.science/blog/data-on-correlated-products-and-sellers-helps-improve-demand-forecasting))
- **Caro & Gallien 2007 (*Mgmt Sci*)**: otimização dinâmica de sortimento (MDP) com aprendizado Bayesiano de demanda — fundação teórica do problema de sortimento sequencial em fast fashion. Motivado explicitamente pela Zara: decisão de quais produtos manter é variável de controle, atualizada à medida que demanda é observada. Paper fundacional para o problema, mas não trata cold start pré-lançamento (assume observações desde o início da temporada).

### Que evidência existe para forecasting em nível de portfólio/coleção (não SKU isolado)?

Esta sub-pergunta tem menos literatura direta do que cold start por SKU individual.

- **Farias, Shah et al. — Hyperlocal MIT (~2017–2019)**: modelo de escolha não-paramétrico que quantifica quanto um produto novo canibaliza o sortimento existente. Framework LP para otimização com restrições de orçamento. Implementado em varejista de moda real nos EUA. O insight-chave: a demanda de um produto novo não é aditiva — ela é parcialmente demanda transferida de outros SKUs no sortimento.
- **Zalando Transformer (Kunz et al. 2023)**: nota explicitamente que o modelo trata artigos como independentes e que isso é uma limitação — ignora substituição/complementaridade. Em 1,6 M artigos, erro é dominado por cauda esparsa não tratada. ([Kunz 2023](https://arxiv.org/abs/2305.14406))
- **Stitch Fix Algorithms Tour**: pipeline end-to-end que usa preferências históricas de clientes por atributos (cor, material, silhueta) + projeções de volume para determinar profundidade de compra por SKU novo antes de qualquer venda. Simula demanda prospectiva para identificar "white spaces" no sortimento — mecanismo de cold start por posicionamento no espaço de preferências. Eng blog, sem peer review. ([Stitch Fix Algorithms Tour](https://algorithms-tour.stitchfix.com/))

### Que sinais pré-lançamento têm valor preditivo documentado?

| Sinal | Paper | Poder preditivo documentado |
|---|---|---|
| Imagem (ResNet-50 / ResNet-152) | GTM-T, MTFT, Springer 2025 | Parte do ganho multimodal — ablação GTM-T não isola por modalidade |
| Texto (BERT/DistilBERT) | GTM-T, MTFT | Idem — contribuição isolada não reportada |
| Google Trends 52 semanas pré-launch | GTM-T | **+1,5 p.p. WAPE** quando incluído vs. sem GT (ablação) |
| Atributos estruturados (cor, tecido, fit) | Fisher/Vaidyanathan, ITU 2025, Zalando | Base de estimação de demanda em todos os modelos OR |
| Embedding fashion-tuned (FashionCLIP 2.0) | Chia 2022 | +8 p.p. F1 zero-shot vs. CLIP genérico; não testado em forecast direto |
| Grafo de substitutos cross-SKU | Amazon GNN | +25% cold-start — mas [VENDOR] |
| Preferências históricas de clientes por atributo | Stitch Fix | Pipeline operacional — sem lift quantificado academicamente |

---

## Tabela comparativa de abordagens

| Técnica | Autor / Empresa | Ano | Inputs | Trata canibalização? | Métrica | Lift vs. baseline |
|---|---|---|---|---|---|---|
| GTM-Transformer | Skenderi et al. (Verona) | 2024 | imagem + metadados + GT 52w | Não | WAPE 55,2% | −1,5 p.p. WAPE; −17% erro inventário US$ |
| Locational Choice Model | Fisher & Vaidyanathan (Wharton) | 2014 | atributos de produto + histórico | **Sim** (transferência ao mais similar) | Receita | Lift positivo em implementação real |
| Nested Logit + LP | Gallego & Topaloglu (Columbia) | 2014 | parâmetros logit por produto/ninho | **Sim** (assimétrica intra-ninho) | Receita esperada | Paper teórico |
| DAC | Cohen, Zhang, Jiao (McGill/NYU) | 2022 | histórico + features | **Sim** (elasticidade cruzada intra-cluster) | RMSE demanda | Melhora em itens esparsos |
| Spatio-Temporal GNN | Amazon Science | 2021 | grafo produto-seller + substitute edges | **Sim** (explicit substitute edges) | Accuracy | +25% cold-start [VENDOR] |
| Visual similarity + EM | Springer DSAA | 2025 | imagem + atributos + histórico censurado | Indireto (via cluster visual) | n.r. | n.r. (paywall) |
| Zalando Transformer | Kunz et al. (Zalando) | 2023 | brand + commodity + stock + price | **Não** (artigos independentes) | Demand Error 0,449 | −8,2% vs. LightGBM |
| Dynamic Assortment | Caro & Gallien (Zara) | 2007 | observações sequenciais de demanda | Parcial (MNL) | Receita | Referência canônica; números n.r. |
| Hyperlocal nonparametric | Farias, Shah et al. (MIT) | ~2019 | transações com ID cliente | **Sim** (queda de demanda existente ao entrada novo) | Receita | Lift positivo em implementação real |
| Multimodal TFT | Sukel et al. (UvA + Picnic) | 2023 | imagem + texto + tabular + geo | Não | RMSE 7,74 | −6,6% vs. tabular |

---

## Fontes priorizadas (Tier 1)

**Literatura OR — Assortment + Substituição (nova para este rewrite):**
1. Fisher & Vaidyanathan — *"An Algorithm and Demand Estimation Procedure for Retail Assortment Optimization"* — [Mgmt Sci 2014](https://faculty.wharton.upenn.edu/wp-content/uploads/2012/07/Demand-estimation---assortment-optimization.pdf)
2. Gallego & Topaloglu — *"Constrained Assortment Optimization for the Nested Logit Model"* — [Mgmt Sci 2014](http://www.columbia.edu/~wm2428/lec5.pdf)
3. Cohen, Zhang, Jiao — *"Data Aggregation and Demand Prediction"* — [OR 2022](https://pubsonline.informs.org/doi/10.1287/opre.2022.2301)
4. Caro & Gallien — *"Dynamic Assortment with Demand Learning"* — [Mgmt Sci 2007](https://people.orie.cornell.edu/huseyin/publications/incremental_assort.pdf)
5. Farias, Shah et al. — *"Building Optimized and Hyperlocal Product Assortments"* — [MIT](http://web.mit.edu/vivekf/www/papers/hyperlocal.pdf)

**Literatura ML/DL — Pré-launch e Cold Start:**
6. Skenderi et al. — *"Well Googled is Half Done"* (GTM-Transformer) — [arXiv 2024](https://arxiv.org/abs/2109.09824)
7. Chia et al. — *"Contrastive language-vision learning"* (FashionCLIP) — [Nature 2022](https://www.nature.com/articles/s41598-022-23052-9)
8. Springer DSAA — *"Deep learning for new fashion product demand prediction"* — [Springer 2025](https://link.springer.com/article/10.1007/s41060-025-00888-8)

**Literatura ML/DL — Substituição e Cross-Product:**
9. Amazon Science — *"Data on correlated products and sellers helps improve demand forecasting"* (GNN) — [Amazon 2021](https://www.amazon.science/blog/data-on-correlated-products-and-sellers-helps-improve-demand-forecasting) [VENDOR]

**Counter-evidence:**
10. Chen et al. — *"A Closer Look at Transformers for TS"* — [ICML 2025](https://openreview.net/forum?id=kHEVCfES4Q)
11. Kunz et al. — *"Deep Learning based Forecasting (Zalando)"* — [arXiv 2023](https://arxiv.org/abs/2305.14406)

---

## Gaps onde a evidência é fraca ou inexistente

1. **Integração pré-launch + canibalização em um único modelo**: nenhum paper une sinal pré-lançamento (visual, GT, atributos) com modelagem de substituição cross-SKU para o cenário de lançamento simultâneo. GTM-T ignora substituição; OR ignora sinal visual e temporal.
2. **Cold start de coleção simultânea**: a literatura OR de assortment assume que pelo menos alguns produtos têm histórico observado. O cenário de drop onde todos os SKUs são novos ao mesmo tempo (caso Farm) tem cobertura muito mais escassa.
3. **Catálogos print-heavy**: VISUELLE/M5/Picnic têm diversidade visual menor que 700 prints autorais/ano. Nenhum dataset público captura a dimensão print como feature determinante de demanda.
4. **Elasticidade cruzada entre SKUs com atributos visuais**: Cohen DAC captura cross-SKU em espaço de coeficientes de demanda, mas não conecta isso a features visuais (estampa, textura). A Farm precisaria construir esse mapeamento internamente.
5. **Vendor lock na única evidência ML de substituição**: Amazon GNN é o único paper ML com substitute edges explícitas — e é blog proprietário sem replicação independente. Todos os outros modelos ML tratam SKUs como independentes.

---

## Aplicação ao caso Farm

**O problema central**: em cada drop, o comprador decide quais SKUs e em que profundidade comprar — antes de qualquer venda. Os SKUs do drop competem entre si pela mesma cesta de cliente. A estimativa de demanda de um vestido floral precisa descontar quanto ele vai canibalizar de outro vestido floral no mesmo drop.

**O que a literatura suporta com evidência verificável:**

1. **Estimação de demanda pré-launch por posição no espaço de atributos (Fisher & Vaidyanathan style)**. Pipeline: (a) estimar demanda histórica latente corrigindo censura por stockout (EM); (b) aprender coeficientes de demanda por atributo (cor, tecido, silhueta, estampa-cluster); (c) para novo SKU, usar posição no espaço de atributos para projetar demanda esperada. Não requer histórico do produto, só do espaço de atributos.

2. **Sinal pré-launch multimodal (GTM-Transformer style)**. Inputs já disponíveis na Farm: imagem (pipeline CV interno), Google Trends BR + EUA por categoria/cor, metadados estruturados. Lift documentado de ~17% no erro de inventário inicial vs. baseline empresa (VISUELLE/Nunalie como proxy). Pode ser used standalone como score pré-launch ou como feature para o modelo de substituição.

3. **Estrutura de substituição via agrupamento (Cohen DAC + nested logit)**. Agrupa SKUs do drop por similaridade de coeficientes de demanda (estimados a partir de histórico de coleções passadas) e define elasticidades cruzadas intra-grupo. Vestidos florais leves de verão no mesmo grupo têm alta elasticidade cruzada — adicionar um terceiro aumenta penetração no segmento mas canibaliza os dois anteriores. Permite simular: "se comprar 3 vestidos florais nesse drop, qual profundidade máxima por SKU antes de canibalização dominar?"

4. **Grafo de substitutos via embedding visual (estilo Amazon GNN)**. Usar FashionCLIP/CLIP como backbone para construir grafo de substitutos no catálogo histórico (produtos com embedding próximo se substituem); treinar GNN sobre esse grafo para aprender representações joint. Lift Amazon: +25% cold-start. Limitação: sem replicação independente.

**Cuidados explícitos:**

- Não confundir o problema de *alocação de estoque por loja* (Caro & Gallien 2010, Zalando FAST) com o de *decisão de compra* (Frente 1). A Farm está upstream — a canibalização de interesse é entre SKUs do portfólio de compra, não entre lojas.
- Transformer multimodal puro sem componente de substituição resolve metade do problema — estima demanda "em vácuo" mas não quantifica quanto um SKU corrói outro no mesmo drop.
- MNL puro tem IIA: um novo vestido florido canibaliza proporcionalmente todo o catálogo, inclusive calças jeans — irrealista. Nested logit ou Locational Choice são mais defensáveis para moda.
- Counter-evidence de Chen et al. (ICML 2025): com 4.500 styles/ano, dataset pode estar abaixo do threshold de Zalando (1,6 M artigos) para ganho consistente de transformer.
