# Síntese Cruzada — Dossiê Farm IA/Buying

> **Nota de uso**: este documento integra as seis frentes. Não repete os findings — cita-os por referência. Foco: convergências, dependências, gaps compartilhados, sequência de implementação.

---

## 1. A estrutura do problema

O problema de buying em moda DTC premium é um problema de **estimação de demanda sob cold start absoluto com externalidades intra-coleção**. A literatura divide esse problema em três corpos que raramente se falam:

| Corpo | Onde aparece | O que trata bem | O que ignora |
|---|---|---|---|
| OR / choice models | Frente 1 | Canibalização cross-SKU, substituição assimétrica | Sinal visual pré-lançamento |
| ML/DL multimodal | Frentes 1, 3 | Estimação por similaridade visual+atributo+tendência | SKUs são independentes por construção |
| CRM / customer analytics | Frentes 4, 5 | Segmentação de demanda por cohort de cliente | Loop aberto: não desce a SKU individual |

Nenhum paper público fecha os três corpos em um único sistema. Essa lacuna define o espaço técnico que a Farm tem para ocupar.

---

## 2. Convergências entre frentes

### 2.1 O sinal visual é necessário mas não suficiente

Frentes 1 e 3 convergem: embeddings fashion-tunados (FashionCLIP +8 p.p. F1 zero-shot) superam tags categóricas e são o backbone defensável para cold start por similaridade. **Mas** Oh-A-DINO 2025 (Frente 3) demonstra que CLIP/DINO puros falham em surface cues (textura, padrão, cor) — exatamente a primitiva relevante para prints autorais. FashionCLIP precisa de fine-tune sobre o arquivo Farm para ser confiável em estampas.

O GTM-Transformer (Frente 1) acrescenta Google Trends 52 semanas ao sinal visual (+1,5 p.p. WAPE, -17% erro de inventário). Frente 4 confirma o poder preditivo de Google Trends via metodologia independente (DNNAR -28% vs. ARIMA). **Sinal redundante positivo**: GT é componente validado por dois corpos de literatura independentes.

### 2.2 Canibalização é o buraco negro de todos os modelos ML

Frentes 1 e 3 são unânimes: GTM-T, Zalando Transformer, ASEN, DAtRNet, FashionCLIP — todos modelam SKUs como independentes. A Zalando documenta explicitamente essa limitação nos seus 1,6 M artigos. O único modelo ML com substitute edges explícitas é o Amazon GNN (Frente 1) — vendor-only, sem peer review.

A literatura OR (Locational Choice, Nested Logit, DAC — Frente 1) resolve canibalização com rigor teórico mas não usa sinal visual. A Farm precisa construir a ponte entre os dois corpos — ela não existe publicada.

### 2.3 O cliente tem mais informação que o produto

Frentes 4 e 5 convergem em que o CRM da Farm já contém sinais acionáveis antes de qualquer venda:
- **Segmentação por recência + Markov chain** projeta receita por cohort 6/12 meses → índice de profundidade de buying por categoria (DiVA Halmstad)
- **Fashion innovativeness score inferível de comportamento** (compra na 1ª semana do drop, proporção de trend vs. básicos) → identifica early adopters sem survey (extensão de Morisada et al.)
- **Google Trends por categoria/cor** já disponível para BR + EUA — Farm tem dois mercados onde nenhuma marca análoga publica comparação (Frente 4, Frente 6)
- **Wishlists/favoritos pré-lançamento** → sinal de demanda específica por SKU; sem paper validando o pipeline completo, mas lógica é direta (Frente 4)

O gap: nenhum desses sinais foi conectado a **profundidade de buying por SKU individual** na literatura. O CRM prediz tamanho de cohort; não prediz quanto desse cohort vai querer qual vestido específico do próximo drop.

### 2.4 LLM personas funcionam para screening, não para previsão

Frente 2 é a frente de maior risco e menor evidência verificada para o caso Farm. A conclusão cruzada com Frentes 4 e 5:
- SSR method (Maier et al.) atinge KS=0.88 com distribuições humanas — **quando** persona é derivada de dados reais (CRM) e avaliação é em nível de distribuição populacional, não indivíduo
- Das Man effect (Li et al.) apaga exatamente os early adopters de moda que definem sucesso de uma coleção fashion-forward — coincide com o segmento de maior CLV identificado em Frente 5 (Morisada: fashion innovativeness β>0)
- A persona LLM pode ser útil para screening de volume (eliminar peças com apelo claramente baixo), não para identificar winners de nicho

**Intersecção crítica Frente 2 × Frente 5**: o segmento de alto CLV da Farm é exatamente o segmento que LLMs não representam bem. Usar persona LLM para validar peças de trend direciona para o "cliente médio" — o oposto do que a marca quer.

### 2.5 Nenhuma marca análoga publicou o que Farm precisa construir

Frente 6 fecha o loop de benchmarking com um finding negativo útil: o espaço "DTC premium feminina, coleções sazonais curtas, sistema de buying com ML, métricas verificadas" está vazio. Aritzia é a marca mais análoga e seu case é Google Ads, não forecasting. Stitch Fix tem a arquitetura mais madura publicada (merch nodes) mas o modelo de negócio é incomparável (subscription box, sem cold start de coleção sazonal).

