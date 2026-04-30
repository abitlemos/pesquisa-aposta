# Plano de Apresentação — Pesquisa-Aposta Farm

> Plano slide-a-slide para deck executivo (PT-BR). Cada slide tem: **título**, **mensagem-chave** (a frase que o leitor deve sair lembrando), **conteúdo** (o que aparece no slide) e **fonte** (onde no dossiê isso está). Toda métrica citada vem do dossiê — nada é estimado.

**Audiência:** liderança Farm (buying, planejamento, dados).
**Duração-alvo:** 25–30 min de fala + Q&A.
**Total:** 24 slides organizados em 5 atos.

---

## Ato I — Enquadramento (slides 1–4)

### Slide 1 — Capa
- **Mensagem-chave:** posicionar o documento.
- **Conteúdo:**
  - Título: *Pesquisa-Aposta — IA aplicada ao buying de moda DTC premium*
  - Subtítulo: *Síntese de 6 frentes de pesquisa + plano de implementação em 4 fases*
  - Data, autor, status (v1, abril 2026)

### Slide 2 — O que está em jogo
- **Mensagem-chave:** buying é estimação de demanda sob cold start absoluto com canibalização cross-SKU.
- **Conteúdo:**
  - Definição em 1 frase: a cada drop, o comprador decide *quais SKUs* e *em que profundidade* comprar — antes de qualquer venda — sabendo que SKUs do mesmo drop competem pela mesma cesta de cliente
  - 3 perguntas que o sistema precisa responder: (1) quanto cada SKU vai vender em vácuo? (2) quanto um SKU rouba do outro? (3) como aloco budget sob essas duas restrições?
- **Fonte:** sintese_cruzada §1; frente1 §"Aplicação ao caso Farm"

### Slide 3 — O que o dossiê cobre
- **Mensagem-chave:** seis frentes mapeiam o problema; uma síntese cruzada aponta o caminho.
- **Conteúdo:** lista das 6 frentes em uma linha cada
  1. Cold start de coleção e canibalização cross-SKU
  2. Agentes-persona LLM como críticos sintéticos
  3. Atributos × performance + sub-frente estampa
  4. Customer research integrado ao buying
  5. CRM-driven assortment
  6. Benchmark de IA/ML em marcas Farm-análogas
- **Fonte:** sintese_cruzada §9

### Slide 4 — Como ler este deck
- **Mensagem-chave:** o deck não repete os findings; ele tira conclusões.
- **Conteúdo:** roteiro em 5 atos: enquadramento → diagnóstico → arquitetura → roadmap → posição estratégica

---

## Ato II — Diagnóstico (slides 5–10)

### Slide 5 — Três corpos de literatura que não se falam
- **Mensagem-chave:** o problema da Farm está partido entre OR, ML/DL e CRM analytics; nenhum corpo, sozinho, resolve.
- **Conteúdo:** tabela com 3 colunas
  | Corpo | Trata bem | Ignora |
  |---|---|---|
  | OR / choice models | Canibalização, substituição assimétrica | Sinal visual pré-launch |
  | ML/DL multimodal | Similaridade visual+atributo+tendência | SKUs como independentes |
  | CRM / customer analytics | Demanda por cohort de cliente | Não desce a SKU individual |
- **Fonte:** sintese_cruzada §1

### Slide 6 — O número que define o gap
- **Mensagem-chave:** zero papers públicos integram os três corpos.
- **Conteúdo:** *big number* "0" + caption "publicações que fecham OR de canibalização + ML multimodal + CRM em um único sistema de buying"
- **Fonte:** sintese_cruzada §1

### Slide 7 — Convergência 1: sinal visual é necessário, não suficiente
- **Mensagem-chave:** FashionCLIP é o backbone certo; CLIP genérico não basta para prints autorais.
- **Conteúdo:**
  - FashionCLIP 2.0 (Nature 2022): F1 zero-shot 0,83 vs. 0,73 CLIP genérico (+8 p.p.)
  - Oh-A-DINO 2025: CLIP/DINO puros falham em surface cues (textura, padrão, cor)
  - GTM-Transformer (arXiv 2024): imagem + metadados + Google Trends 52sem → −1,5 p.p. WAPE, −17% erro de inventário (US$ 3,24 M vs. US$ 3,92 M sobre US$ 12 M de mercado)
  - DNNAR (Frente 4): −28% erro vs. ARIMA usando GT
