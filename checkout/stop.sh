#!/usr/bin/env bash
# Idempotent teardown: kill process groups recorded at start (setsid leaders).
set -euo pipefail

PIDS_FILE="${CHECKOUT_ARTIFACTS:-}/pids.txt"
[[ -f "${PIDS_FILE}" ]] || exit 0

term_pids() {
  local sig="$1"
  while read -r pid; do
    [[ -n "${pid}" ]] || continue
    kill "-${sig}" -- "-${pid}" 2>/dev/null || true
  done <"${PIDS_FILE}"
}

term_pids TERM
sleep 1
term_pids KILL

: >"${PIDS_FILE}"