Implicação: a Farm não tem benchmark externo para calibrar ganhos esperados. O horizonte de comparação relevante é interno: erro atual de buying, taxa de markdown, profundidade média vs. sell-through por categoria.

---

## 3. Mapa de dependências técnicas

```
[Arquivo Farm 700 prints/ano]
        ↓
[Fine-tune FashionCLIP sobre prints BR]     [Google Trends BR+EUA por categoria/cor]
        ↓                                            ↓
[Embedding fashion-tunado farm-specific]     [DNNAR signal pré-launch]
        ↓                                            ↓
        └────────────── [GTM-Transformer style] ─────┘
                                ↓
                   [Demanda estimada por SKU (cold start)]
                                ↓
        ┌───────────────────────┴───────────────────────┐
        ↓                                               ↓
[CRM: segmentação RFM + Markov chain]     [Locational Choice / DAC / Nested Logit]
[cohort size → categoria demand index]    [elasticidade cruzada intra-grupo visual]
        ↓                                               ↓
        └────────────── [Demand × Cannibalization] ─────┘
                                ↓
              [Profundidade de buying por SKU + otimizador LP]
                                ↓
               [Validação: sell-through real 30/60 dias]
```

Cada etapa tem literatura de suporte. Nenhuma integração de ponta a ponta existe publicada.

---

## 4. Ranking de prioridade por evidência × impacto

| Iniciativa | Frente(s) | Evidência verificada | Impacto esperado | Complexidade |
|---|---|---|---|---|
| Fine-tune FashionCLIP + pipeline de embedding | 3 | Alta (Nature, +8 p.p. F1) | Alto (backbone de tudo) | Média |
| Google Trends SSA+NNAR (DNNAR) por categoria/cor | 1, 4 | Alta (dois papers independentes) | Médio-alto | Baixa |
| Segmentação RFM + Markov chain no CRM | 5 | Alta (5,77 M transações, dataset real) | Alto (calibra profundidade por categoria) | Média |
| Locational Choice / DAC para canibalização intra-coleção | 1 | Alta (OR peer-reviewed) | Alto (gap não coberto por ML) | Alta |
| Fashion innovativeness score derivado de CRM | 5 | Média (comportamento como proxy; sem validação direta) | Alto (identifica early adopters sem survey) | Média |
| Disentangled pattern embedding (ASEN/DAtRNet) para prints | 3 | Alta (CVPR/AAAI peer-reviewed) | Alto (farm-específico) | Alta |
| LLM persona screening via SSR + CRM anchor | 2 | Média (KS=0.88, mas Das Man para nicho) | Médio (útil para triagem, perigoso para winners) | Baixa |
| Pipeline wishlist → buying depth | 4 | Baixa (lógica clara, sem paper validando loop completo) | Alto se validado | Baixa |
| Visual complexity metrics (palette entropy, etc.) → sell-through | 3 | Inexistente (pioneirismo puro) | Potencialmente alto | Média |
| LLM persona vs. sell-through real (benchmark interno) | 2 | Inexistente (pioneirismo) | Alto acadêmico | Baixa |

---

## 5. Sequência de implementação sugerida

### Fase 0 — Dados e representação (pré-requisito de tudo)
1. **Audit do arquivo de prints**: quantos SKUs com imagem limpa, com atributos tagueados, com histórico de sell-through? Qualidade de tagging é gargalo de Frente 3.
2. **Fine-tune FashionCLIP** sobre catálogo Farm histórico (imagem + metadados). Usar VAE-regularized variant para preservar surface cues (lição Oh-A-DINO). Output: embedding farm-específico 512-d.
3. **Audit do CRM**: recência/frequência/valor disponíveis? Inter-purchase intervals calculáveis? Fashion innovativeness inferível (compras na 1ª semana de drop)?

### Fase 1 — Sinal pré-launch (ganho rápido, sem OR)
4. **DNNAR para Google Trends** por categoria/cor/estampa-cluster. Pipeline SSA denoising + NNAR. Zero custo de dado, ~28% ganho sobre baseline simples.
5. **GTM-Transformer minimal** (imagem + metadados + GT): estimar demanda por SKU novo antes de qualquer venda. Baseline de comparação: erro atual de compra por comprador.

### Fase 2 — Estrutura de cliente e canibalização
6. **Segmentação RFM + Markov chain**: 5 segmentos, matriz de transição semestral, projeção de receita por cohort. Output: índice de profundidade de buying por categoria.
7. **Agrupamento de SKUs por coeficientes de demanda** (DAC-style): estimar cross-elasticidade intra-grupo para coleções passadas. Quantificar: "em drops anteriores, quando tinha 2+ vestidos florais, qual foi o efeito de canibalização observado?".

### Fase 3 — Integração e otimizador
8. **Locational Choice Model** sobre espaço de atributos + embedding farm-específico. Input: posição de cada SKU do drop no espaço de atributos. Output: demanda esperada ajustada por similaridade ao portfólio existente.
9. **Otimizador LP** de profundidade: dado budget de buying, maximizar receita esperada sujeito a canibalização modelada.

