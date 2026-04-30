# Frente 3 — Atributos de produto ligados a performance comercial (com sub-frente Estampa)

## Síntese executiva

Atributos visuais aprendidos por embeddings (FashionCLIP, DVBPR/Kang-McAuley) **superam tags categóricas** como feature de demanda — evidência peer-reviewed e industrial sólida. Para resolver o problema de **interação entre atributos** sem combinatorial blow-up, há três arquiteturas convergentes (ASEN, DAtRNet, Jiao Duet CVPR 2023) que tratam **pattern como atributo de primeira classe disentangleable**, exatamente o caso de uma marca com prints autorais. Counter-evidence crítico de Wagner & Harmeling (Oh-A-DINO 2025): CLIP, DINOv2 e DINOv3 puros falham em surface cues (textura, padrão, cor), justamente a primitiva visual relevante para estampa — usar embedding genérico out-of-the-box é frágil; precisa de fashion-tuning ou regularização VAE. Para causalidade (atributo causa venda em cohort A?), só Generalized Causal Tree (LinkedIn) atinge maturidade industrial e exige randomização real. **Gap de pioneirismo claro**: nenhum paper público quantifica visual complexity de print (densidade, contraste, escala de motif) ↔ sell-through, e ninguém modela cross-cultural BR vs. EUA — a Farm tem dados DTC dos dois mercados e arquivo de 700 prints/ano que não tem equivalente público.

---

## Findings por sub-pergunta

### Atribuição de performance a atributos individuais e combinações

