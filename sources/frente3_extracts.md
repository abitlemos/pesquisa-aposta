# Frente 3 — Extracts: Atributos × Performance + Sub-frente Estampa

Pesquisa técnica para dossiê IA aplicada a buying de moda (Farm/Azzas). Foco: atribuir performance a atributos e, em particular, a estampas (prints).

Convenções: cabeçalhos em PT, termos técnicos em EN. Tier 1 = paper técnico revisado e relevante; Tier 2 = workshop/industry track sólido; Tier 3 = patente, post de engenharia, dataset.

---

## 1. FashionCLIP — Chia et al. (2022)

- **Título / Org / Ano**: "Contrastive language and vision learning of general fashion concepts" — Chia, Attanasio, Bianchi, Terragni, Magalhães, Goncalves, Greco, Tagliabue (Coveo + Farfetch + Bocconi). Publicado em *Nature Scientific Reports*, 2022 (arXiv:2204.03972).
- **Tier**: 1
- **Task**: contrastive vision-language pre-training para fashion; aplicado a retrieval, zero-shot classification e grounding.
- **Inputs**: pares image–text (imagem do produto + descrição textual de catálogo).
- **Architecture/method**: CLIP-style dual encoder (ViT-B/32 image encoder + text Transformer). Loss: InfoNCE contrastive. FashionCLIP 2.0 parte do checkpoint LAION (`laion/CLIP-ViT-B-32`) em vez do CLIP OpenAI original. Sem cabeças de classificação — alinhamento pelo embedding.
- **Dataset/scale**: ~700K pares image–text do catálogo Farfetch (luxo/premium). Dataset oficial pendente de release público.
- **Evaluation metric + número**: weighted-macro F1 zero-shot em três benchmarks de classificação: FashionMNIST 0.83, Kaggle (KAGL) 0.73, DeepFashion (DEEP) 0.62 (FashionCLIP 2.0). Em retrieval qualitativo, supera CLIP genérico em queries com jargão (ex.: "A-line", "peplum").
- **O que diz sobre atributos/prints**: estabelece que embeddings multimodais fashion-tunados capturam conceitos como silhueta, ocasião, padrão (pattern) sem precisar de tags explícitas. Para prints autorais, o embedding é o mecanismo natural para medir "DNA visual" (similaridade no espaço de embedding entre estampa nova e arquivo). Em ablations o grupo mostra ganho em consultas com modificadores estilísticos (texturas, prints, motifs).
- **Limitations documentadas**: dataset Farfetch pendente de release oficial → reprodutibilidade limitada. Performance em DEEP (0.62) é a mais baixa, indicando degradação em catálogo mais ruidoso/long-tail. Generalização para domínios não-luxo é ponto aberto (Coveo/Farfetch são premium).
- **URL**: https://www.nature.com/articles/s41598-022-23052-9 (URL Nature retornou 303; metadata recuperada via arXiv 2204.03972 + repo oficial https://github.com/patrickjohncyh/fashion-clip).

---

## 2. FashionKLIP — Wang et al. (Alibaba, 2023, ACL Industry)

- **Título / Org / Ano**: "FashionKLIP: Enhancing E-Commerce Image-Text Retrieval with Fashion Multi-Modal Conceptual Knowledge Graph" — Wang, Wang, Li, Li, Chen, Jin, Huang, Xiao, Gao (Alibaba/Fudan). ACL 2023 Industry Track, pp. 149–158.
- **Tier**: 1 (industry-grade, deployed)
- **Task**: image–text retrieval em e-commerce de moda.
- **Inputs**: imagem de produto + texto livre (query do usuário ou descrição); plus knowledge graph multimodal construído automaticamente.
- **Architecture/method**: Vision-Language Pretraining model (CLIP-family) com injeção de prior knowledge via Fashion Multi-Modal Conceptual Knowledge Graph (FMCKG). KG é construído automaticamente a partir do corpus image-text mineração de conceitos fashion (categoria, atributos, motifs). Alinhamento ocorre em "conceptual level" — não só pixel/token, mas conceito.
- **Dataset/scale**: corpus Alibaba (escala industrial, número exato não-público); benchmarks padrão de retrieval fashion.
- **Evaluation metric + número**: **RECUPERADO via PDF local (PyMuPDF)**. FashionGen dataset (Sample, 1K imagens):
  - Image-to-Text R@1: FashionKLIP-B **37.01** vs EI-CLIP 25.70 vs CLIP 22.50 (**+44%** vs CLIP, **+44%** vs EI-CLIP em R@1)
  - Text-to-Image R@1: FashionKLIP-B **43.70** vs EI-CLIP 28.40 vs CLIP 24.50 (**+78%** vs CLIP)
  - Image-to-Text R@10: FashionKLIP-B **67.39** vs EI-CLIP 66.80 vs CLIP 62.00
  - Text-to-Image R@10: FashionKLIP-B **72.67** vs EI-CLIP 69.40 vs CLIP 63.60
  - FashionGen (Full, 800K): FashionKLIP-B Text-to-Image R@1 43.70 (melhor variante)
