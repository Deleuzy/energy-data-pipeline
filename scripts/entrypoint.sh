#!/bin/sh
# Container start. By default it serves the sample data baked in at build time.
# Set EDP_LIVE_FETCH=1 to fetch a fresh window from Energi Data Service first
# (slow: the API rate limits, so this can take minutes).
set -e
if [ "${EDP_LIVE_FETCH:-0}" = "1" ]; then
  edp run --db "$EDP_DB" --report-dir "$EDP_REPORT_DIR" --cache-dir /tmp/raw
fi
exec uvicorn edp.api:app --host 0.0.0.0 --port "${PORT:-8000}"
