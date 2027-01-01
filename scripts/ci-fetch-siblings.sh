#!/usr/bin/env bash
# Check out o-my-sim + o-my for CI. Uses PRIVATE_REPO_TOKEN when set; otherwise ci-fixtures/o-my.
set -euo pipefail
BM_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "${BM_ROOT}"

clone_repo() {
  local repo="$1"
  local dest="$2"
  rm -rf "${dest}"
  git clone --depth 1 "https://github.com/mowgli42/${repo}.git" "${dest}"
}

echo "== clone o-my-sim (public) =="
clone_repo "o-my-sim" "o-my-sim"

TOKEN="${PRIVATE_REPO_TOKEN:-${GITHUB_TOKEN_PRIVATE:-}}"
OMY_DEST="o-my"
if [[ -n "${TOKEN}" ]]; then
  echo "== clone mowgli42/o-my with PAT =="
  rm -rf "${OMY_DEST}"
  if git clone --depth 1 "https://x-access-token:${TOKEN}@github.com/mowgli42/o-my.git" "${OMY_DEST}" 2>/dev/null; then
    echo "o-my: cloned from GitHub"
  else
    echo "o-my: PAT clone failed; using ci-fixtures/o-my" >&2
    rm -rf "${OMY_DEST}"
    cp -a "${BM_ROOT}/ci-fixtures/o-my" "${OMY_DEST}"
  fi
else
  echo "== stage o-my from ci-fixtures (no PRIVATE_REPO_TOKEN) =="
  rm -rf "${OMY_DEST}"
  cp -a "${BM_ROOT}/ci-fixtures/o-my" "${OMY_DEST}"
fi

echo "== layout siblings for env.sh =="
mkdir -p ..
rm -rf ../o-my ../o-my-sim
mv o-my ../o-my
mv o-my-sim ../o-my-sim