- **O que diz sobre atributos/prints**: relevante porque um KG fashion modela explicitamente conceitos de "padrão" (floral, animal print, geométrico) e os ancora ao embedding visual. Para uma marca com prints autorais, isto sugere arquitetura híbrida: embedding visual + ontologia de motifs aprendida do próprio arquivo.
- **Limitations documentadas**: Em geral, métodos KG-augmented exigem manutenção do grafo conforme o catálogo evolui; drift de conceito ao longo das coleções é risco operacional.
- **URL**: https://aclanthology.org/2023.acl-industry.16.pdf

---

## 3. DAtRNet — Bhattacharya et al. (TCS Research, CVPRW 2022)

- **Título / Org / Ano**: "DAtRNet: Disentangling Fashion Attribute Embedding for Substitute Item Retrieval" — Bhattacharya, Kilari, Gubbi, Lakshmi V., Pal, Balamuralidhar (TCS Research). CVPR Workshops 2022 (CVFAD).
- **Tier**: 2
- **Task**: substitute item retrieval (achar produto similar quando o queried está fora de estoque).
- **Inputs**: imagem do produto + atributos categóricos (color, pattern, sleeve, neckline, etc.).
- **Architecture/method**: CNN backbone para extração de features. Núcleo: disentanglement das embeddings por tipo de atributo — cada atributo (cor, padrão, manga, decote) ocupa um subespaço independente do embedding final, evitando cross-attribute interference. Fusion multi-atributo combina os subespaços para o score de similaridade final.
- **Dataset/scale**: catálogo fashion (escala não detalhada no que foi extraível).
- **Evaluation metric + número**: **RECUPERADO via PDF local (PyMuPDF)**. Top-30 Retrieval Accuracy em Shopping100k e DeepFashion:
  - **Tabela 2 (por atributo)**:
    - Shopping100k: Color **0.738**, Collar **0.626**, Fastening **0.503**, Neckline **0.641**, Pattern **0.674**, Sleeve **0.761**
    - DeepFashion: Category **0.667**, Shape **0.652**, Texture **0.636**
    - vs melhor baseline (FashionSearchNet): Color 0.649, Collar 0.642, Neckline 0.532, Pattern 0.575, Sleeve 0.640
    - **Pattern específico**: DAtRNet 0.674 vs FashionSearchNet 0.575 (+17% top-30 retrieval)
  - **Tabela 3 (overall)**:
    - Shopping100k Query+att.: DAtRNet melhor vs AMNet (0.658→0.434 backbone ResNet) e FashionSearchNet (0.651→0.572)
- **O que diz sobre atributos/prints**: tratamento de **pattern como dimensão disentangled separada de cor e silhueta** — exatamente o caso da Farm: permite buscar "mesma silhueta, padrão diferente" ou "mesma estampa, silhueta diferente". É a arquitetura conceitual mais alinhada com o problema do usuário.
- **Limitations documentadas**: não recuperáveis do PDF. Em geral métodos disentangled assumem rótulos de atributo limpos no treino — depende de tagging interno consistente.
- **URL**: https://openaccess.thecvf.com/content/CVPR2022W/CVFAD/papers/Bhattacharya_DAtRNet_Disentangling_Fashion_Attribute_Embedding_for_Substitute_Item_Retrieval_CVPRW_2022_paper.pdf

---

