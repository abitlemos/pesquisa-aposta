# Pendências para próxima sessão

Checkpoint Onda 1 fechado em 2026-04-27. Usuário pediu pausa por orçamento de tokens.

## Refinos confirmados antes de seguir Onda 2

### 1. Refazer Frente 1 com foco correto — ✅ CONCLUÍDO (2026-04-27)
- Reescrita completa de `sintese/frente1.md` com foco em cold start absoluto + canibalização cross-SKU.
- Novos papers incorporados: Fisher & Vaidyanathan (Locational Choice), Gallego & Topaloglu (Nested Logit), Cohen et al. DAC, Caro & Gallien, Farias/Shah (MIT Hyperlocal).
- Li & Ke meta-learning removido das recomendações principais (out of scope).
- Amazon GNN elevado como único paper ML com substituição explícita.

### 2. Métrica não é foco
- Não puxar literatura de top-k accuracy/NDCG/F1 por quartil para comparar com baseline atual.
- Reportar métrica usada por cada paper como informacional; comparações detalhadas são problema futuro.

### 3. Rodada extra de patentes — ✅ CONCLUÍDO (2026-04-27)
- Resultados em `sources/frente1_patents.md`.
- Inditex: sem patentes US/ML acessíveis — provável segredo industrial.
- Alibaba: sem patentes US fashion AI — trabalho via papers (DAMO Academy).
- Papers mais relevantes encontrados: Blue Yonder US11449882 (transferable demand links), IBM US10755229 (f-score + cross-group interplay), Omnious US20240037912 (único com "print" como classe explícita), Cognira US20220245572 (lifecycle archetype × volume).

### 4. Extração local de PDFs binários — ✅ CONCLUÍDO (2026-04-27)
- PyMuPDF (fitz) usado para extração (pdftotext não disponível, pypdf/pdfplumber não instalados).
- Números recuperados e adicionados a `sources/frente3_extracts.md`:
  - **DAtRNet**: Top-30 accuracy por atributo (Pattern: 0.674 vs FashionSearchNet 0.575, +17%)
  - **DVBPR**: AUC por dataset (Amazon Fashion cold items: 0.7718, +40% vs BPR-MF)
  - **ASEN**: MAP FashionAI 61.02 vs CSN 53.52 (+14% overall MAP)
  - **FashionKLIP**: R@1 Text-to-Image 43.70 vs CLIP 24.50 (+78% vs CLIP)

## Onda 2 (Frentes 4 e 5) — só após refinos acima

- Frente 4: customer research integrado ao buying.
- Frente 5: CRM-driven assortment.

## Onda 3 (Frentes 2 e 6)
- Frente 2: agentes-persona (alta prioridade, alto risco de alucinação).
- Frente 6: benchmark Farm-análogos.

## Onda 4
- Síntese cruzada — sessão nova com contexto compactado.