- **DVBPR / Kang-McAuley (ICDM 2017)**: representação visual aprendida diretamente de pixels supera tags categóricas para predizer adoção/compra. End-to-end joint learning de visual representation + recommender. Componente generativo (cGAN) gera novos itens consistentes com gosto do usuário. ([Kang 2017](https://cseweb.ucsd.edu/~jmcauley/pdfs/icdm17.pdf))
- **FashionCLIP / FashionCLIP 2.0 (Nature Sci Reports 2022)**: embeddings multimodais fashion-tunados em ~700K pares image-text Farfetch. F1 zero-shot 0,83 (FMNIST) / 0,73 (KAGL) / 0,62 (DEEP), +8 p.p. vs. CLIP genérico. Silhouette score em clustering 0,115 vs. 0,0745. ([Chia 2022](https://www.nature.com/articles/s41598-022-23052-9), [GitHub](https://github.com/patrickjohncyh/fashion-clip))
- **FashionKLIP (Alibaba ACL 2023 Industry)**: VLP + Fashion Multi-Modal Conceptual Knowledge Graph que ancora conceitos (categoria, atributo, motif) ao embedding visual. Deployed industrial-scale; números específicos atrás de PDF binário. ([Wang 2023](https://aclanthology.org/2023.acl-industry.16.pdf))
- **SHAP em demand forecasting**: não encontrei paper específico que cite SHAP no contexto fashion forecasting na lista priorizada. Continua técnica genérica útil mas sem evidência fashion-específica forte na amostra.

### Como capturar interação entre atributos sem combinatorial blow-up

- **DAtRNet (CVPRW 2022, TCS Research)**: cada atributo (cor, padrão, manga, decote) ocupa subespaço independente no embedding final. Fusion multi-atributo combina subespaços para score final de similaridade. Permite buscar "mesma silhueta, padrão diferente" ou "mesma estampa, silhueta diferente". ([Bhattacharya 2022](https://openaccess.thecvf.com/content/CVPR2022W/CVFAD/papers/Bhattacharya_DAtRNet_Disentangling_Fashion_Attribute_Embedding_for_Substitute_Item_Retrieval_CVPRW_2022_paper.pdf))
- **ASEN / ASEN++ (AAAI 2020 + TIP 2021)**: ResNet-50 + Attribute-aware Spatial Attention (localiza região relevante por atributo) + Attribute-aware Channel Attention (seleciona canais relevantes) + triplet loss attribute-specific. Em FashionAI, ASEN supera baselines (CSN) em ~5–10 pontos de MAP por atributo. **Pattern é atributo de primeira classe**. ([Ma 2020](https://arxiv.org/abs/2002.02814), [Dong 2021](https://arxiv.org/abs/2104.02429))
- **Jiao Duet (CVPR 2023, Amazon)**: backbone CNN + duas sub-redes acopladas (attribute branch com SCA-A/CCA-A; class branch com SCA-C/CCA-C) + multi-granularity loss + filtro multi-label (threshold τ=0,8 elimina ~94% das classes baixa likelihood). Trata interação atributo × classe explicitamente. ([Jiao 2023](https://openaccess.thecvf.com/content/CVPR2023/papers/Jiao_Learning_Attribute_and_Class-Specific_Representation_Duet_for_Fine-Grained_Fashion_Analysis_CVPR_2023_paper.pdf))
- **Tiered Deep Similarity Search (Manandhar ECCVW 2018)**: Attribute-Guided Metric Learning multitask. Introduz **tiers de similaridade** (idêntico → variação de marca → variação de atributo → estilo similar). Brand identity como tier explícito — modela "DNA Farm" naturalmente.

### Atributo × cluster de cliente (causalidade vs. correlação)

- **Generalized Causal Tree (Nandy et al., LinkedIn 2023)**: estimação de heterogeneous treatment effects para múltiplos tratamentos discretos/contínuos. Particiona conjuntamente espaço de covariates 𝒳 e espaço de tratamentos 𝒵. Honest splits. **Único método maduro** na lista para atacar "atributo X funciona em cluster A, não em B". Requer randomização real ou quasi-experiments. ([Nandy 2023](https://arxiv.org/abs/2202.02416)) **Limitações**: assume unconfoundedness e SUTVA; em retail puro sem A/B test, exige adaptação.
- **Outros métodos** (uplift via T-learner, S-learner, X-learner): documentados em literatura industrial mas sem implementação fashion-específica peer-reviewed na amostra.

### Features visuais derivadas além de tags

| Feature | Onde | Notas |
|---|---|---|
| FashionCLIP embedding | Chia 2022 | embedding 512-d treinado em 700K pares Farfetch |
| FashionKLIP + KG | Wang 2023 | VLP + ontologia de motifs |
| ASEN attribute embedding | Ma 2020 | subspace por atributo, attention espacial localizada |
| DAtRNet disentangled | Bhattacharya 2022 | cada atributo ocupa subspace independente |
| Self-supervised shape/texture/pattern/color | Kim ICCVW 2021 | sem labels — contrastive pretext tasks |
| DINOv2/v3 (geometry) | Oh-A-DINO 2025 | bom em geometria, **falha em surface cues** |
| Partial visual-semantic embedding | Shimizu CVPRW 2023 | alinhamento parcial para termos ambíguos |

### Integração com sinal externo de tendência

- **GTM-Transformer (cruzamento com Frente 1)**: Google Trends 52 semanas pré-launch, ablation mostra +1,5 p.p. WAPE.
- **FashionKLIP**: ontologia de motifs aprendida do próprio corpus.
- **Não encontrei na amostra**: paper que combine social listening (Pinterest, Instagram, runway) com features visuais de catálogo para predizer best-seller. Gap.

---

## Sub-frente — Estampa

### Como representar estampa autoral computacionalmente

1. **Embeddings visuais aprendidos**: FashionCLIP / FashionCLIP 2.0 (ViT-B/32 image encoder) é o ponto de partida public. Para prints autorais brasileiros, requer fine-tune sobre arquivo Farm. Out-of-the-box performance em DEEP (0,62 F1) é a mais baixa, indicando degradação em catálogo long-tail.
2. **Disentangled attribute embedding** (ASEN, DAtRNet, Jiao 2023): pattern ocupa subspace separado de color e shape. **Esta é a primitiva técnica direta** para "este print novo é variação de quê no arquivo?".
3. **Self-supervised attribute learning** (Kim ICCVW 2021): induz representações de shape/texture/pattern/color **sem labels explícitos** via pretext tasks. Solução de baixo custo de tagging para clusterizar 700 prints/ano.
4. **Counter-evidence (Oh-A-DINO 2025)**: CLIP, DINOv2, DINOv3 puros são bons em edge-derived geometry mas **falham em surface-level cues (color, material, texture)** — incluindo print. Solução proposta: VAE-regularized auxiliary latent. **Implicação**: usar fashion-CLIP/DINO out-of-the-box para julgar estampa autoral é frágil; precisa fashion-tuning ou regularização específica. ([Wagner 2025](https://arxiv.org/abs/2503.09867))

### Clusterização e classificação de estampa: novo dentro do DNA vs. fora do DNA

- **DAtRNet** + **ASEN** geram naturalmente "novelty score" de pattern controlando para silhueta e cor: cosine similarity entre embedding de pattern do candidato e centroides do arquivo histórico.
- **Tiered Similarity (Manandhar 2018)** modela explicitamente brand identity como tier — adaptável a "DNA Farm".
- **Self-supervised (Kim 2021)** evita custo de tagging humano para classificar prints novos.
- **Não encontrei**: paper que defina formalmente "on-DNA vs. off-DNA" como threshold quantitativo em embedding fashion. Gap.

### Estampa × performance: complexidade visual ↔ venda

- **Nenhum paper na amostra quantifica** densidade de motif, contraste, palette entropy, escala de motif → sell-through. Gap muito claro de pioneirismo. Os papers fazem retrieval de pattern, não atribuição causal de pattern complexity → demanda.
- **Hipótese testável** (não encontrada validada): printscanvas → métricas de complexidade computáveis (Shannon entropy de palette, gradient magnitude para densidade, scale-space para tamanho de motif) + regressão sobre sell-through controlando por silhueta/preço/canal.

### Estampa × mercado: BR vs. EUA

- **Nenhum paper público** sobre cross-cultural visual fashion preference que tenha aparecido na amostra Tier 1 ou 2. Trabalhos antropológicos sobre "branding de moda brasileira" existem (Academia.edu) mas não com modelagem quantitativa.
- Gap completo. Farm tem dados DTC dos dois mercados — posição única para publicar.

### Patentes Inditex / Amazon / Alibaba sobre análise de estampa/padrão

- **US11051571B2 (Levi Strauss, 2021)**: apparel design system com cost/allocation insights — **não cobre demand forecasting nem pattern recognition**. Tooling de design assistido por computador. Vendor patent claim sem evidência empírica. ([Patent](https://patents.google.com/patent/US11051571B2/en))
- **US9623578B1 (Amazon, 2017)**: on-demand apparel manufacturing — cobre customização de print por pedido e otimização de print-and-cut. **Não é AI/ML de demand forecast**. Vendor patent. ([Patent](https://patents.google.com/patent/US9623578B1/en))
- **Patentes Inditex / Alibaba sobre pattern analysis**: não apareceram entre os top resultados Tavily. Busca específica pode revelar mais — pendente.

---

## Tabela comparativa

| Técnica | Org / Ano | Task | Inputs | O que oferece para Farm |
|---|---|---|---|---|
| FashionCLIP 2.0 | Coveo + Farfetch / 2022 | representation | image-text Farfetch | embedding de partida; +8 p.p. F1 zero-shot vs. CLIP |
| FashionKLIP | Alibaba / 2023 | retrieval VLP+KG | image-text + KG | ontologia de motifs ancorada |
| DAtRNet | TCS / 2022 | substitute retrieval | imagem + atributos | pattern disentangled de cor/silhueta |
| ASEN / ASEN++ | ZJU + Alibaba / 2020-21 | fine-grained similarity | imagem + atributo query | attention espacial+canal por atributo; pattern first-class |
| Jiao Duet | Amazon / 2023 | retrieval+classif | imagem multi-label | atributo × classe explicitamente |
| Tiered Similarity | NTU / 2018 | hierarchical retrieval | imagem + cat/brand | brand identity como tier |
| Self-Supervised Attr | BU+MIT-IBM / 2021 | attribute learning | imagem (sem label) | shape/texture/pattern/color sem tags |
| Oh-A-DINO | Wagner / 2025 | object retrieval | imagem | counter-evidence: DINO/CLIP falham em surface |
| Generalized Causal Tree | LinkedIn / 2023 | uplift modeling | covariates × treatment | uplift por (atributo × cohort) |
| DVBPR | UCSD+Adobe / 2017 | recommendation | pixel + interaction | pixel beats tags; cGAN gera item |
| FashionAmbig Embed | Waseda+ZOZO / 2023 | retrieval termos ambíguos | imagem + text livre | partial alignment para "DNA Farm" tipo termo |
| DeepFashion | CUHK / 2016 | benchmark | 800K imagens, 1000 attr | base de fine-tune (cobertura genérica) |

---

## Fontes Tier 1 priorizadas (top 12)

1. Chia et al. *FashionCLIP* (Nature Sci Reports 2022) — https://www.nature.com/articles/s41598-022-23052-9
2. Wang et al. *FashionKLIP* (ACL Industry 2023) — https://aclanthology.org/2023.acl-industry.16.pdf
3. Bhattacharya et al. *DAtRNet* (CVPRW 2022) — https://openaccess.thecvf.com/content/CVPR2022W/CVFAD/papers/Bhattacharya_DAtRNet_Disentangling_Fashion_Attribute_Embedding_for_Substitute_Item_Retrieval_CVPRW_2022_paper.pdf
4. Ma et al. *ASEN* (AAAI 2020) — https://arxiv.org/abs/2002.02814
5. Dong et al. *ASEN++* (TIP 2021) — https://arxiv.org/abs/2104.02429
6. Jiao et al. *Attribute & Class Duet* (CVPR 2023) — https://openaccess.thecvf.com/content/CVPR2023/papers/Jiao_Learning_Attribute_and_Class-Specific_Representation_Duet_for_Fine-Grained_Fashion_Analysis_CVPR_2023_paper.pdf
7. Kim et al. *Self-Supervised Visual Attribute* (ICCVW 2021) — https://openaccess.thecvf.com/content/ICCV2021W/VIPriors/papers/Kim_Self-Supervised_Visual_Attribute_Learning_for_Fashion_Compatibility_ICCVW_2021_paper.pdf
8. Wagner & Harmeling *Oh-A-DINO* — counter-evidence — https://arxiv.org/abs/2503.09867
9. Nandy et al. *Generalized Causal Tree* (LinkedIn 2023) — https://arxiv.org/abs/2202.02416
10. Kang et al. *DVBPR* (ICDM 2017) — https://cseweb.ucsd.edu/~jmcauley/pdfs/icdm17.pdf
11. Manandhar *Tiered Fashion Similarity* (ECCVW 2018) — https://openaccess.thecvf.com/content_ECCVW_2018/papers/11131/Manandhar_Tiered_Deep_Similarity_Search_for_Fashion_ECCVW_2018_paper.pdf
12. Shimizu et al. *Fashion-Specific Ambiguous Expression* (CVPRW 2023) — https://openaccess.thecvf.com/content/CVPR2023W/CVFAD/papers/Shimizu_Fashion-Specific_Ambiguous_Expression_Interpretation_With_Partial_Visual-Semantic_Embedding_CVPRW_2023_paper.pdf

---

## Gaps onde a evidência é fraca ou inexistente

1. **Visual complexity de print ↔ sell-through**: zero papers públicos quantificam densidade/contraste/escala de motif/palette entropy → venda. **Pioneirismo limpo**.
2. **Cross-cultural visual preference BR vs. EUA**: zero papers Tier 1 na amostra. Farm tem ambos os mercados.
3. **Threshold formal "on-DNA vs. off-DNA"** em embedding fashion: nenhum paper define. Mecânica plausível existe (cosine similarity vs. centroides) mas operacionalização é gap.
4. **SHAP/feature attribution em forecast fashion-específico**: literatura retail genérica existe mas amostra Tier 1 fashion não.
5. **Causal uplift fashion-específico**: GCT da LinkedIn é genérico; nenhuma adaptação fashion publicada.
6. **Patentes Inditex/Alibaba sobre pattern**: não retornaram em busca Tavily — pode haver mas não foi encontrado nesta passada.

---

## Aplicação ao caso Farm

**Caminhos com payoff documentado:**

1. **Fine-tune FashionCLIP / FashionCLIP 2.0 sobre arquivo Farm** para gerar embedding fashion-tunado próprio. Considerar VAE-regularized variant (lição de Oh-A-DINO 2025) para garantir que surface cues (textura, padrão) não se percam.
2. **Adaptar ASEN ou DAtRNet** para tratar pattern como atributo disentangled de primeira classe. Benefícios: similaridade "só de estampa controlando para silhueta/cor", clusterização natural de DNA, novelty score quantitativo. Requer treino sobre arquivo + tagging consistente (ASEN exige labels; Kim 2021 self-supervised se tagging humano for caro).
3. **Pipeline causal de uplift por (atributo × customer cohort) usando Generalized Causal Tree** (LinkedIn). Tratar print/atributo como "treatment", customer cohort como features pré-tratamento. Requer randomização real ou quasi-experimental design — não trivial em buying retroativo, mas viável em pré-coleção via teste A/B de exposição.
4. **Tiered Similarity hierárquica** com brand identity como tier explícito — modelagem direta de "DNA Farm" como restrição.
5. **DVBPR para recommendation visual** — ponto de partida de uso pixel-direto, com cGAN opcional para "design assistido por gosto do cliente".

**Onde a Farm pode ser pioneira (Frente 3):**

1. **Visual complexity metrics → sell-through**: definir e validar conjunto de métricas (palette entropy, gradient magnitude, motif scale, color contrast ratio) e regredir contra venda controlando por silhueta/preço/canal. Não há equivalente público.
2. **Cross-cultural visual preference BR vs. EUA**: uplift de cluster brasileiro vs. norte-americano por (atributo visual × estampa). Posição única.
3. **On-DNA vs. off-DNA threshold operacional**: definir cosine similarity threshold em embedding fashion-tunado próprio + protocolo de calibração com curadoria humana.
4. **Embedding fashion-tunado em arquivo brasileiro print-heavy** — não existe equivalente público, é asset defensável.

**Cuidados explícitos:**

- Não usar CLIP/DINO out-of-the-box para julgar estampa (Oh-A-DINO 2025: surface cues são frágeis sem fashion-tuning ou regularização).
- ASEN/DAtRNet exigem labels de atributo limpos no treino — qualidade do tagging interno é gargalo.
- Causal uplift exige randomização ou quasi-experiments — sem isso, fica em correlacional. Definir protocolo de exposição experimental antes de prometer atribuição causal.
- Patentes Levi/Amazon na lista cobrem **tooling/manufatura**, não previsão. Não confundir patent claim com state-of-art em demand forecast.