## 4. ASEN — Ma, Dong et al. (AAAI 2020) e ASEN++ (TIP 2021)

- **Título / Org / Ano**: "Fine-Grained Fashion Similarity Learning by Attribute-Specific Embedding Network" — Ma, Dong, Zhang, Long, He, Xue, Ji (Zhejiang Univ + Alibaba). AAAI 2020 (arXiv:2002.02814). Extensão "Fine-Grained Fashion Similarity Prediction by Attribute-Specific Embedding Learning" — Dong, Ma, Mao, Yang, He, Hong, Ji. IEEE TIP vol.30, 2021 (arXiv:2104.02429).
- **Tier**: 1
- **Task**: fine-grained fashion similarity por atributo (e.g., "similaridade de pattern" sem confundir com cor).
- **Inputs**: imagem do produto + identificador do atributo de interesse (a query especifica qual atributo medir).
- **Architecture/method**:
  - CNN backbone (ResNet-50 padrão).
  - **Attribute-aware Spatial Attention (ASA)**: localiza a região da imagem relevante para o atributo (e.g., para "pattern", atende ao corpo da peça; para "neckline", atende ao colarinho).
  - **Attribute-aware Channel Attention (ACA)**: seleciona canais relevantes ao atributo.
  - Loss: triplet loss attribute-specific.
  - ASEN++ adiciona branch global + branch local com RoI zoom.
- **Dataset/scale**: FashionAI (~180k imagens, 8 atributos), DARN, DeepFashion.
- **Evaluation metric + número**: **RECUPERADO via PDF local (PyMuPDF)**. MAP por atributo:
  - **FashionAI** (8 atributos): ASEN **61.02** MAP overall vs CSN 53.52 vs Triplet 38.52 vs Random 15.79
    - Por atributo: skirt length 64.44 (CSN 61.97), sleeve length 54.63 (CSN 45.06), collar design 70.79 (CSN 69.83), neckline design 59.50 (CSN 46.56), coat length 51.27 (CSN 47.30)
  - **DARN** (9 atributos incluindo **clothes pattern**): ASEN overall MAP supera CSN (50.86) — números completos por atributo no paper; clothes pattern ASEN ganha vs CSN na tabela 2
  - **Zappos50k** (triplet prediction): ASEN 90.79% accuracy vs CSN 89.27% vs Triplet 76.28%
- **O que diz sobre atributos/prints**: pattern é tratado como atributo de primeira classe. **Resultado-chave para a Farm**: arquitetura permite gerar uma similaridade "só de estampa" (controlando para silhueta/cor) — ferramenta direta para "este print novo é variação de quê no arquivo?" e para clusterização de DNA de estampa.
- **Limitations documentadas**: assume rótulos de atributo no treino (FashionAI tem taxonomia rica); generalização para vocabulário de atributos diferente pode exigir retraining. Atenção espacial assume que o atributo é localizado — para prints all-over funciona bem; para detalhes pequenos a atenção pode falhar.
- **URLs**: https://nesa.zju.edu.cn/download/Fine-Grained%20Fashion%20Similarity%20Learning%20by%20Attribute-Specific%20Embedding%20Network.pdf · https://arxiv.org/abs/2002.02814 · https://arxiv.org/abs/2104.02429

---

## 5. Attribute and Class-Specific Representation Duet — Jiao et al. (Amazon, CVPR 2023)

- **Título / Org / Ano**: "Learning Attribute and Class-Specific Representation Duet for Fine-Grained Fashion Analysis" — Jiao, Gao, Meng, Shang, Sun (Amazon). CVPR 2023.
- **Tier**: 1
- **Task**: fine-grained fashion retrieval e classification em múltiplas granularidades simultaneamente.
- **Inputs**: imagens com labels multi-attribute + multi-class.
- **Architecture/method**: backbone CNN compartilhado gerando representação genérica. Duas sub-redes acopladas:
  - **attribute-level branch** com Spatial Class-Conditional Attention (SCA-A) e Channel Class-Conditional Attention (CCA-A);
  - **class-level branch** com SCA-C / CCA-C.
  - Loss multi-granularity combinando supervisão attribute-level + class-level. Filtro multi-label limita a top classes (threshold τ=0.8 elimina ~94% das classes de baixa likelihood) → resolve combinatorial blow-up.
