#!/usr/bin/env bash
set -euo pipefail
: "${PORT:?}"
: "${API_PORT:?}"

# shellcheck source=checkout/lib.sh
source "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/lib.sh"

API_BASE="http://127.0.0.1:${API_PORT}"
UI_BASE="http://127.0.0.1:${PORT}"

health="$(curl -fsS "${API_BASE}/health")"
echo "${health}" | grep -q '"status":"ok"'
echo "${health}" | grep -q '"harness_mode":true'

verify="$(curl -fsS "${API_BASE}/api/harness/verify")"
echo "${verify}" | grep -q '"passed":true'

ui_body="$(curl -fsS "${UI_BASE}/")"
echo "${ui_body}" | grep -q 'Battlespace Manager'

picture="$(curl -fsS "${API_BASE}/api/picture")"
echo "${picture}" | grep -q '"harness_mode":true'

echo "== fast repo tests (battlespace display slice) =="
checkout_ensure_python

echo "-- display-portal API --"
cd "${BM_ROOT}/services/display-portal"
PYTHONPATH="${OMY_ROOT}/packages/uci_common/src:${BM_ROOT}/services/display-portal" \
  "${PYTHON}" -m unittest discover -s tests -p 'test_*.py' -q

echo "-- battlespace-display API --"
cd "${BM_ROOT}/services/battlespace-display/api"
PYTHONPATH="$(checkout_api_pythonpath):${BM_ROOT}/services/battlespace-display/api" \
  "${PYTHON}" -m unittest discover -s tests -p 'test_*.py' -q

echo "-- battlespace-display web vitest --"
WEB="${BM_ROOT}/services/battlespace-display/web"
cd "${WEB}"
if [[ ! -d node_modules ]]; then
  npm ci --silent
fi
npm run test --silent

echo "-- Gherkin alignment --"
"${PYTHON}" "${BM_ROOT}/scripts/check-gherkin-alignment.py"

echo "smoke-ok battlespace harness UI=${UI_BASE} API=${API_BASE}"