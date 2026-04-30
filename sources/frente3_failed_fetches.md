# Frente 3 — Fetches que falharam ou retornaram conteúdo parcial

Registro de fontes em que WebFetch não devolveu texto utilizável diretamente, com a estratégia de fallback usada.

## 1. FashionCLIP (Nature)
- **URL original**: https://www.nature.com/articles/s41598-022-23052-9
- **Falha**: HTTP 303 (redirect não seguido pelo fetcher).
- **Fallback aplicado**: arXiv 2204.03972v3 (mesma versão, abstract recuperado) + repo oficial https://github.com/patrickjohncyh/fashion-clip (números F1 em FMNIST/KAGL/DEEP recuperados).
- **Status**: dados suficientes para extract.

## 2. FashionKLIP (PDF ACL Anthology)
- **URL original**: https://aclanthology.org/2023.acl-industry.16.pdf
- **Falha**: PDF retornou como blob binário; parser não extraiu texto. Primeira tentativa em arXiv 2306.05813 retornou paper de bioinformática **errado** (mesmo ID).
- **Fallback aplicado**: página HTML do ACL Anthology (https://aclanthology.org/2023.acl-industry.16/) — abstract, autores, ano e descrição metodológica recuperados.
- **Status**: parcial — sem números específicos de recall@k.

## 3. DAtRNet
- **URL original**: https://openaccess.thecvf.com/content/CVPR2022W/CVFAD/papers/Bhattacharya_DAtRNet_Disentangling_Fashion_Attribute_Embedding_for_Substitute_Item_Retrieval_CVPRW_2022_paper.pdf
- **Falha**: PDF retornou como blob, parser falhou em extrair texto completo.
- **Fallback aplicado**: nenhum URL alternativo testado. Metadata mínima recuperada (título, autores, abordagem geral); números de retrieval **não recuperados**.
- **Status**: parcial — usar com cuidado, sem números.

## 4. ASEN (PDF da ZJU)
- **URL original**: https://nesa.zju.edu.cn/download/Fine-Grained%20Fashion%20Similarity%20Learning%20by%20Attribute-Specific%20Embedding%20Network.pdf
- **Falha**: PDF blob; tentativas com IDs arXiv errados (1902.05587 = quantum physics; 1902.05377 = UrbanFM; 1909.02701 = visual-semantic reasoning) — nenhum era ASEN.
- **Fallback aplicado**: arXiv 2002.02814 (versão AAAI 2020) e arXiv 2104.02429 (extensão TIP 2021) — arquitetura, datasets e código (https://github.com/maryeon/asenpp) recuperados.
- **Status**: arquitetura e datasets ok; **MAP por atributo individual não recuperado** sem ler PDF.

## 5. CVPR 2023 Jiao Duet
- **URL**: https://openaccess.thecvf.com/content/CVPR2023/papers/Jiao_...
- **Falha**: PDF blob — extração parcial via metadata embedded.
- **Status**: arquitetura e ideia recuperadas; números específicos não.

## 6. Tiered Deep Similarity (Manandhar 2018)
- **URL**: https://openaccess.thecvf.com/content_ECCVW_2018/papers/11131/Manandhar_...
- **Falha**: PDF blob.
- **Status**: arquitetura e dataset recuperados parcialmente; números não.

## 7. Self-Supervised Visual Attribute Learning (Kim ICCVW21)
- **URL**: https://openaccess.thecvf.com/content/ICCV2021W/VIPriors/papers/Kim_...
- **Falha**: PDF blob.
- **Status**: arquitetura e dataset (Polyvore) recuperados; números não.

## 8. Oh-A-DINO
- **URL**: https://arxiv.org/abs/2503.09867
- **Falha**: nenhuma — fetch normal.
- **Status**: ok.

## 9. Generalized Causal Tree (LinkedIn)
- **URL**: https://arxiv.org/html/2202.02416v2
- **Falha**: nenhuma — fetch normal.
- **Status**: ok (sem números empíricos detalhados, mas arquitetura completa).

## 10. Patente Levi US11051571B2
- **URL**: https://patents.google.com/patent/US11051571B2/en
- **Falha**: nenhuma.
- **Status**: ok.

## 11. Patente Amazon US9623578B1
- **URL**: https://patents.google.com/patent/US9623578B1/en
- **Falha**: nenhuma.
- **Status**: ok.

## 12. Gutierrez Amazon Tagging (ECCVW 2018)
- **URL**: https://openaccess.thecvf.com/content_ECCVW_2018/papers/11131/Gutierrez_...
- **Falha**: PDF blob parcial.
- **Status**: lista de atributos e dataset recuperados; accuracy específicas não.

## 13. McAuley ICDM 2017 (UCSD direto)
- **URL original**: https://cseweb.ucsd.edu/~jmcauley/pdfs/icdm17.pdf
- **Falha**: PDF blob; ACM DL retornou 403.
- **Fallback aplicado**: arXiv 1711.02231 — abstract e contribuição central recuperados; AUC numérico **não** recuperado sem ler PDF.
- **Status**: parcial — sem AUC.

## 14. Shimizu CVPRW 2023
- **URL**: https://openaccess.thecvf.com/content/CVPR2023W/CVFAD/papers/Shimizu_...
- **Falha**: PDF blob parcial.
- **Status**: ideia e arquitetura geral; números e dataset não detalhados.

## 15. DeepFashion (CUHK)
- **URL**: http://mmlab.ie.cuhk.edu.hk/projects/DeepFashion.html
- **Falha**: nenhuma.
- **Status**: ok — escala e benchmarks recuperados; **taxonomia detalhada de pattern não exposta** na página.

---

## Padrão sistemático observado

`openaccess.thecvf.com` PDFs tendem a chegar como blob binário ao parser de WebFetch, especialmente os com muitas imagens embutidas. Estratégia recomendada para próximas ondas:
1. Tentar arXiv ID primeiro (quando existe).
2. Conferir que o ID arXiv resolve para o paper certo (vimos 3 colisões falsas nesta sessão).
3. Para CVPR/ECCV workshops sem arXiv, considerar download local + extração com `pdftotext` como fallback fora do WebFetch.
4. ACM DL bloqueia (403); usar arXiv ou Semantic Scholar.