- **Dataset/scale**: três benchmarks de fashion fine-grained (DeepFashion + outros; nomes específicos não totalmente extraíveis).
- **Evaluation metric + número**: retrieval performance state-of-the-art; números específicos não recuperáveis do PDF.
- **O que diz sobre atributos/prints**: trata explicitamente o problema do usuário sobre **interação atributo × classe**: "different classes under the same attribute" precisam de modelagem conjunta. Para Farm: print autoral (atributo) interage com silhueta/categoria (classe) — paper oferece blueprint de como modelar isso sem explodir em N×M representações.
- **Limitations documentadas**: métodos puramente attribute-level falham em distinguir diferenças sutis de design; escalabilidade em N×M classes mitigada (mas não eliminada) pelo filtro multi-label.
- **URL**: https://openaccess.thecvf.com/content/CVPR2023/papers/Jiao_Learning_Attribute_and_Class-Specific_Representation_Duet_for_Fine-Grained_Fashion_Analysis_CVPR_2023_paper.pdf

---

## 6. Tiered Deep Similarity Search for Fashion — Manandhar et al. (ECCVW 2018)

- **Título / Org / Ano**: "Tiered Deep Similarity Search for Fashion" — Manandhar, Bastan, Yap (NTU Singapore). ECCV Workshops 2018.
- **Tier**: 2
- **Task**: hierarchical similarity ranking para fashion (do produto idêntico → variação de marca → variação de atributo → estilo similar).
- **Inputs**: imagens fashion + sinais de categoria e marca.
- **Architecture/method**: Attribute-Guided Metric Learning (AGML) com multitask CNN. Joint learning de attribute embeddings + image representations. Losses combinam objetivos de attribute e de image embedding, com guiding signals de categoria/brand.
- **Dataset/scale**: novo "Brand Fashion" dataset com anotações em múltiplas granularidades.
- **Evaluation metric + número**: ranking effectiveness em retrieval hierárquico (números específicos não detalhados na extração).
- **O que diz sobre atributos/prints**: introduz a noção de **tiers de similaridade** — útil para Farm distinguir "exatamente esta peça" vs. "outra peça com este print" vs. "outra peça em DNA Farm". Brand identity é tratado como tier explícito.
- **Limitations documentadas**: escopo limitado pela disponibilidade de anotações; sem discussão profunda de failure modes.
- **URL**: https://openaccess.thecvf.com/content_ECCVW_2018/papers/11131/Manandhar_Tiered_Deep_Similarity_Search_for_Fashion_ECCVW_2018_paper.pdf

---

## 7. Self-Supervised Visual Attribute Learning for Fashion Compatibility — Kim et al. (ICCVW 2021)

- **Título / Org / Ano**: "Self-Supervised Visual Attribute Learning for Fashion Compatibility" — Kim, Saito, Mishra, Sclaroff, Saenko, Plummer (BU + MIT-IBM). ICCV Workshops 2021 (VIPriors).
- **Tier**: 2
- **Task**: aprender atributos visuais (shape, texture, pattern, color) **sem labels explícitos** e usá-los para predizer fashion compatibility.
- **Inputs**: imagens fashion sem anotações de atributo.
- **Architecture/method**: pretext tasks self-supervised desenhados especificamente para induzir representações de shape, texture, pattern e color separadamente (e.g., prediction tasks que isolam cada propriedade). Backbone CNN + objetivos contrastivos por atributo.
- **Dataset/scale**: Polyvore (benchmark padrão de outfit compatibility).
- **Evaluation metric + número**: compatibility prediction accuracy (números específicos não totalmente extraíveis).
- **O que diz sobre atributos/prints**: **mais relevante para a Farm com 700 prints/ano**: mostra como aprender representação de "pattern" sem precisar de labels. Permite clusterização de prints autorais novos sem custo de tagging humano. Decompõe atributos em shape/texture/pattern/color → pattern é dimensão de primeira classe.
- **Limitations documentadas**: workshop paper; limitações explícitas não totalmente extraídas. Self-supervised attribute learning ainda costuma underperformar supervisionado quando labels existem.
- **URL**: https://openaccess.thecvf.com/content/ICCV2021W/VIPriors/papers/Kim_Self-Supervised_Visual_Attribute_Learning_for_Fashion_Compatibility_ICCVW_2021_paper.pdf

