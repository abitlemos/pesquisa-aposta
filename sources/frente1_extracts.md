# Frente 1 — Extracts: Next-Gen Best-Seller Forecasting (beyond XGBoost + 30d velocity)

Fonte por fonte, em ordem de prioridade. Tier: 1 = peer-reviewed/eng blog; 2 = quality journalism/case; 3 = vendor/consultancy. Termos técnicos em inglês (WAPE, MAE, etc.) preservados.

---

## 1. GTM-Transformer / "Well Googled is Half Done" (Skenderi et al.)

- **Title + autores + ano:** "Well Googled is Half Done: Multimodal Forecasting of New Fashion Product Sales with Image-based Google Trends" — Skenderi, Joppi, Denitto, Cristani — submitted 2021, published *Journal of Forecasting* (Wiley) 2024.
- **Tier:** 1 (peer-reviewed).
- **Problem formulation:** Regressão de série temporal de vendas semanais (12 semanas) para produtos de moda **novos, sem histórico** (cold-start puro).
- **Inputs/features:**
  - Imagem RGB do produto (256–1193 px).
  - Metadados textuais: categoria (27 classes), cor (10), tecido (58).
  - Release date (dia/semana/mês/ano).
  - **Google Trends** — séries de 52 semanas para queries derivadas de categoria/cor/tecido (sinal pré-launch).
- **Architecture/method:** Encoder-decoder Transformer não-autoregressivo. Image encoder = ResNet-50 pré-treinada na ImageNet + FC. Text encoder = BERT pré-treinada + média de embeddings + FC. Temporal encoder = MLP. Fusion = MLP concatenando todas as modalidades em embedding D-dimensional. GT encoder = Transformer self-attention com block-diagonal masking. Decoder: cross-attention (multimodal embedding como query; GT encoding como key/value) + FC predizendo horizonte de 12 semanas.
- **Dataset/scale:** **VISUELLE** — 5.577 produtos da Nunalie (fast-fashion italiana), ~45 M sales records em 100 lojas, 2016–2019. Público.
- **Evaluation metric + número:** WAPE = **55.2%** (6 semanas, GT=52w). MAE = 30.2 unidades. Tracking signal = 0.41. ERP = 0.33.
- **Lift:** **−1.5 p.p. WAPE** vs. melhor SOTA sem GT (X-Att-RNN+G: 59.0%); ablation: remover Google Trends sobe WAPE de 55.2 → 56.7%. No "first-order problem" (estoque inicial pré-temporada): erro de inventário **US$ 3.24 M vs. US$ 3.92 M** do baseline da empresa (60%) em ~US$ 12 M de mercado.
- **Limitations (autores):** Apenas produtos lançados em temporada ativa; degrada além de 6 semanas (intervenções da empresa: restocks, descontos); trade-off sparsity-specificity em queries do GT; 34% das séries são não-estacionárias e foram excluídas da análise de correlação.
- **Bias flag:** Nenhum — peer-reviewed, dataset público.
- **URL:** https://arxiv.org/abs/2109.09824 ; https://arxiv.org/html/2109.09824v6

---

## 2. Comparative Analysis of Modern ML Models for Retail Sales Forecasting (Hobor et al.)

- **Title + autores + ano:** "Comparative Analysis of Modern Machine Learning Models for Retail Sales Forecasting" — Hobor, Brcic, Polutnik, Kapetanovic — arXiv 2506.05941, 2025/26.
- **Tier:** 1 (preprint).
- **Problem formulation:** Regressão de demanda em retail (benchmark M5).
- **Inputs/features:** Séries históricas, sazonalidade, atributos de produto, sinais externos (clima, promoções, feriados).
- **Architecture/method:** Benchmark de boosting (XGBoost, LightGBM, CatBoost) vs. deep learning (N-BEATS, N-HiTS, TFT, PatchTST, ImputeFormer, ModernTCN) vs. clássicos (ETS, ARIMA).
- **Dataset/scale:** Amazon **M5 competition** (Walmart: 30.490 produtos × 10 lojas).
- **Evaluation metric + número:** RMSE/MAE/MAPE + quantile losses; **números específicos não extraídos** (PDF binário não-parseável).
- **Lift:** Tendência citada: NNs modernas começam a superar boosted trees em séries densas; **percentuais não extraídos**.
- **Limitations:** Cold-start de novos SKUs e demanda intermitente são citados como pontos fracos; trade-off custo computacional × ganho marginal.
- **Bias flag:** Nenhum, mas sem números concretos disponibilizados na nossa extração.
- **URL:** https://arxiv.org/abs/2506.05941

---

## 3. Hierarchical Forecasting with Top-Down Alignment (Anderer & Li)