- **Implicação:** fine-tune de FashionCLIP sobre catálogo Farm é pré-requisito; CLIP cru não captura o que distingue a marca
- **Fonte:** frente1 §"sinais pré-lançamento"; sintese_cruzada §2.1

### Slide 8 — Convergência 2: canibalização é o buraco negro do ML
- **Mensagem-chave:** todo modelo ML público trata SKUs como independentes; só o OR resolve canibalização — e não usa sinal visual.
- **Conteúdo:**
  - GTM-T, Zalando Transformer (1,6 M artigos), ASEN, DAtRNet, FashionCLIP — todos independentes
  - Único ML com substitute edges é Amazon GNN (+25% cold-start) — vendor-only, sem peer review
  - OR resolve: Locational Choice (Fisher & Vaidyanathan 2014), Nested Logit (Gallego & Topaloglu 2014), DAC (Cohen et al. 2022)
  - A ponte OR ↔ visual não existe publicada
- **Fonte:** frente1 tabela comparativa; sintese_cruzada §2.2

### Slide 9 — Convergência 3: o cliente tem mais informação que o produto
- **Mensagem-chave:** o CRM da Farm já contém sinais acionáveis antes de qualquer venda — mas a literatura não conecta CRM a profundidade por SKU.
- **Conteúdo:**
  - RFM + Markov chain projeta receita por cohort 6/12 meses → índice de profundidade por categoria (DiVA Halmstad, 5,77 M transações)
  - Fashion innovativeness inferível de comportamento (compra na 1ª semana, share trend vs. básico) — Morisada et al.
  - Google Trends BR + EUA por categoria/cor disponível
  - Wishlists/favoritos pré-launch sinalizam demanda específica — sem paper validando o pipeline completo
- **Gap explícito:** revisão sistemática 2026 da JTAER confirma — nenhum paper fecha "CRM segmentation → SKU-level buying depth"
- **Fonte:** sintese_cruzada §2.3, §6.2

### Slide 10 — Convergência 4: LLM personas são para screening, não para previsão
- **Mensagem-chave:** persona LLM apaga exatamente o cliente que importa para a Farm.
- **Conteúdo:**
  - SSR method (Maier et al.): KS=0,88 vs. distribuições humanas — quando persona é derivada de CRM real e a avaliação é populacional
  - Das Man effect (Li et al.): LLMs apagam early adopters de moda
  - Esses early adopters coincidem com o segmento de maior CLV (β fashion innovativeness > 0, Morisada)
  - Risco PAARS: magnitude de A/B em LLM pode ser 10–30× inflada vs. real
- **Uso seguro:** triagem de volume e direção qualitativa; **nunca** predição numérica de sell-through
- **Fonte:** sintese_cruzada §2.4

---

## Ato III — Arquitetura proposta (slides 11–14)

### Slide 11 — Pipeline alvo (visão única)
- **Mensagem-chave:** seis blocos, cada um com literatura peer-reviewed; integração end-to-end é o que ninguém publicou.
- **Conteúdo:** diagrama de fluxo (manter o ASCII do dossiê ou redesenhar como blocos):

  ```
  Arquivo Farm ──► Fine-tune FashionCLIP ──► Embedding 512-d
  Google Trends BR+EUA ──► SSA + NNAR ──► Sinal pré-launch
                       ↘                ↙
                 GTM-Transformer style
                          ↓
                Demanda estimada por SKU
                          ↓
              ┌───────────┴────────────┐
       CRM (RFM + Markov)      Locational Choice / DAC
              ↓                       ↓
              └─── Demand × Cannib ────┘
                          ↓
                Otimizador LP de profundidade
                          ↓
                Validação: sell-through 30/60d
  ```
- **Fonte:** sintese_cruzada §3

### Slide 12 — Sinal pré-launch é redundante positivo
- **Mensagem-chave:** Google Trends é validado por dois corpos independentes de literatura — risco baixo de falso positivo.
- **Conteúdo:** ablação GTM-T (−1,5 p.p. WAPE) + DNNAR independente (−28% vs. ARIMA) → mesmo sinal, dois métodos diferentes, mesma conclusão
- **Fonte:** frente1 tabela "sinais pré-lançamento"; frente4 (DNNAR)

