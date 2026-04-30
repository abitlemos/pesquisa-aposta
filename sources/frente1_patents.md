# Patentes — Frente 1 (Cold Start, Atributos Visuais, Canibalização)

Busca realizada 2026-04-27. Fontes: Google Patents, FreePatentsOnline, Espacenet.

## Resultados por empresa-alvo

### Inditex (Zara)
**Resultado: nenhuma patente US de IA/ML acessível.**
Portfolio US tem apenas 6 patentes (design, química, têxtil). Filing de IA parece ser via EPO/OEPM (Espanha) — base inacessível nessa rodada. Estratégia provável: segredo industrial, não patente.

### Alibaba
**Resultado: nenhuma patente US de fashion AI surfaçou.**
Trabalho técnico em moda publicado como papers acadêmicos (DAMO Academy, AAAI, WWW), não patentado nos EUA. Único registro próximo: CN113449135B — geração de imagens condicionada em "style requirement" de dados de comportamento de usuário (texto parcial não recuperável).

---

## Patentes de terceiros — alta relevância para a Frente 1

### Blue Yonder / JDA Software

**US 11,449,882** — *"Assortment planning with interactive similarity and transferable demand visualization"*
- Assignee: Blue Yonder Group, Inc. | Filed: 2021-04-26 | Issued: 2022-09-20
- Técnica: PCA sobre atributos de produto para espaço 2D; similaridade = % de atributos compartilhados; **"transferable demand links"** modelam como vendas migram entre SKUs quando produtos são adicionados/removidos do sortimento.
- **Relevância direta**: modela canibalização cross-SKU como transferência de demanda — ferramenta de what-if para novos produtos pré-lançamento por similaridade de atributos.

**US 12,248,948** — *"Integrating social trends in assortment planning"*
- Assignee: JDA Software Group, Inc. | Filed: 2019-04-23 | Issued: 2025-03-11
- Técnica: CNN converte imagens de redes sociais (Pinterest, Instagram) em atributos de produto; computa "social affinity score" por recência, relevância e similaridade visual; atualização contínua.
- **Relevância**: detecção de tendências visuais pré-lançamento a partir de sinal externo — complementar ao sinal de GT do GTM-Transformer.

**US 12,211,253** — *"Visual attribute recognition"*
- Assignee: Blue Yonder Group, Inc. | Filed: 2021-04-26 | Issued: 2025-01-28
- Técnica: Cascading dual-CNN — Faster R-CNN (VGG-16) para localização → multi-label CNN para predição de atributos por produto. Transfer learning ImageNet.
- **Relevância**: extração automática de atributos a partir de imagem — base para qualquer pipeline de cold-start por atributo.

### IBM Watson

**US 10,755,229 / US 10,891,585** — *"Cognitive fashion-ability score driven fashion merchandising acquisition"*
- Assignee: IBM | Filed: 2018-04-11 | Issued: 2020 / 2021
- Técnica: CNNs extraem vetores N-dimensionais de "f-score" por imagem; CNN separada por categoria de vestuário; f-scores discretizados via clustering; forecasts por grupo de f-score; modela **interplay de demanda entre grupos** (ex: sapatos pretos ↑ → sapatos azul-marinho ↓).
- **Relevância**: é o único patent IBM que modela canibalização entre grupos de atributo visuais. Novo produto: pontuado via f-score sem histórico → demanda estimada pelo grupo.

### Cognira LLC

**US 20220245572** — *"Lifecycle forecasting and management of products"*
- Assignee: Cognira LLC | Filed: 2020-06-05 | Published: 2022-08-04
- Técnica: Dois modelos: (1) Lifecycle Shape Engine — clustering de curvas de demanda históricas em arquétipos; (2) Sales Volume Engine — DL sobre atributos (cor, material, localização, sentimento) de imagens e descrições. Forecast = Arquétipo × Estimativa de Volume.
- **Relevância direta**: cold start via match de atributos a arquétipos históricos de curva de demanda; explicitamente projetado para ciclos de vida curtos/imprevisíveis — caso fashion.

