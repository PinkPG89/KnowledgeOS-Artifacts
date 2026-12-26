#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ARTIFACTS_ROOT="$(cd "${SCRIPT_DIR}/.." && pwd)"
MODE="all"
SOURCE_REPO=""

while [[ $# -gt 0 ]]; do
  case "$1" in
    --archify-only)
      MODE="archify"
      shift
      ;;
    --graphify-only)
      MODE="graphify"
      shift
      ;;
    *)
      SOURCE_REPO="$1"
      shift
      ;;
  esac
done

SOURCE_REPO="${SOURCE_REPO:-${ARTIFACTS_ROOT}/../KnowledgeOS}"

if [[ ! -d "${SOURCE_REPO}" ]]; then
  echo "Source repository not found: ${SOURCE_REPO}" >&2
  exit 1
fi

sync_archify() {
  if [[ ! -d "${SOURCE_REPO}/.archify" ]]; then
    echo "No .archify directory found under ${SOURCE_REPO}; keeping existing archify/latest" >&2
    return 0
  fi
  local latest_archify
  latest_archify="$(
    find "${SOURCE_REPO}/.archify" -maxdepth 1 -mindepth 1 -type d -name 'architecture-knowledgeos-overview-*' 2>/dev/null \
      | sort \
      | tail -n 1 || true
  )"
  if [[ -n "${latest_archify}" && -f "${latest_archify}/candidate.json" && -f "${latest_archify}/knowledgeos-architecture.html" ]]; then
    local staging
    staging="$(mktemp -d "${ARTIFACTS_ROOT}/archify/.sync-staging-XXXXXX")"
    trap 'rm -rf "${staging}"' RETURN
    cp -f "${latest_archify}/candidate.json" "${staging}/candidate.json"
    cp -f "${latest_archify}/knowledgeos-architecture.html" "${staging}/knowledgeos-architecture.html"
    mkdir -p "${ARTIFACTS_ROOT}/archify/latest"
    mv -f "${staging}/candidate.json" "${ARTIFACTS_ROOT}/archify/latest/candidate.json"
    mv -f "${staging}/knowledgeos-architecture.html" "${ARTIFACTS_ROOT}/archify/latest/knowledgeos-architecture.html"
    echo "Synced Archify snapshot from $(basename "${latest_archify}")"
  else
    echo "No complete Archify snapshot found under ${SOURCE_REPO}/.archify; keeping existing archify/latest" >&2
  fi
}

sync_graphify() {
  if [[ ! -d "${SOURCE_REPO}/graphify-out" ]]; then
    echo "No graphify-out directory found under ${SOURCE_REPO}; keeping existing graphify/latest" >&2
    return 0
  fi
  for name in GRAPH_REPORT.md graph.json graph.html; do
    if [[ ! -f "${SOURCE_REPO}/graphify-out/${name}" ]]; then
      echo "Incomplete Graphify output (${name} missing); keeping existing graphify/latest" >&2
      return 1
    fi
  done
  local staging
  staging="$(mktemp -d "${ARTIFACTS_ROOT}/graphify/.sync-staging-XXXXXX")"
  trap 'rm -rf "${staging}"' RETURN
  for name in GRAPH_REPORT.md graph.json graph.html; do
    cp -f "${SOURCE_REPO}/graphify-out/${name}" "${staging}/${name}"
  done
  python3 - "${ARTIFACTS_ROOT}" "${staging}/graph.html" <<'PY'
import sys
from pathlib import Path
root = Path(sys.argv[1])
html_path = Path(sys.argv[2])
sys.path.insert(0, str(root / "graphify"))
from build import sanitize_graph_html
patched = sanitize_graph_html(html_path)
print(f"Graphify graph.html DOM XSS sanitization applied={patched}")
PY
  mkdir -p "${ARTIFACTS_ROOT}/graphify/latest"
  for name in GRAPH_REPORT.md graph.json graph.html; do
    mv -f "${staging}/${name}" "${ARTIFACTS_ROOT}/graphify/latest/${name}"
  done
  echo "Synced Graphify snapshot from ${SOURCE_REPO}/graphify-out"
}

if [[ "${MODE}" == "all" || "${MODE}" == "archify" ]]; then
  sync_archify
fi
if [[ "${MODE}" == "all" || "${MODE}" == "graphify" ]]; then
  sync_graphify
fi