### Slide 13 — A canibalização é resolvível, mas não com ML puro
- **Mensagem-chave:** OR é onde está a evidência; a Farm tem que importar OR para dentro do stack ML.
- **Conteúdo:**
  - Locational Choice: demanda transfere para o produto disponível mais similar no espaço de atributos
  - Nested Logit: agrupa em ninhos; substituição assimétrica intra-ninho
  - DAC (Cohen 2022): agrupa por similaridade de coeficientes de demanda, não só de features
  - Caro & Gallien 2007: fundação dinâmica para sortimento de fast fashion (Zara)
- **Fonte:** frente1 §"canibalização e substituição"

### Slide 14 — Por que isso é construtível na Farm
- **Mensagem-chave:** todo dado de input está dentro de casa.
- **Conteúdo:** matriz "sinal × disponibilidade Farm"
  - Imagem de print: 700/ano, arquivo histórico — disponível
  - Metadados estruturados (cor, tecido, silhueta) — disponível, qualidade a auditar
  - Google Trends BR + EUA — público
  - Histórico CRM (recência/frequência/valor) — disponível
  - Sell-through por drop — disponível
- **Fonte:** sintese_cruzada §8

---

## Ato IV — Roadmap (slides 15–20)

### Slide 15 — Plano em 4 fases (overview)
- **Mensagem-chave:** entrega de valor incremental; cada fase tem critério de saída antes da próxima.
- **Conteúdo:** linha do tempo com 4 fases e o output objetivo de cada uma:
  - Fase 0: representação de dados pronta
  - Fase 1: score pré-launch por SKU
  - Fase 2: índice de profundidade por categoria + canibalização medida
  - Fase 3: profundidade por SKU otimizada com canibalização
  - Fase 4: validações + contribuições publicáveis

### Slide 16 — Fase 0: dados e representação
- **Mensagem-chave:** a fase mais barata e a que destrava tudo o resto.
- **Conteúdo:**
  - Audit do arquivo de prints (qualidade de tagging é gargalo de Frente 3)
  - Fine-tune FashionCLIP sobre catálogo Farm; usar VAE-regularized para preservar surface cues (lição Oh-A-DINO)
  - Output: embedding farm-específico 512-d
  - Audit do CRM: RFV, inter-purchase intervals, fashion innovativeness inferível
- **Critério de saída:** embedding entregando recuperação visual coerente em 90%+ de queries internas; CRM com RFV calculável para 100% da base ativa
- **Fonte:** sintese_cruzada §5 Fase 0

### Slide 17 — Fase 1: sinal pré-launch
- **Mensagem-chave:** valor antes de mexer em OR — entrega em ~1 ciclo de coleção.
- **Conteúdo:**
  - DNNAR para Google Trends por categoria/cor/cluster de estampa (SSA + NNAR)
  - GTM-Transformer minimal: imagem + metadados + GT → demanda por SKU novo
  - Baseline de comparação: erro atual de compra por comprador
- **Critério de saída:** redução mensurável de erro vs. baseline interno em 1 drop completo
- **Fonte:** sintese_cruzada §5 Fase 1

### Slide 18 — Fase 2: cliente e canibalização
- **Mensagem-chave:** primeira evidência interna de magnitude de canibalização.
- **Conteúdo:**
  - RFM + Markov: 5 segmentos, matriz semestral, projeção de receita por cohort → índice de profundidade por categoria
  - Agrupamento DAC-style: estimar cross-elasticidade intra-grupo em coleções passadas
  - Pergunta-teste: "em drops anteriores, com 2+ vestidos florais, qual foi a canibalização observada?"
- **Critério de saída:** elasticidade cruzada quantificada para top 10 grupos visuais
- **Fonte:** sintese_cruzada §5 Fase 2

### Slide 19 — Fase 3: integração e otimizador
- **Mensagem-chave:** primeira integração ponta a ponta entre OR e ML que se conhece.
- **Conteúdo:**
  - Locational Choice Model sobre espaço de atributos + embedding farm-específico
  - Otimizador LP: maximiza receita esperada sob restrição de canibalização
  - Output: profundidade por SKU recomendada para o próximo drop
- **Critério de saída:** comparação cega contra decisão do comprador em 1 drop, validada por sell-through 60 dias
- **Fonte:** sintese_cruzada §5 Fase 3