### Fase 4 — Validação e pioneirismo
10. **Benchmark LLM persona vs. sell-through real**: implementar pipeline SSR com persona derivada do CRM Farm → comparar output de persona com sell-through 30 dias. Publicar resultado — não existe equivalente público.
11. **Visual complexity metrics → sell-through**: medir palette entropy, gradient magnitude, motif scale para prints passados → regressão contra sell-through controlando por silhueta/preço/canal. Não existe equivalente público.
12. **Cross-cultural BR vs. EUA**: comparar preferências de atributo visual entre os dois mercados usando o mesmo embedding. Posição única.

---

## 6. Gaps compartilhados entre frentes

Estes gaps aparecem em múltiplas frentes e definem o fronteira do estado da arte:

1. **Cold start + canibalização em modelo único**: gap central de Frente 1, confirmado pela ausência de OR com sinal visual. Toda a literatura atual força escolha entre um e outro.

2. **CRM segmentation → SKU-level buying depth**: gap de Frente 5, confirmado por Frente 4 (revisão sistemática 2026 da JTAER: "nenhum paper fecha esse loop"). O CRM prediz tamanho de cohort, não demanda por SKU específico.

3. **LLM personas para early adopters de moda**: gap de Frente 2, intersecção com Frente 5 (high-CLV clients = fashion innovators = os menos representados por personas LLM). Problema estrutural, não de escala de modelo.

4. **Print visual → sell-through causal**: gap de Frente 3. Nenhum paper quantifica complexidade visual de estampa → demanda. Farm tem arquivo e dados de dois mercados.

5. **Benchmark público de DTC premium sazonal com ML**: gap de Frente 6. O espaço está vazio. Farm pode ser a primeira a publicar resultados verificados.

---

## 7. Riscos sistêmicos

| Risco | Frente | Natureza | Mitigação |
|---|---|---|---|
| Qualidade de tagging de atributos | 3 | Gargalo técnico de dados | Audit antes de qualquer treino; Kim 2021 self-supervised como fallback |
| Das Man em personas LLM apaga early adopters | 2 | Risco de viés sistêmico | Usar persona apenas para screening; validar cada output vs. curadoria humana |
| Amazon GNN substitute edges: vendor-only | 1 | Risco de replicabilidade | Construir grafo de substitutos internamente via embedding farm-específico; DAC como alternativa peer-reviewed |
| Overfitting de sinal GT a marcas grandes | 1, 4 | Volume de busca baixo para SKU-nível | Operar em nível de categoria/cor/cluster, não SKU individual |
| Aritzia "AI buying" confusão com "AI mídia" | 6 | Risco de benchmark errado | Sem benchmark externo verificável; usar baseline interno como referência |
| Frente 2 magnitude A/B 10-30x inflada (PAARS) | 2 | Risco de overestimation | Nunca usar persona LLM para predição numérica de sell-through; só direção qualitativa |

---

## 8. A proposta de valor da Farm como pesquisadora

O dossiê revela que a Farm tem uma posição genuinamente única para contribuir à literatura:

1. **Dataset único**: 700 prints autorais/ano, DTC BR + EUA, CRM com histórico de compra por cohort, dados de sell-through por drop. Nenhum dataset público combina esses quatro elementos.

2. **Problema de pesquisa original**: cold start de coleção simultânea com canibalização intra-drop, informado por CRM de marca premium de médio porte. Não é Stitch Fix (subscription), não é Zalando (marketplace de escala), não é Aritzia (sem dados públicos).

3. **Contribuições possíveis**:
   - Primeiro pipeline verificado de "CRM segmentation → buying depth por SKU" em moda DTC premium
   - Primeiro benchmark de "LLM persona vs. sell-through real" em moda premium brasileira
   - Primeiras métricas de complexidade visual de estampa correlacionadas com sell-through
   - Primeiro estudo cross-cultural BR vs. EUA de preferência visual em moda premium DTC

---

## 9. Referências cruzadas por frente

| Frente | Título | Conteúdo |
|---|---|---|
| [Frente 1](frente1.md) | Cold Start de Coleção e Canibalização Cross-SKU | OR + ML, GTM-T, Locational Choice, DAC, GNN |
| [Frente 2](frente2.md) | Agentes-Persona como Críticos Sintéticos | LLM personas, SSR, PAARS, Das Man effect |
| [Frente 3](frente3.md) | Atributos × Performance + Sub-frente Estampa | FashionCLIP, ASEN, DAtRNet, Oh-A-DINO |
| [Frente 4](frente4.md) | Customer Research Integrado ao Buying | Google Trends DNNAR, NPS market-wide, COP-HGNN, NLP pipeline |
| [Frente 5](frente5.md) | CRM-Driven Assortment | RFM + Markov, CLV latent class, Buy It Again, ASOS 36 clusters |
| [Frente 6](frente6.md) | Benchmark de IA/ML em Marcas Farm-Análogas | Stitch Fix, URBN, Aritzia, Ganni, Reformation, Sézane |
