#!/usr/bin/env bash
set -euo pipefail
: "${CHECKOUT_ARTIFACTS:?}"
: "${PORT:?}"
: "${API_PORT:?}"
: "${LOOP_ROOT:?}"

# shellcheck source=/dev/null
source "${LOOP_ROOT}/scripts/checkout/_lib.sh"
# shellcheck source=checkout/lib.sh
source "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/lib.sh"

mkdir -p "${CHECKOUT_ARTIFACTS}"
: >"${CHECKOUT_ARTIFACTS}/pids.txt"

checkout_ensure_python

WEB="${BM_ROOT}/services/battlespace-display/web"
BUILD_STAMP="${CHECKOUT_ARTIFACTS}/web-built.stamp"
if [[ ! -f "${BUILD_STAMP}" ]]; then
  (cd "${WEB}" && npm install --silent && npm run build --silent)
  touch "${BUILD_STAMP}"
fi

API_PP="$(checkout_api_pythonpath)"
setsid env \
  PYTHONPATH="${API_PP}:${PYTHONPATH:-}" \
  BATTLESPACE_HARNESS=1 \
  BATTLESPACE_API_PORT="${API_PORT}" \
  ADVISOR_EMBEDDED=0 \
  REDIS_URL=memory:// \
  COMMLINK_DIRECTORY_XML="${COMMLINK_DIRECTORY_XML}" \
  "${PYTHON}" -m uvicorn app.main:app \
  --host 127.0.0.1 --port "${API_PORT}" --log-level warning \
  </dev/null >"${CHECKOUT_ARTIFACTS}/api.log" 2>&1 &
checkout_record_pid "$!"

setsid bash -c "cd '${WEB}' && VITE_API_URL='http://127.0.0.1:${API_PORT}' exec npm run preview -- --host 127.0.0.1 --port '${PORT}'" \
  </dev/null >"${CHECKOUT_ARTIFACTS}/ui.log" 2>&1 &
checkout_record_pid "$!"

wait_for_port "${API_PORT}" 60
wait_for_port "${PORT}" 60