### Slide 20 — Fase 4: validação e pioneirismo
- **Mensagem-chave:** subprodutos publicáveis que saem de graça do processo.
- **Conteúdo:**
  - Benchmark LLM persona vs. sell-through real (pipeline SSR com persona derivada do CRM Farm)
  - Visual complexity → sell-through (palette entropy, gradient magnitude, motif scale como regressores)
  - Cross-cultural BR vs. EUA: preferências sobre o mesmo embedding
- **Critério de saída:** 1 paper submetido por sub-projeto até 12 meses após Fase 3
- **Fonte:** sintese_cruzada §5 Fase 4

---

## Ato V — Posição estratégica (slides 21–24)

### Slide 21 — O concorrente não é externo
- **Mensagem-chave:** não há benchmark público — a régua é o erro atual de buying.
- **Conteúdo:**
  - Aritzia: case público é Google Ads, não forecasting
  - Stitch Fix: arquitetura mais madura (merch nodes), modelo subscription incomparável
  - Zalando: marketplace, não DTC autoral
  - Espaço "DTC premium feminina, sazonal curta, ML em buying, métricas verificadas" está vazio
- **Implicação:** baseline interno (erro de compra, taxa de markdown, sell-through por categoria) é a única referência calibrada
- **Fonte:** sintese_cruzada §2.5; frente6

### Slide 22 — Cinco gaps do estado da arte que a Farm pode fechar
- **Mensagem-chave:** a Farm tem dataset e problema certos para contribuir, sem trabalho extra.
- **Conteúdo:** lista numerada
  1. Cold start + canibalização em modelo único
  2. CRM segmentation → SKU-level buying depth
  3. LLM personas para early adopters de moda
  4. Print visual → sell-through causal
  5. Benchmark público de DTC premium sazonal com ML
- **Fonte:** sintese_cruzada §6

### Slide 23 — Riscos sistêmicos e mitigações
- **Mensagem-chave:** todos os riscos têm mitigação conhecida; nenhum é bloqueador.
- **Conteúdo:** tabela 6 linhas
  | Risco | Mitigação |
  |---|---|
  | Tagging baixa qualidade (F3) | Audit antes do treino; Kim 2021 self-supervised como fallback |
  | Das Man apaga early adopters em LLM (F2) | Persona só para screening; validar contra curadoria humana |
  | Amazon GNN é vendor-only (F1) | Construir grafo via embedding interno; DAC como peer-reviewed alternativo |
  | Overfitting de GT a marcas grandes (F1, F4) | Operar em categoria/cor/cluster, não SKU |
  | Aritzia "AI buying" ≠ "AI mídia" (F6) | Baseline interno é referência |
  | PAARS infla A/B 10–30× (F2) | Nunca usar persona LLM para predição numérica |
- **Fonte:** sintese_cruzada §7

### Slide 24 — Próximos passos
- **Mensagem-chave:** três decisões para sair desta sala.
- **Conteúdo:**
  1. **Escopo do MVP:** Fase 0 + Fase 1 entregam valor em ~1 ciclo de coleção — aprovar ou ajustar
  2. **Baselines:** acordar erro de buying por comprador, markdown rate e sell-through por categoria como métricas de comparação
  3. **Ownership:** definir quem audita arquivo de prints e CRM (gargalo #1)
- **Fechamento:** *Farm não tem benchmark externo. O concorrente é o erro atual de buying. O caminho técnico está mapeado.*

---

## Apêndice (não apresentar — entregar como leitura de apoio)

- **A1.** Tabela completa de iniciativas priorizadas (sintese_cruzada §4)
- **A2.** Mapa de papers por frente (sintese_cruzada §9)
- **A3.** Fontes Tier 1 detalhadas por frente (frente1.md … frente6.md)
- **A4.** Counter-evidence registrada (Chen et al. ICML 2025; Kunz et al. Zalando 2023)

---

## Notas de produção

- **Tom:** descritivo, não consultivo. Citar paper + número quando disponível, "n.r." quando não.
- **Visual:** o template-azzas.pptx tem layouts Caption, Section header, Title and body, Big number e Main point — usar Big number no slide 6, Main point no fechamento do slide 24.
- **Densidade:** 1 ideia por slide; bullets curtos (≤12 palavras). Evitar empilhar números — escolher 1 ou 2 por slide e ancorar a narrativa neles.
- **O que NÃO incluir:** nada sobre stock allocation por loja (escopo errado, conforme correção registrada em feedback_escopo_frente1); nada sobre top-k/NDCG (conforme feedback_metrica_e_cases).