---

## 8. Oh-A-DINO — Wagner & Harmeling (2025)

- **Título / Org / Ano**: "Oh-A-DINO: Understanding and Enhancing Attribute-Level Information in Self-Supervised Object-Centric Representations" — Wagner, Harmeling. arXiv:2503.09867 (mar/2025; última rev. out/2025).
- **Tier**: 2 (não é fashion-specific, mas **diretamente relevante** para a tese embeddings)
- **Task**: multi-object instance retrieval com fidelidade a atributos visuais.
- **Inputs**: imagens segmentadas em patches.
- **Architecture/method**: DINO-based backbone (avalia CLIP, DINOv2, DINOv3) + slot-based mechanisms + VAE-regularized auxiliary latent space para forçar disentanglement de atributos object-centric.
- **Dataset/scale**: benchmarks object-centric (não-fashion); detalhes não totalmente extraídos.
- **Evaluation metric + número**: instance retrieval accuracy (não detalhado no abstract).
- **O que diz sobre atributos/prints**: **achado-chave e contra-evidência**: modelos SSL atuais (CLIP, DINOv2, DINOv3) "excel at identifying edge-derived geometry (shape, size) but fail to preserve non-geometric surface-level cues (colour, material, texture)". Ou seja: **CLIP/DINO sozinhos são fracos em estampa/textura** — exatamente o atributo crítico para a Farm. Solução proposta: regularização VAE para recuperar atributos de superfície.
- **Limitations documentadas**: o próprio paper é a documentação da limitação dos backbones populares. Não testado em fashion explicitamente.
- **URL**: https://arxiv.org/abs/2503.09867

---

## 9. Generalized Causal Tree for Uplift Modeling — Nandy et al. (LinkedIn, 2023)

- **Título / Org / Ano**: "Generalized Causal Tree for Uplift Modeling" — Nandy, Yu, Liu, Tu, Basu, Chatterjee (LinkedIn + Notre Dame + Aliveo AI). arXiv:2202.02416v2 (dez/2023).
- **Tier**: 1 (industry-grade)
- **Task**: estimação de heterogeneous treatment effects para múltiplas intervenções discretas ou contínuas; uplift modeling.
- **Inputs**: dados de experimentos randomizados (treatment/control), pre-treatment covariates X, treatment Z (discreto ou contínuo), response Y.
- **Architecture/method**: extensão do causal tree de Athey-Imbens. Particiona conjuntamente o espaço de covariates 𝒳 e o espaço de tratamentos 𝒵. Objetivo: estimar τ(z, x) = μ(z, X=x) − μ(0, X=x). Honest splits (treino/estimation separados). Output user-friendly em cross-product partitions de cohorts.
- **Dataset/scale**: simulações + dados proprietários LinkedIn (web-scale).
- **Evaluation metric + número**: qualidade de partição e accuracy de treatment effect estimation; sem números específicos no excerpt.
- **O que diz sobre atributos/prints**: **único paper que ataca causal vs. correlational** na lista. Aplica-se diretamente à pergunta "atributo X funciona para cluster A, não B": o método estima τ(treatment, customer cohort) conjuntamente. Para Farm: tratar print/atributo como "treatment" (peça com vs. sem aquele atributo), customer cohort como features → uplift por (atributo × cluster) sem explosão combinatorial.
- **Limitations documentadas**: (1) requer randomização real (P(T=0)>0); (2) assume unconfoundedness e SUTVA; (3) variante implementação-friendly reduz tamanho efetivo de controle; (4) trade-off interpretabilidade na representação cross-product. Em retail puro (sem A/B test), o método requer adaptação ou quasi-experiments.
- **URL**: https://arxiv.org/abs/2202.02416 (HTML: https://arxiv.org/html/2202.02416v2)

---

## 10. Patente Levi Strauss US11051571B2 — Apparel design with allocation insights

