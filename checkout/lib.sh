#!/usr/bin/env bash
# Shared checkout contract helpers (sourced, not executed).
set -euo pipefail

BM_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
# shellcheck source=scripts/env.sh
source "${BM_ROOT}/scripts/env.sh"

: "${PORT:?PORT required}"
: "${API_PORT:?API_PORT required}"

PYTHON="${BM_ROOT}/.venv/bin/python3"
NPM="npm"

export COMMLINK_DIRECTORY_XML="${COMMLINK_DIRECTORY_XML:-${BM_ROOT}/fixtures/commlink-directory-v1.1.xml}"

checkout_ensure_python() {
  if [[ ! -x "${PYTHON}" ]]; then
    rm -rf "${BM_ROOT}/.venv"
    if ! python3 -m venv "${BM_ROOT}/.venv"; then
      rm -rf "${BM_ROOT}/.venv"
      echo "checkout: python3 -m venv failed — install python venv/ensurepip (e.g. python3-venv on Debian/Ubuntu)" >&2
      exit 1
    fi
    "${PYTHON}" -m pip install -q --upgrade pip
    # uci_common from sibling repos via PYTHONPATH (scripts/env.sh); do not pip both distributions.
    "${PYTHON}" -m pip install -q -r "${BM_ROOT}/requirements.txt"
  fi
}

checkout_record_pid() {
  : "${CHECKOUT_ARTIFACTS:?}"
  echo "$1" >>"${CHECKOUT_ARTIFACTS}/pids.txt"
}

checkout_api_pythonpath() {
  printf '%s:%s:%s' \
    "${BM_ROOT}/services/battlespace-display/api" \
    "${OMY_ROOT}/packages/uci_common/src" \
    "${OMYSIM_ROOT}/packages/uci_common/src"
}