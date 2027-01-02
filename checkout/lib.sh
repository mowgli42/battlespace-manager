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
    if ! python3 -m venv "${BM_ROOT}/.venv" 2>/dev/null; then
      rm -rf "${BM_ROOT}/.venv"
      python3 -m venv --without-pip "${BM_ROOT}/.venv"
      curl -fsSL https://bootstrap.pypa.io/get-pip.py | "${BM_ROOT}/.venv/bin/python3"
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