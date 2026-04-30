#!/usr/bin/env bash
# Run a TSV batch of queries in parallel. Usage: ./run_batch.sh <tsv> [max_parallel]
set -uo pipefail

TSV="$1"
MAX_PAR="${2:-6}"

ROOT="/Users/arturlemos/Documents/Projetos/pesquisa-aposta"

active=0
while IFS=$'\t' read -r FRENTE SLUG QUERY; do
  [ -z "${FRENTE:-}" ] && continue
  "$ROOT/scripts/tavily.sh" "$QUERY" "$FRENTE" "$SLUG" &
  active=$((active+1))
  if [ "$active" -ge "$MAX_PAR" ]; then
    wait -n
    active=$((active-1))
  fi
done < "$TSV"

wait
echo "All done."