- **Title + autores + ano:** "Hierarchical forecasting with a top-down alignment of independent level forecasts" — Matthias Anderer, Feng Li — *International Journal of Forecasting*, 2022 (arXiv 2103.08250, 2021).
- **Tier:** 1 (peer-reviewed; **2nd place no M5 Accuracy**).
- **Problem formulation:** Forecasting hierárquico com séries intermitentes — reconciliação top-down em vez de bottom-up estrita.
- **Inputs/features:** Séries de venda M5 multi-nível (item × loja × estado × categoria).
- **Architecture/method:** Híbrido — **N-BEATS** (deep learning) para níveis altos com séries contínuas; **LightGBM** para nível baixo intermitente. Alinhamento via tuning de loss multiplier λ minimizando RMSE entre N-BEATS e bottom-up agregado.
- **Dataset/scale:** M5 (Walmart, 30.490 SKUs).
- **Evaluation metric + número:** **WRMSSE** (métrica oficial do M5). Posição final: **2º lugar** no M5 Accuracy.
- **Lift:** Não reportado em p.p. específicos no abstract público; ranking é o sinal principal.
- **Limitations:** Não documentadas no abstract; assume hierarquia bem-definida; sem componente visual/textual.
- **Bias flag:** Nenhum.
- **URL:** https://arxiv.org/abs/2103.08250

---

## 4. Deep Learning based Forecasting (Zalando case study)

- **Title + autores + ano:** "Deep Learning based Forecasting: a case study from the online fashion industry" — Manuel Kunz, Stefan Birr, Mones Raslan, Lei Ma, Zhen Li, Adele Gouttes, Mateusz Koren, Tofigh Naghibi, Johannes Stephan, Mariia Bulycheva, Matthias Grzeschik, Armin Kekić, Michael Narodovitch, Kashif Rasul, Julian Sieber, Tim Januschowski (Zalando) — 2023.
- **Tier:** 1 (eng / industrial paper).
- **Problem formulation:** Regressão de demanda **com elasticidade de preço** (causal); decoder dual-horizon (5 semanas curto prazo + far-future). Foco em pricing/discounting downstream.
- **Inputs/features:**
  - Estáticas globais: brand, commodity group (embeddings).
  - Dinâmicas globais: stock, stock uplift (log).
  - Dinâmicas internacionais: discount (vai direto à camada monotônica).
  - Estáticas internacionais: black price (log, preço de referência).
  - Sales-to-demand translation por imputação probabilística usando dados a nível de tamanho.
- **Architecture/method:** **Transformer encoder-decoder global** (~53 M params, 6 attention layers, 23 heads). Inovações: (a) **dual-horizon decoder** separando near/far future; (b) **monotonic demand layer** via piecewise-linear softplus que força monotonicidade preço×demanda; (c) discount bypassa encoder/decoder e entra direto na camada monotônica para modelagem causal de elasticidade. Treinamento de 45h em 4 GPUs.
- **Dataset/scale:** **1,6 milhão de artigos**, 25 mercados europeus, >6.500 marcas, >50 M clientes ativos. Distribuição heavy-tailed.
- **Evaluation metric + número:** Demand Error (ℓ₂ ponderado por preço). **0.449** (Transformer) vs. **0.489** LightGBM vs. **0.593** DeepAR vs. **0.603** Naive. Demand Bias Transformer: **−0.047** vs. LightGBM **+0.296**. RMSE 9.59 vs. 9.74 (LGBM) vs. 12.44 (DeepAR).
- **Lift:** **~8% redução de erro vs. LightGBM**, viés bem menor. Mostram **scaling laws** — performance cresce continuamente com tamanho do training set (não plateau como em datasets públicos).
- **Limitations:** (a) point forecast sem saída probabilística; (b) confounding de preço×demanda apesar do framing causal; (c) erro dominado por longa cauda esparsa não tratada adequadamente; (d) modelo trata artigos como independentes — ignora substituição/complementaridade; (e) intermitência poderia ser modelada com renewal processes (deixado para futuro); (f) lacuna ao ligar accuracy ↔ decisões de pricing downstream.
- **Bias flag:** Industrial paper de Zalando — risco baixo de viés (publicação acadêmica com método, ablation, baselines fortes).
- **URL:** https://arxiv.org/abs/2305.14406

---

## 5. Deep Learning para Cold-Start em Moda com Visual Similarity (Springer DSAA)

