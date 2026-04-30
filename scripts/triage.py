#!/usr/bin/env python3
"""Read all raw/<frente>/*.json, classify by tier, dedupe URLs, emit triage report."""
import json
import sys
from pathlib import Path
from urllib.parse import urlparse
from collections import defaultdict

ROOT = Path("/Users/arturlemos/Documents/Projetos/pesquisa-aposta")

TIER1_DOMAINS = {
    "arxiv.org", "aclanthology.org", "openreview.net",
    "ieeexplore.ieee.org", "ieee.org",
    "dl.acm.org", "acm.org",
    "proceedings.mlr.press", "papers.nips.cc", "neurips.cc", "nips.cc",
    "aclweb.org", "openaccess.thecvf.com",
    "papers.ssrn.com", "ssrn.com",
    "patents.google.com", "patents.uspto.gov", "freepatentsonline.com",
    "worldwide.espacenet.com", "patentscope.wipo.int",
    "semanticscholar.org", "www.semanticscholar.org",
    "huggingface.co",
    # eng blogs
    "engineering.zalando.com", "zalando.com",
    "multithreaded.stitchfix.com", "algorithms-tour.stitchfix.com",
    "www.amazon.science", "amazon.science",
    "tech.ebayinc.com",
    "shopify.engineering",
    "research.google", "ai.googleblog.com",
    "ai.facebook.com", "engineering.fb.com",
    "research.itu.edu.tr",
    "alibaba-research.github.io",
    "www.sciencedirect.com",
    "link.springer.com", "rd.springer.com",
    "www.nature.com",
    "mlr.press",
    "github.com",
    "scholar.google.com",
}

TIER2_DOMAINS = {
    "businessoffashion.com", "www.businessoffashion.com",
    "voguebusiness.com", "www.voguebusiness.com",
    "glossy.co", "www.glossy.co",
    "modernretail.com", "www.modernretail.com",
    "hbr.org", "sloanreview.mit.edu",
    "wired.com", "technologyreview.com",
}

TIER3_DOMAINS = {
    "mckinsey.com", "www.mckinsey.com",
    "bcg.com", "www.bcg.com",
    "bain.com", "www.bain.com",
    "kearney.com", "www.kearney.com",
    "deloitte.com", "www.deloitte.com",
    "accenture.com", "www.accenture.com",
    "nextail.co", "o9solutions.com", "blueyonder.com",
    "retailnext.net", "kumo.ai", "linnworks.com",
    "shopify.com",  # blog vs eng different
}

def classify(url: str) -> str:
    try:
        host = urlparse(url).netloc.lower()
    except Exception:
        return "tier3"
    if not host:
        return "tier3"
    # Strip leading www. for matching
    plain = host[4:] if host.startswith("www.") else host
    if host in TIER1_DOMAINS or plain in TIER1_DOMAINS:
        return "tier1"
    if host in TIER2_DOMAINS or plain in TIER2_DOMAINS:
        return "tier2"
    if host in TIER3_DOMAINS or plain in TIER3_DOMAINS:
        return "tier3"
    # heuristics: arxiv subdomain etc
    if "arxiv" in host or "openreview" in host or "patents" in host:
        return "tier1"
    if any(x in host for x in ["mckinsey", "bcg", "bain", "deloitte", "accenture", "kpmg"]):
        return "tier3"
    if any(x in host for x in [".edu", "research.", "engineering."]):
        return "tier1"
    return "tier3"

def main(frente_filter=None):
    by_tier = defaultdict(list)
    seen_urls = set()
    queries_per_url = defaultdict(set)

    raw_dir = ROOT / "raw"
    for frente_dir in sorted(raw_dir.iterdir()):
        if not frente_dir.is_dir():
            continue
        if frente_filter and frente_dir.name != frente_filter:
            continue
        for f in sorted(frente_dir.glob("*.json")):
            try:
                data = json.loads(f.read_text())
            except Exception as e:
                print(f"ERR {f}: {e}", file=sys.stderr)
                continue
            for r in data.get("results", []):
                url = r.get("url", "")
                if not url:
                    continue
                queries_per_url[url].add(f"{frente_dir.name}/{f.stem}")
                if url in seen_urls:
                    continue
                seen_urls.add(url)
                tier = classify(url)
                by_tier[(frente_dir.name, tier)].append({
                    "url": url,
                    "title": r.get("title", "")[:160],
                    "score": r.get("score", 0),
                    "snippet": (r.get("content") or "")[:280].replace("\n", " "),
                    "from_query": f.stem,
                })

    # output
    for frente in sorted({k[0] for k in by_tier.keys()}):
        print(f"\n{'='*70}\n{frente.upper()}\n{'='*70}")
        for tier in ["tier1", "tier2", "tier3"]:
            items = by_tier.get((frente, tier), [])
            items.sort(key=lambda x: -x["score"])
            print(f"\n--- {tier.upper()} ({len(items)}) ---")
            for it in items:
                multi = len(queries_per_url[it["url"]])
                multi_marker = f" [×{multi}]" if multi > 1 else ""
                print(f"  [{it['score']:.3f}{multi_marker}] {it['title']}")
                print(f"      {it['url']}")

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
