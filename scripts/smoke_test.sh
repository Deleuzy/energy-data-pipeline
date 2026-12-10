#!/usr/bin/env bash
# Smoke test a running deployment.
#   scripts/smoke_test.sh <base_url> [expected_version]
# Waits until /health answers with the expected version (a new release can take
# minutes to build and start on Hugging Face; the old one may answer meanwhile),
# then checks the data API and the RAG endpoint. Wait limit: SMOKE_TIMEOUT
# seconds, default 120.
set -euo pipefail
url="${1%/}"
expected="${2:-}"
deadline=$(( $(date +%s) + ${SMOKE_TIMEOUT:-120} ))

# Prints a field of a JSON body, or nothing if the body is not JSON (a host can
# answer 200 with an HTML error page while the app is starting).
field() { python3 -c 'import json,sys
try: print(json.loads(sys.argv[1])[sys.argv[2]])
except Exception: pass' "$1" "$2"; }

while :; do
  if body=$(curl -fsS --max-time 10 "$url/health" 2>/dev/null); then
    version=$(field "$body" version)
    if [ -n "$version" ] && { [ -z "$expected" ] || [ "$version" = "$expected" ]; }; then break; fi
    echo "waiting: live version is '${version:-not answering with JSON}', expecting $expected"
  else
    echo "waiting: $url/health not answering yet"
  fi
  [ "$(date +%s)" -lt "$deadline" ] || { echo "FAIL: expected version not live within ${SMOKE_TIMEOUT:-120} s"; exit 1; }
  sleep 10
done
echo "health: $body"
[ "$(field "$body" data_loaded)" = "True" ] || { echo "FAIL: no data loaded"; exit 1; }

hours=$(curl -fsS "$url/intensity?area=DK1" | python3 -c 'import json,sys; print(json.load(sys.stdin)["hours"])')
[ "$hours" -gt 0 ] || { echo "FAIL: /intensity returned no hours"; exit 1; }
curl -fsS -o /dev/null "$url/quality"
curl -fsS -o /dev/null "$url/dashboard"

# RAG: a known question must come back with a citation from the right dataset.
top=$(curl -fsS --max-time 120 -X POST "$url/ask" -H 'content-type: application/json' \
      -d '{"question": "When is the CO2 emission prognosis for the next day released?"}' \
      | python3 -c 'import json,sys; b=json.load(sys.stdin); print(b["citations"][0]["dataset"], b["mode"], b["retrieval"])')
read -r dataset mode retrieval <<< "$top"
[ "$dataset" = "CO2EmisProg" ] || { echo "FAIL: /ask top source is $dataset, expected CO2EmisProg"; exit 1; }
echo "OK: version $version, $hours hours of DK1 intensity, /quality, /dashboard, /ask ($retrieval retrieval, $mode) answer"