- **Title + autores + ano:** "Deep learning for new fashion product demand prediction: integrating visual similarity and demand correction in cold-start scenarios" — *International Journal of Data Science and Analytics*, Springer, 2025.
- **Tier:** 1 (peer-reviewed).
- **Problem formulation:** Regressão de demanda para SKUs novos com correção de censoring por stockout (latente real vs. observada).
- **Inputs/features:** Imagens de alta resolução + metadados estruturados (categoria, tecido, preço) + sales/inventory records censurados.
- **Architecture/method:** Dois pipelines integrados — (a) **EM (Expectation–Maximization)** ajusta sales records estimando demanda latente verdadeira sob censura; (b) **ResNet-50 modificada + autoencoder** comprime embeddings visuais; **K-Means** sobre embeddings normalizados particiona espaço latente em k clusters (k via silhouette). Cada produto histórico é mapeado ao centroide mais próximo. Para SKU novo: encode → cosine similarity ao centroide → transferência de comportamento/demanda dos pares.
- **Dataset/scale:** Não explicitado na extração disponível.
- **Evaluation metric + número:** **Não reportado** na nossa extração (paywall parcial); paper se compara a outros estudos de 2025.
- **Lift:** **Não reportado** explicitamente em p.p.
- **Limitations:** Não enumeradas no excerpto; depende de catálogo histórico denso o suficiente para clustering útil.
- **Bias flag:** Peer-reviewed, mas números concretos ficaram atrás de paywall.
- **URL:** https://link.springer.com/article/10.1007/s41060-025-00888-8 (acesso retornou 303; conteúdo via WebSearch + ResearchGate)

---

## 6. Contrastive Language and Vision Learning of General Fashion Concepts (FashionCLIP)

- **Title + autores + ano:** "Contrastive language and vision learning of general fashion concepts" — Chia, Attanasio, Bianchi et al. — *Nature Scientific Reports* 12:18958, 2022. arXiv 2204.03972.
- **Tier:** 1 (peer-reviewed).
- **Problem formulation:** **Não é forecasting de demanda** — é representation learning. Treinou um CLIP-like fine-tuned em moda. Relevante porque produz embeddings prontos para usar como input de modelos downstream de cold-start, ranking ou clustering de SKUs novos.
- **Inputs/features:** ~800 K pares (imagem, texto) de produtos de moda do Farfetch.
- **Architecture/method:** CLIP fine-tuned (ViT image encoder + Transformer text encoder; contrastive InfoNCE loss).
- **Dataset/scale:** 800 K produtos para treino; testes zero-shot em FMNIST, KAGL, DEEP.
- **Evaluation metric + número:** Weighted macro F1 zero-shot — **FashionCLIP 0.74 (FMNIST), 0.67 (KAGL)**; vs. OpenAI CLIP 0.66 / 0.63. **FashionCLIP 2.0** (LAION checkpoint): 0.83 / 0.73. Silhouette score em clustering de fashion categories: **0.115** vs. 0.0745 do CLIP padrão.
- **Lift:** ~+8 p.p. F1 zero-shot vs. CLIP genérico; ~55% melhor silhouette score.
- **Limitations:** Não é forecaster — só representa; custo ambiental de treino documentado; depende de qualidade dos pares (image, caption).
- **Bias flag:** Nenhum; código e pesos open-source.
- **URL:** https://www.nature.com/articles/s41598-022-23052-9 (303 direto; conteúdo via WebSearch + arXiv 2204.03972)

---

## 7. Cold-Start Demand Prediction with Meta-Learning on M5 (Li & Ke)

- **Title + autores + ano:** "Cold-Start Demand Prediction for New Products: A Meta-Learning Approach on the M5 Competition Dataset" — Zichao Li, Zong Ke — KDD 2025 / OpenReview.
- **Tier:** 1 (workshop/conference paper).
- **Problem formulation:** Forecasting probabilístico para produtos novos com observação mínima (alvo: 7 dias).
- **Inputs/features:** Time-series M5 + agrupamento por categoria (não detalhado no excerpto).
- **Architecture/method:** **Transformer-TCN + MAML (model-agnostic meta-learning)**, com category-aware task sampling e probabilistic few-shot adaptation; adaptação hierárquica.
- **Dataset/scale:** M5 (30.490 produtos × 10 lojas, 2011–2016); validação adicional em **Favorita** e **Amazon**; deploy em retailer multinacional.
- **Evaluation metric + número:** Coverage de prediction intervals — **96% empirical coverage com largura 0.9** a 95% nominal, vs. Meta-TCN 94% / 1.3 width. **18%** redução de erro via hierarchical adaptation; **32%** redução de erro vs. SOTA. Apenas **7 dias** de observação requeridos.
- **Lift:** **−32% erro vs. SOTA**, **−18% via hierarchical adaptation**. **US$ 2,3 M/ano de economia** no deployment industrial reportado.
- **Limitations:** Não documentadas no excerpto; sinal pré-launch e fusion multimodal **não** abordados (puro time-series).
- **Bias flag:** Conferência menor / workshop; resultado de US$ 2,3 M é self-reported sem auditoria externa.
- **URL:** https://openreview.net/forum?id=n7KIwNy0zp

---

## 8. Spatio-Temporal GNN for Demand Forecasting (Amazon Science)