### Walmart Apollo

**US 20260017677** — *"Forecasting sales data of new store items"*
- Assignee: Walmart Apollo, LLC | Filed: 2024-07-11 | Published: 2026-01-15
- Técnica: DNN hierárquico com dois pathways — (1) sales interactions (dense layers); (2) store-item interactions (embedding layers); merge para previsão final.
- **Relevância**: cold start via feature-based transfer de produtos sem histórico.

### Omnious Co., Ltd.

**US 20240037912** — *"Method for analyzing fashion attributes of image data group"*
- Assignee: Omnious Co., Ltd. (Korea) | Filed: 2023-06-22 | Published: 2024-02-01
- Técnica: Modelo de classificação de atributos fashion: categoria, cor, material, fit, **print**, style, shape, detalhe, decote, manga. Análise estatística de distribuição de atributos em coleções de imagens.
- **Relevância**: único patent com "print" como classe de atributo explícita — diretamente relevante para análise de estampas Farm.

### Incogna Inc.

**US 20240281834** — *"Image processing for trend forecasting"*
- Assignee: Incogna Inc. | Filed: 2024-04-15 | Published: 2024-08-22
- Técnica: Gabor filter + Cellular Neural Networks para extração de tokens visuais; "trendsetter adoption %" vs. "mainstream adoption %" para classificação de estágio de tendência; calibração vs. dados de inventário de varejo.
- **Relevância**: mais detalhado tecnicamente na análise visual para previsão de tendência; classifica estado da tendência antes de pico de demanda.

### KR inventor (US 11,922,443)

**US 11,922,443** — *"Method for predicting demand using visual schema of product"*
- Priority: KR 10-2020-0111669 (2020-09-02) | Filed US: 2021-08-31 | Issued: 2024-03-05
- Técnica: Atributos visuais (cores, padrões, dimensões) digitalizados como séries de forma de onda; clustering de produtos por padrão visual → mapa de conectoma atributo-atributo; neural network prediz demanda via scoring de combinações de atributos.
- **Relevância**: abordagem original de transformar schema visual em séries temporais para demanda — inclui "padrões" como dimensão quantificável.

---

## Papers relevantes identificados (não patenteados)

1. **MuQAR (arXiv:2204.04014)** — Forecasting multimodal para novos produtos fashion; combina visual + categórico + textual; usa séries temporais de atributos como proxy de cold start; testado em VISUELLE. Diretamente relevante para cold start de design novo.
2. **Fashion Forward (Al-Halah et al., ICCV 2017, arXiv:1705.06394)** — Forecasting de tendências visuais via 80 K produtos Amazon × 6 anos; demonstra que análise visual supera texto/metadados em tendência.
3. **Zalando Fashion DNA (arXiv:1609.02489)** — Embeddings de artigo via tags + imagens; produto × cliente = probabilidade de compra; resolve cold start sem histórico de vendas.
4. **Singh et al. 2019 (arXiv:1907.01960)** — Inferência de quais atributos de roupa/calçado dirigem demanda em escala; modelos generalizados para combinações de atributos novos.

---

## Conclusão

- **Inditex e Alibaba**: sem patentes US acessíveis em IA de moda — espaço aberto para a Farm publicar/patentear.
- **Blue Yonder US11449882 é a patente mais próxima do problema de canibalização pré-lançamento** — transferable demand links por similaridade de atributo.
- **IBM US10755229 é a patente mais próxima de cold start visual + cross-group cannibalization** — f-score clustering + interplay entre grupos de demanda.
- **Omnious US20240037912 é o único patent com "print" como classe explícita** — referência para pipeline de análise de estampa.
- **Lacuna clara**: nenhuma patente encontrada integra sinal visual pré-lançamento (multimodal, Google Trends) + modelagem de substituição cross-SKU para lançamentos simultâneos — exatamente o problema da Farm.