- **Título / Org / Ano**: "Apparel design system including garment features with allocation insights". Assignee: Levi Strauss & Co. Inventores: Schultz, Mahanty, Schultz, Bell, Sights. Filed fev/2019, granted jul/2021.
- **Tier**: 3 (patente)
- **Task**: tooling de design assistido por computador com estimativa de custo/allocation em tempo real.
- **Inputs**: garment templates, laser-finish files (wear patterns), garment features (labels, fasteners, embroidery, pockets, zippers).
- **Architecture/method**: editor visual + database lookups de custo por componente. Tracker de "allocation changes" do usuário durante o design e cálculo dinâmico de manufacturing value.
- **Dataset/scale**: catálogo Levi's interno (componentes + custos).
- **Evaluation metric + número**: N/A (patente, não paper).
- **O que diz sobre atributos/prints**: **claim de marketing/patente**, não AI: nenhuma alegação de demand forecasting nem de pattern recognition para decisão de compra. Foco é cost estimation por seleção de componentes. **Marcar como vendor/patent claim** — não há evidência empírica anexada.
- **Limitations documentadas**: implícitas — patente cobre tooling, não inteligência preditiva.
- **URL**: https://patents.google.com/patent/US11051571B2/en

---

## 11. Patente Amazon US9623578B1 — On-demand apparel manufacturing

- **Título / Org / Ano**: "On demand apparel manufacturing". Assignee: Amazon Technologies Inc. Inventores: Aminpour, Barnet, Liang, Alexander, Wilson, Mata. Filed 2015, granted 2017.
- **Tier**: 3 (patente)
- **Task**: produção de vestuário sob encomenda com agregação de pedidos e otimização de layout em tecidos.
- **Inputs**: tech packs, pedidos de múltiplos clientes, inventário de tecidos, panel designs.
- **Architecture/method**: agregação de orders por size/shape/fabric/delivery; arrangement algorítmico de panels para reduzir scrap; instrução para print-and-cut automatizado; orientação de panels para alinhar com thread/weave/nap/knit pattern do tecido.
- **Dataset/scale**: N/A.
- **Evaluation metric + número**: N/A.
- **O que diz sobre atributos/prints**: **vendor/patent claim** sobre customização de print pattern por pedido e direcionamento DTC. Relevante como estado da arte de "made-to-order com print custom" mas não traz evidência empírica de attribution.
- **Limitations documentadas**: não aplicável — patente.
- **URL**: https://patents.google.com/patent/US9623578B1/en

---

## 12. Deep Learning for Automated Tagging of Fashion Images — Gutierrez et al. (Amazon, ECCVW 2018)

- **Título / Org / Ano**: "Deep Learning for Automated Tagging of Fashion Images" — Gutierrez, Sondag, Butkovic, Lacy, Berges, Bertrand, Knudson (Amazon). ECCV Workshops 2018.
- **Tier**: 2
- **Task**: classification multi-task de atributos fashion em catálogos massivos.
- **Inputs**: imagens de produto e-commerce.
- **Architecture/method**: 9 deep classifiers operando em paralelo, multi-task, cobrindo 4 categorias (apparel, shoes, watches, luggage) e 9 dimensões de atributo (sleeve type, boot style, heel type, skirt length, sandal style, neck style, watch display type, luggage shell type, number of wheels).
- **Dataset/scale**: catálogos de "millions of products" Amazon.
- **Evaluation metric + número**: accuracies por classifier (números específicos não totalmente extraídos).
- **O que diz sobre atributos/prints**: a lista de atributos cobertos **não inclui pattern/print explicitamente** — gap reconhecido na literatura industrial Amazon de 2018. Ensina que tagging em catálogo grande é viável e que metadados estruturados são insuficientes; imagem carrega informação extra. Para Farm: confirma que pipeline próprio (que já existe) está alinhado com state-of-practice; o diferencial precisa estar no eixo print.
- **Limitations documentadas**: auditoria manual impraticável em catálogos grandes; mis-labels causam má experiência de busca; metadados incompletos limitam efetividade.
- **URL**: https://openaccess.thecvf.com/content_ECCVW_2018/papers/11131/Gutierrez_Deep_Learning_for_Automated_Tagging_of_Fashion_Images_ECCVW_2018_paper.pdf

---

## 13. Visually-Aware Fashion Recommendation and Design with Generative Image Models — Kang, Fang, Wang, McAuley (ICDM 2017)