- **Title + autores + ano:** "Data on correlated products and sellers helps improve demand forecasting" — Ankit Gandhi (Amazon, Senior Applied Scientist) — 2021.
- **Tier:** 1/3 — eng blog de Amazon Science (entre 1 e 3; conteúdo técnico mas não peer-reviewed).
- **Problem formulation:** Regressão de demanda; explora interdependências cross-product e cross-seller via grafo bipartido.
- **Inputs/features:** Product (brand, category, sales, views), Seller (rating, reviews, total orders, views agregados), demand edges (views, orders, stockout binário), substitute edges (binary substitutability).
- **Architecture/method:** **Spatio-temporal GNN** — grafo bipartido produto/seller; encoder-decoder com **TCN ou LSTM** + **GNN** (4 variantes testadas: GCN homogêneo, GraphSAGE, heterogeneous GraphSAGE, heterogeneous GAT).
- **Dataset/scale:** Dados internos Amazon (volume não disclosed).
- **Evaluation metric + número:** **+16% accuracy relativa vs. baseline single-series**.
- **Lift:** **~+30% em multi-seller**; **~+25% em cold-start (<3 meses de histórico)**.
- **Limitations:** Blog não enumera failure modes; dataset proprietário não-replicável.
- **Bias flag:** **[VENDOR]** — Amazon Science blog; números self-reported sem peer review.
- **URL:** https://www.amazon.science/blog/data-on-correlated-products-and-sellers-helps-improve-demand-forecasting

---

## 9. Multimodal Temporal Fusion Transformers (Sukel, Rudinac, Worring — UvA / Picnic)

- **Title + autores + ano:** "Multimodal Temporal Fusion Transformers Are Good Product Demand Forecasters" — Sukel (UvA + Picnic), Rudinac, Worring (UvA) — 2023, IEEE Xplore. arXiv 2307.02578.
- **Tier:** 1 (peer-reviewed IEEE).
- **Problem formulation:** Regressão de demanda probabilística (quantile prediction 0.1–0.9) por (warehouse, produto, janela de entrega).
- **Inputs/features:** Imagens, texto (nome, descrição, ingredientes), histórico de demanda, categoria, sazonalidade, eventos, geografia (warehouse-region graph), clima.
- **Architecture/method:** **Multimodal TFT (MTFT)**. Visual: **ResNet-152** (fine-tuned em demanda) ou **BLIP** → linear → 10-d. Texto: **multilingual DistilBERT** ou BLIP → 10-d. Geo: **Node2Vec** sobre grafo warehouse-region. **Static Covariate Encoders + LSTM** integram tudo no decoder do TFT (Temporal Fusion Transformer). Hierarchical fusion (não early fusion).
- **Dataset/scale:** **Picnic** (online grocery DE/NL/FR) — 38,2 M linhas treino + 5,6 M validação + 10,9 M teste, **2.662 produtos**, dez/2021–dez/2022. (Não é fashion estritamente, mas alta variedade e cold-start similar.)
- **Evaluation metric + número:** RMSE / MSD / MAE. Best (Text-DistilBERT + Geo): RMSE **7.74** vs. baseline tabular **8.29**; MAE **3.35** vs. **3.56**; MSD **−1.06** vs. **−1.30**.
- **Lift:** **−6.6% RMSE, −5.9% MAE** vs. tabular-only. Multimodal supera tabular em quase todas as categorias.
- **Limitations:** (a) Capacidade do modelo importa — redes pequenas (hidden < 240) não capturam complexidade multimodal; (b) viés sistemático de under-forecasting (MSD negativa em todas as variantes); (c) ausência de sinal de promoção no test set; (d) sparsity (nem todo produto-test aparece em treino); (e) ruído em categorias por A/B test.
- **Bias flag:** Industrial-academic; Picnic é coautor mas paper passou peer review IEEE.
- **URL:** https://arxiv.org/abs/2307.02578 ; https://pure.uva.nl/ws/files/195151989/Multimodal_Temporal_Fusion_Transformers_are_Good_Product_Demand_Forecasters.pdf

---

## 10. Zalando FAST Replenishment Algorithm

