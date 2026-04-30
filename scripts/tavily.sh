#!/usr/bin/env bash
# Usage: ./tavily.sh "<query>" <frente_dir> <slug>
# Saves JSON result to raw/<frente_dir>/<slug>.json
set -euo pipefail

QUERY="$1"
FRENTE="$2"
SLUG="$3"

ROOT="/Users/arturlemos/Documents/Projetos/pesquisa-aposta"
set -a; source "$ROOT/.env"; set +a

OUT="$ROOT/raw/$FRENTE/$SLUG.json"

curl -s -X POST https://api.tavily.com/search \
  -H "Content-Type: application/json" \
  -d "$(jq -n --arg k "$TAVILY_API_KEY" --arg q "$QUERY" '{
    api_key:$k,
    query:$q,
    search_depth:"advanced",
    max_results:10,
    include_raw_content:true,
    include_answer:false
  }')" \
  > "$OUT"

# Print short status
COUNT=$(jq '.results | length' "$OUT" 2>/dev/null || echo 0)
echo "[$FRENTE/$SLUG] $COUNT results"