- **Título / Org / Ano**: "Visually-Aware Fashion Recommendation and Design with Generative Image Models" — Kang, Fang, Wang, McAuley (UCSD + Adobe). ICDM 2017 (arXiv:1711.02231).
- **Tier**: 1
- **Task**: recommendation + design generativo de fashion items condicionado a usuário.
- **Inputs**: imagens de produto + interações usuário–item.
- **Architecture/method**: aprende representações visuais e o recommender conjuntamente, end-to-end, partindo de pixels. Compara com BPR e abordagens com Siamese CNNs. Modelo conhecido como **DVBPR** (Deep Visually-aware BPR) na literatura subsequente. Componente generativo (GAN condicional) gera novos itens consistentes com o gosto do usuário.
- **Dataset/scale**: Amazon Fashion (64K usuários, 234K itens, 513K interações), Amazon Women (97K usuários, 347K itens), Amazon Men (34K usuários), Tradesy.com (33K usuários, 326K itens).
- **Evaluation metric + número**: **RECUPERADO via PDF local (PyMuPDF)**. Tabela III — AUC de recomendação (maior = melhor):
  - **Amazon Fashion — All Items**: DVBPR **0.7964** vs VBPR 0.7479 vs BPR-MF 0.6278 (+26.9% vs BPR-MF; **+6.5% vs melhor baseline**)
  - **Amazon Fashion — Cold Items**: DVBPR **0.7718** vs BPR-MF 0.5514 (**+40.0% vs BPR-MF**; +5.5% vs best)
  - **Amazon Women — All Items**: DVBPR **0.7574** vs VBPR 0.7081 (+15.8% vs BPR-MF; +7.0% vs best)
  - **Amazon Women — Cold Items**: DVBPR **0.7137** vs BPR-MF 0.5196 (+37.4% vs BPR-MF)
  - **Tradesy.com — Cold Items**: DVBPR **0.7793** vs VBPR 0.7525 (+43.8% vs BPR-MF)
- **O que diz sobre atributos/prints**: **paper-fundador** da ideia de que **representação visual aprendida diretamente de pixels supera tags categóricas** para predizer adoção/compra. Para Farm com prints autorais: justifica usar embedding visual (não só tags) como feature primária no modelo de demanda. Componente generativo antecipa "design assistido por gosto do cliente".
- **Limitations documentadas**: em geral DVBPR sofre com cold-start de produto (resolvido parcialmente pelo visual content) e assume que feedback histórico é representativo.
- **URL**: https://cseweb.ucsd.edu/~jmcauley/pdfs/icdm17.pdf

---

## 14. Fashion-Specific Ambiguous Expression Interpretation — Shimizu et al. (CVPRW 2023)

- **Título / Org / Ano**: "Fashion-Specific Ambiguous Expression Interpretation With Partial Visual-Semantic Embedding" — Shimizu, Nakamura, Goto (Waseda + ZOZO). CVPR Workshops 2023 (CVFAD).
- **Tier**: 2
- **Task**: interpretação de expressões fashion ambíguas (e.g., "feminino", "elegante", "boho") via partial visual-semantic embedding.
- **Inputs**: imagens fashion + textos com termos ambíguos.
- **Architecture/method**: partial visual-semantic embedding — não força alinhamento completo entre todos pares image/text; permite que parte do espaço visual fique "livre" quando o termo é subjetivo.
- **Dataset/scale**: ZOZO (provável); detalhes não recuperados.
- **Evaluation metric + número**: não recuperados.
- **O que diz sobre atributos/prints**: relevante para vocabulário interno da Farm ("DNA Farm", "verão Farm", "estampa autoral") — termos sem definição visual única. Sugere que forçar alinhamento 1:1 image-text para esses termos prejudica; melhor permitir alinhamento parcial.
- **Limitations documentadas**: não totalmente extraídas. Inerentemente, embeddings parciais são mais difíceis de interpretar e auditar.
- **URL**: https://openaccess.thecvf.com/content/CVPR2023W/CVFAD/papers/Shimizu_Fashion-Specific_Ambiguous_Expression_Interpretation_With_Partial_Visual-Semantic_Embedding_CVPRW_2023_paper.pdf

---

## 15. DeepFashion benchmark — Liu et al. (CUHK, 2016)