- **Title + autor/team + ano:** "Zalando Fulfillment Solutions and our FAST Replenishment Algorithm" — Jan Schulz (PO) + Logistics Algorithms team — Zalando Engineering Blog, 2017.
- **Tier:** 1 (eng blog) / 3 conforme rigor.
- **Problem formulation:** Replenishment para parceiros — minimizar lost sales × holding cost. Não é forecasting de best-seller propriamente, é forecasting de demanda operacional curto prazo.
- **Inputs/features:** Histórico de vendas por SKU, inventário, sales channels, cycle-times, padrões por config/marca/categoria.
- **Architecture/method:** Naive moving averages com lookbacks de **7/14/28/42 dias** + simple exponential smoothing + ensemble. Stack: Python, Jupyter, ODBC, EXASOL, PostgreSQL.
- **Dataset/scale:** Não disclosed.
- **Evaluation metric + número:** Benchmarks da indústria citados — agregado 10.4–15% erro; SKU-level **27–37.7% erro**.
- **Lift:** Não reportado em 2017; um follow-up posterior menciona "up to 22.1% GMV uplift" mas não está neste post.
- **Cold start:** Forecasts para artigos novos performam melhor em níveis agregados (config/brand/category).
- **Limitations:** Lifecycle curto (<180 dias, fast fashion 28 dias), volatilidade, impulsividade do consumidor, replenishment não-determinístico do parceiro.
- **Bias flag:** **[VENDOR]** — eng blog de Zalando, sem peer review; números são contexto industrial, não resultados experimentais com baseline.
- **URL:** https://engineering.zalando.com/posts/2017/09/zalando-fulfillment-solutions-and-our-fast-replenishment-algorithm.html

---

## 11. Cold-Start Sales Forecasting in Fashion via Feature-Based Ensembles (Tezcan & Zaim, ITU)

- **Title + autores + ano:** "Cold-Start Sales Forecasting in Fashion via Feature-Based Ensembles" — Enes Tezcan, Abdul Halim Zaim — IEEE conf. publication, 2025.
- **Tier:** 1 (conferência IEEE).
- **Problem formulation:** Classificação de demand classes (low/medium/high via histogram normalization) + regressão para SKUs novos sem histórico.
- **Inputs/features:** **Apenas atributos estruturados de design**: fabric type, fit, neckline, sleeve style. **Sem visual, sem texto livre, sem time-series**.
- **Architecture/method:** **Stacking ensemble** de XGBoost + CatBoost + Random Forest. **Bayesian network** para gerar dados sintéticos de combinações realistas; confidence thresholding para filtragem de candidatos. Estudos comparativos identificam **CNN como melhor em WAPE/MAE** isoladamente, mas o ensemble feature-based é o foco.
- **Dataset/scale:** Não explicitado na extração.
- **Evaluation metric + número:** WAPE e MAE; **números específicos não disponíveis** na extração (paywall parcial).
- **Lift:** Não reportado em p.p.
- **Limitations:** Deliberadamente abandona modalidades visual/comportamental — pode estar deixando lift na mesa segundo evidência multimodal.
- **Bias flag:** Peer-reviewed, mas resultados quantitativos atrás de paywall.
- **URL:** https://research.itu.edu.tr/en/publications/cold-start-sales-forecasting-in-fashion-via-feature-based-ensembl/

---

## 12. Demand Forecasting for Fashion Products: A Systematic Review (Swaminathan & Venkitasubramony)

- **Title + autores + ano:** "Demand forecasting for fashion products: A systematic review" — Kritika Swaminathan, Rakesh Venkitasubramony — *International Journal of Forecasting* 40(1), 2024 (cobre 2013–2023).
- **Tier:** 1 (peer-reviewed survey).
- **Problem formulation:** N/A — meta-análise de 516 artigos.
- **Inputs/features:** N/A.
- **Architecture/method:** Categoriza em (a) qualitativo, (b) statistical, (c) AI/ML, (d) hybrid.
- **Dataset/scale:** 516 artigos analisados.
- **Evaluation metric + número:** Documenta crescimento de 10 artigos/ano (2013) → 110+/ano (2023) usando ML/DL. **Não reporta lift agregado**.
- **Lift:** Não aplicável.
- **Limitations:** Survey aponta que captura de padrões sazonais e preferências unique-to-fashion ainda é desafio aberto; barreiras práticas em supply chain persistem.
- **Bias flag:** Nenhum.
- **URL:** https://www.sciencedirect.com/science/article/abs/pii/S0169207023000134 (403 direto; via repec.org/researchgate)

---

## 13. MIT DSpace — Kharfan, Chan, Firdolas Efendigil

- **Title + autores + ano:** "A Data-Driven Forecasting Approach for Newly Launched Seasonal Products by Leveraging Machine-Learning Approaches" — Kharfan, Chan, Firdolas Efendigil — MIT, 2020.
- **Tier:** 1 (MIT thesis/paper).
- **Problem formulation:** Forecasting cold-start sazonal.
- **Inputs/features:** Não detalhado no abstract acessível.
- **Architecture/method:** ML genérico — algoritmos específicos não revelados na extração.
- **Dataset/scale:** Não disclosed.
- **Evaluation metric + número:** Não reportado na extração.
- **Lift:** Não reportado.
- **Limitations:** N/A na extração.
- **Bias flag:** Conteúdo limitado ao abstract; baixa utilidade prática para esta análise.
- **URL:** https://dspace.mit.edu/handle/1721.1/136919.2

