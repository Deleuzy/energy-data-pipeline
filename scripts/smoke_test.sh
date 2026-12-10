#!/usr/bin/env bash
# Smoke test a running deployment.
#   scripts/smoke_test.sh <base_url> [expected_version]
# Waits up to 90 seconds for the app to answer (a scaled-to-zero app needs a
# cold start), then checks that the right build is live and the API works.
set -euo pipefail
url="${1%/}"
expected="${2:-}"

for i in $(seq 1 30); do
  if body=$(curl -fsS --max-time 5 "$url/health" 2>/dev/null); then break; fi
  [ "$i" = 30 ] && { echo "FAIL: $url/health did not answer in 90 s"; exit 1; }
  sleep 3
done
echo "health: $body"

version=$(python3 -c 'import json,sys; print(json.loads(sys.argv[1])["version"])' "$body")
loaded=$(python3 -c 'import json,sys; print(json.loads(sys.argv[1])["data_loaded"])' "$body")
if [ -n "$expected" ] && [ "$version" != "$expected" ]; then
  echo "FAIL: live version is $version, expected $expected"; exit 1
fi
[ "$loaded" = "True" ] || { echo "FAIL: no data loaded"; exit 1; }

hours=$(curl -fsS "$url/intensity?area=DK1" | python3 -c 'import json,sys; print(json.load(sys.stdin)["hours"])')
[ "$hours" -gt 0 ] || { echo "FAIL: /intensity returned no hours"; exit 1; }
curl -fsS -o /dev/null "$url/quality"
curl -fsS -o /dev/null "$url/dashboard"
echo "OK: version $version, $hours hours of DK1 intensity, /quality and /dashboard answer"