- **Título / Org / Ano**: DeepFashion — Liu, Luo, Qiu, Wang, Tang (CUHK MMLab). 2016.
- **Tier**: 3 (dataset/benchmark)
- **Task**: benchmark de category & attribute prediction, in-shop retrieval, consumer-to-shop retrieval, landmark detection.
- **Inputs**: imagens fashion well-posed (shop) + unconstrained (consumer).
- **Architecture/method**: N/A — é dataset.
- **Dataset/scale**: **>800K imagens, 50 categorias, 1000 atributos descritivos, >300K cross-pose/cross-domain image pairs**, bounding boxes + landmarks.
- **Evaluation metric + número**: top-k accuracy (Cat./Attr. Prediction); recall@k em retrieval.
- **O que diz sobre atributos/prints**: **fonte de pretrained backbones** padrão do campo. Contém atributos de pattern (floral, striped, plaid, polka, graphic, etc.) entre os 1000 — mas taxonomia não detalhada na página de projeto. Para Farm: ponto de partida para fine-tune, **mas pattern coverage é genérico — não cobre prints autorais**.
- **Limitations documentadas**: uso restrito a "non-commercial research"; CUHK MMLab não responsabiliza-se por conteúdo das imagens; acesso requer NDA. Bias ocidental e genérico (não-luxo, não-Brasil).
- **URL**: http://mmlab.ie.cuhk.edu.hk/projects/DeepFashion.html

---

## Síntese técnica (≤ 30 linhas)

**(a) O que é concreto sobre atributo → performance**:
1. Embeddings visuais aprendidos (FashionCLIP, DVBPR/Kang-McAuley) **superam** tags categóricas como feature de demand/recommendation; ganhos publicados em zero-shot F1 (FashionCLIP 2.0: 0.83 FMNIST / 0.73 KAGL / 0.62 DEEP) e AUC (DVBPR).
2. Disentanglement por atributo (DAtRNet, ASEN, Jiao-CVPR23) é a forma estabelecida de evitar combinatorial blow-up: cada atributo ocupa subspace separado; interações modeladas via duet/joint losses, não cross-product enumerado.
3. Causal: Generalized Causal Tree (LinkedIn) é o método mais maduro para uplift por (atributo × customer cohort) — mas exige randomização ou quasi-experiments; correlational SHAP em forecast sozinho não responde "X causa venda em cohort A".
4. Self-supervised attribute learning (Kim ICCVW21) reduz necessidade de tagging humano para shape/texture/pattern/color.

**(b) O que é concreto sobre print/estampa especificamente**:
1. Pattern é tratado como atributo de primeira classe em ASEN, DAtRNet, Jiao-2023 — arquiteturas suportam "similaridade de pattern controlando para silhueta/cor". Esta é a primitiva técnica que Farm precisa.
2. **Contra-evidência crítica (Oh-A-DINO 2025)**: CLIP, DINOv2, DINOv3 puros são bons em geometry (shape) mas **falham em surface cues (color, material, texture)** — incluindo print. Usar fashion-CLIP/DINO out-of-the-box para julgar estampa é frágil; precisa de fine-tune fashion-specific (ASEN) ou regularização tipo VAE.
3. FashionKLIP mostra valor de KG fashion para ancorar conceitos de pattern no embedding — caminho para ontologia de motifs Farm.
4. Nenhum paper na lista quantifica visual complexity (densidade, contraste, escala de motif) → sales — gap aberto.

**(c) Onde a marca pode ser pioneira**:
1. Pipeline causal (uplift LinkedIn) sobre (estampa × cluster cliente × mercado BR/US), com prints autorais como "treatment" — nenhum paper público faz isso.
2. Métricas quantitativas de visual complexity de print (motif scale, palette entropy, contraste) ↔ sell-through — gap claro na literatura CVPR Fashion.
3. Embedding fashion-tunado especificamente para prints autorais brasileiros (DAtRNet/ASEN re-treinado em arquivo Farm) com novelty score "on-DNA vs off-DNA". Datasets públicos (DeepFashion) não cobrem este universo.
4. Cross-cultural BR vs US: não encontrei paper público sobre diferença de preferência visual por mercado em fashion — Farm tem dados DTC dos dois lados, posição única para publicar.