---

## 14. A Closer Look at Transformers for Time Series Forecasting (Chen, Céspedes, Barnaghi — ICML 2025)

- **Title + autores + ano:** "A Closer Look at Transformers for Time Series Forecasting: Understanding Why They Work and Where They Struggle" — Yu Chen, Nathalia Céspedes, Payam Barnaghi — ICML 2025.
- **Tier:** 1 (top conference).
- **Problem formulation:** Counter-evidence — análise de **por que** transformers simples superam complexos em TS.
- **Inputs/features:** TS de finanças, saúde, energia.
- **Architecture/method:** Compara point-wise / patch-wise / variate-wise tokenization; mutual information sintética + validação real (saúde).
- **Dataset/scale:** Benchmarks padrão + dados sintéticos + healthcare.
- **Evaluation metric + número:** Não reporta MAPE/WAPE únicos — paper analítico.
- **Lift:** N/A (paper de análise).
- **Documented limitations / counter-evidence:**
  - **"Intra-variate dependencies are the primary contributors to prediction performance"** — inter-variate (cross-product) tem **impacto menor** em benchmarks padrão.
  - Z-score normalization e skip connections são cruciais; sem isso, transformer falha.
  - Resultados refletem propriedades **estacionárias dos benchmarks** mais que complexidade real — **alerta para over-claim** de superioridade transformer.
- **Bias flag:** Nenhum — paper de counter-evidence saudável.
- **URL:** https://openreview.net/forum?id=kHEVCfES4Q

---

---

## 15. Dynamic Assortment with Demand Learning (Caro & Gallien)

- **Title + autores + ano:** "Dynamic Assortment with Demand Learning for Seasonal Consumer Goods" — Felipe Caro, Jérémie Gallien — *Management Science*, 53(2), pp. 276–292, 2007.
- **Tier:** 1 (peer-reviewed, referência canônica).
- **Problem formulation:** Otimização dinâmica de sortimento ao longo da temporada: quais produtos manter/remover à medida que demanda é observada. Motivado explicitamente pelas trocas frequentes de sortimento da Zara.
- **Inputs/features:** Observações sequenciais de vendas + parâmetros Bayesianos de demanda (prior + update). Não usa imagem.
- **Architecture/method:** Formulação MDP (Markov Decision Process) com aprendizado Bayesiano de demanda. Política gulosa ótima computacionalmente tratável via relaxação de programação dinâmica.
- **Dataset/scale:** Calibrado com dados de rede de lojas Zara; não público.
- **Evaluation metric + número:** Lift de receita vs. política estática; percentuais específicos não recuperáveis na extração.
- **Lift:** Não reportado em p.p. concreto na extração; paper é amplamente citado como referência fundacional para o problema de sortimento dinâmico em fast fashion.
- **Limitations:** Modelo de demanda MNL com IIA (substitutos próximos sub-representados); não trata cold start pré-launch; assume histórico de demanda observável desde o início.
- **Bias flag:** Peer-reviewed, mas dados Zara proprietários.
- **URL:** https://people.orie.cornell.edu/huseyin/publications/incremental_assort.pdf (paper citado como canônico)

---

## 16. Locational Choice Model for Demand Estimation and Assortment Optimization (Fisher & Vaidyanathan)

- **Title + autores + ano:** "An Algorithm and Demand Estimation Procedure for Retail Assortment Optimization" — Marshall Fisher, Ramnath Vaidyanathan — *Management Science*, 60(10), pp. 2401–2415, 2014. Working paper Wharton 2009.
- **Tier:** 1 (peer-reviewed, citado como estado da arte em estimação de demanda para sortimento).
- **Problem formulation:** Estimação de demanda para SKUs novos (sem histórico) via atributos; otimização de sortimento sob restrições de espaço. Propõe o **Locational Choice Model** como alternativa ao MNL.
- **Inputs/features:** Vetor de atributos por SKU (características observáveis: cor, tamanho, material, etc.); histórico de vendas dos SKUs existentes.
- **Architecture/method:** **Locational Choice Model** — cada consumidor tem ponto ideal no espaço de atributos; compra o produto disponível mais próximo. Demanda transferida por stockout vai ao substituto **mais similar** (não proporcional a todo o sortimento, como no MNL). Estimação de demanda latente (corrigindo censura) via EM. Novo SKU: demanda estimada por posição no espaço de atributos, sem histórico.
- **Dataset/scale:** Grande rede de supermercados nos EUA. Não público.
- **Evaluation metric + número:** Ganho de receita vs. sortimento atual; percentuais específicos da implementação real não recuperados na extração.
- **Lift:** Reportado como ganho de receita positivo em implementação real; sem p.p. específico recuperável.
- **Limitations:** Espaço de atributos precisa ser bem definido; computacionalmente intenso para catálogos muito grandes; assume que atributos capturam toda a heterogeneidade de preferência.
- **Bias flag:** Peer-reviewed; dados proprietários.
- **URL:** https://faculty.wharton.upenn.edu/wp-content/uploads/2012/07/Demand-estimation---assortment-optimization.pdf

---

## 17. Constrained Assortment Optimization for the Nested Logit Model (Gallego & Topaloglu)

- **Title + autores + ano:** "Constrained Assortment Optimization for the Nested Logit Model" — Guillermo Gallego, Huseyin Topaloglu — *Management Science*, 60(10), pp. 2583–2601, 2014.
- **Tier:** 1 (peer-reviewed).
- **Problem formulation:** Otimização de sortimento maximizando receita esperada sob o modelo **Nested Logit** — extensão do MNL que agrupa produtos substitutos próximos em "ninhos" (nests), capturando canibalização assimétrica entre similares.
- **Inputs/features:** Parâmetros do modelo logit por produto e por ninho; restrições de capacidade/espaço.
- **Architecture/method:** Nested MNL: produtos em mesmo ninho competem mais fortemente entre si (alta correlação de substituição intra-ninho) do que com produtos de ninhos distintos. Formulação LP com relaxação de otimização inteira. Política de inclusão/exclusão de produtos via condição de marginalidade.
- **Dataset/scale:** Teórico + experimentos numéricos.
- **Evaluation metric + número:** Receita esperada maximizada. Paper analítico.
- **Lift:** N/A — paper de otimização teórica.
- **Limitations:** IIA viola-se entre ninhos mas mantém-se dentro; número de ninhos e alocação precisam de estimação prévia.
- **Bias flag:** Peer-reviewed, paper teórico.
- **URL:** http://www.columbia.edu/~wm2428/lec5.pdf (material de curso referenciando o paper; publicado em Management Science)

---

## 18. Data Aggregation and Demand Prediction (Cohen, Zhang, Jiao — DAC)

- **Title + autores + ano:** "Data Aggregation and Demand Prediction" — Maxime Cohen, Ying Zhang, Jiao — *Operations Research*, 70(5), pp. 2597–2618, 2022.
- **Tier:** 1 (peer-reviewed, Operations Research é journal A* de OR).
- **Problem formulation:** Previsão de demanda para SKUs com histórico esparso ou zero via agrupamento de coeficientes de demanda de produtos similares; inclui modelagem explícita de **cross-SKU cannibalization** (substitutos que competem no mesmo departamento).
- **Inputs/features:** Histórico de vendas por SKU + features de produto para construção de clusters. Modelo captura efeitos de preço cruzado entre produtos do mesmo cluster.
- **Architecture/method:** **DAC (Data Aggregation with Clustering)** — agrupa SKUs por similaridade dos *coeficientes de demanda estimados* (não apenas por features observáveis). Para SKU novo: usa coeficientes do cluster mais próximo. Termos de elasticidade cruzada no modelo de demanda capturam quanto um produto rouba demanda de outro no mesmo cluster.
- **Dataset/scale:** Dados de varejista real (não fashion); estrutura aplicável a fashion com múltiplos SKUs co-lançados.
- **Evaluation metric + número:** RMSE de previsão de demanda; percentual de redução vs. baselines não recuperado na extração.
- **Lift:** Melhora documentada em previsão para itens com dados esparsos; magnitudes específicas não recuperadas.
- **Limitations:** Requer volume mínimo de dados históricos para estimar coeficientes de clusters; clustering de coeficientes é instável com poucos dados; preço cruzado precisa de variabilidade de preço.
- **Bias flag:** Peer-reviewed, journal A*.
- **URL:** https://maxccohen.github.io/DAC.pdf | https://pubsonline.informs.org/doi/10.1287/opre.2022.2301

---

## 19. Hyperlocal Product Assortments via Nonparametric Choice (Farias, Shah et al. — MIT)

- **Title + autores + ano:** "Building Optimized and Hyperlocal Product Assortments: A Nonparametric Choice Approach" — Vivek Farias, Devavrat Shah et al. — MIT, ~2017–2019.
- **Tier:** 1 (MIT, publicado em conferência/journal — Management Science).
- **Problem formulation:** Personalização de sortimento por loja para varejista de moda nos EUA. Usa modelo de escolha não-paramétrico para construir distribuições de preferência individualizadas e otimizar sortimento com restrições de orçamento e estoque.
- **Inputs/features:** Transações com IDs de cliente; histórico de compras + retornos; atributos de produto.
- **Architecture/method:** Modelo de escolha **não-paramétrico** (sem assumir forma funcional paramétrica como MNL) — extrai distribuição empírica de rankings de preferência de clientes. Quando produto novo entra, canibaliza existentes de forma quantificável via estrutura do modelo. Framework de otimização LP com restrições de capacidade/orçamento.
- **Dataset/scale:** Varejista de moda nos EUA (não identificado); dados de transações com IDs de cliente — volume não reportado na extração.
- **Evaluation metric + número:** Ganho de receita vs. sortimento atual; não recuperado especificamente.
- **Lift:** Implementado em varejista real com lift reportado; percentual específico não recuperado.
- **Limitations:** Requer dados de transação com IDs; computacionalmente intenso; novo produto sem histórico ainda requer hipótese de posicionamento no espaço de preferências.
- **Bias flag:** Peer-reviewed.
- **URL:** http://web.mit.edu/vivekf/www/papers/hyperlocal.pdf | https://devavrat.mit.edu/publication/building-optimized-and-hyperlocal-product-assortments-a-nonparametric-choice-approach/

---

## Counter-evidence cruzado / failure modes documentados

- **Transformers para TS nem sempre superam baselines simples** (Chen et al. ICML 2025): em benchmarks com séries estacionárias e auto-correlacionadas, ganhos são pequenos e dependentes de normalização e skip connections; cross-variate attention adiciona pouco. Mensagem: investimento em transformer só compensa com dataset grande, denso e com cauda heterogênea — exatamente o cenário Zalando, mas potencialmente **não** o cenário de uma marca de 4500 styles/ano com ciclo curto.
- **GTM-Transformer degrada após 6 semanas** por causa de intervenções da empresa (descontos, restocks) — sinal de que o modelo não modela ações endógenas.
- **MTFT (Picnic)** só ganha com hidden size ≥ 240 e tem viés sistemático de under-forecasting — não é "ligar e usar".
- **Zalando (Kunz et al.)** admite que erro é dominado por **cauda esparsa** que o modelo não trata bem; ignora substituição/complementaridade entre artigos.
- **TFT na review do Springer 2025** mostra LSTM ainda competitivo; ganhos do TFT não são uniformes em todas as categorias.
- **Fashion-CLIP é representação, não forecast** — risco de over-attribute lift sem um modelo downstream calibrado.

---

## Síntese técnica

**Técnicas concretas que plausivelmente batem XGBoost+30d em catálogo high-variety:**

1. **Multimodal Transformer com Google Trends pré-launch (GTM-Transformer style)** — 5.577 SKUs Nunalie; WAPE 55.2% vs. 56.7–59% de baselines; reduz erro de inventário inicial em ~17% em US$. Permite **eliminar a janela de 30 dias** porque opera 100% pré-launch. Plug direto para o caso Farm/Azzas: estampa + cor + tecido + Google Trends BR são já as features.
2. **Visual similarity cluster + EM correction (Springer DSAA 2025)** — ResNet-50 + autoencoder + K-means + cosine similarity transfere demanda de pares históricos para SKU novo; corrige censoring de stockout via EM (resolve um problema que o sistema atual já trata via stock history, mas formalmente). Lift quantitativo não reportado.
3. **Meta-learning (Transformer-TCN + MAML, Li & Ke 2025)** — encolhe a janela de **30 dias para 7 dias** com −18 a −32% de erro vs. SOTA; permite re-calibração rápida da ranking quartílica logo após lançamento.
4. **Multimodal TFT (Sukel et al.)** — ResNet-152 + DistilBERT + Node2Vec + TFT; −6,6% RMSE vs. tabular-only em 2.662 SKUs / 38 M obs. Útil se houver embeddings de loja física + e-commerce.
5. **Spatio-temporal GNN cross-product (Amazon)** — +25% em cold-start (<3 meses), modela substituição/complementaridade que **todos os outros papers ignoram**. [VENDOR]
6. **Hierarchical N-BEATS + LightGBM com top-down alignment (Anderer & Li, M5 2nd place)** — útil para reconciliar quartis no nível coleção × cor × loja sem perder accuracy no agregado.

**Lacunas onde a evidência está fina/inconsistente:**
- **Predição em horas/dias (não dias)** — só Li & Ke chegam perto (7d); ninguém reporta sub-day prediction sólida em moda.
- **Quantificação de lift específico para classificação em quartis** (formulação atual da Farm) — papers reportam regressão; **conversão para top-k accuracy / NDCG raramente reportada**.
- **Benchmarks em catálogos de print-heavy fashion brasileira** — todos os datasets públicos (VISUELLE, M5, Picnic) têm diversidade visual/print menor que Farm/Azzas.
- **Endogeneidade preço-promoção × demanda** — só Zalando trata explicitamente; demais papers ignoram.
- **Substituição/complementaridade cross-SKU** — só Amazon GNN explora; falta replicação independente.
- **Counter-evidence de que transformer puro não é "free lunch"** (ICML 2025) — sem dataset denso e bem normalizado, o ganho some.
