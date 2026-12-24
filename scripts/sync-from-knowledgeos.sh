#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ARTIFACTS_ROOT="$(cd "${SCRIPT_DIR}/.." && pwd)"
SOURCE_REPO="${1:-${ARTIFACTS_ROOT}/../KnowledgeOS}"

if [[ ! -d "${SOURCE_REPO}" ]]; then
  echo "Source repository not found: ${SOURCE_REPO}" >&2
  exit 1
fi

# 1. Sync latest Archify candidate.json + knowledgeos-architecture.html (excluding local receipts/reviews)
LATEST_ARCHIFY="$(
  find "${SOURCE_REPO}/.archify" -maxdepth 1 -mindepth 1 -type d -name 'architecture-knowledgeos-overview-*' 2>/dev/null \
    | sort \
    | tail -n 1
)"
if [[ -n "${LATEST_ARCHIFY}" && -f "${LATEST_ARCHIFY}/knowledgeos-architecture.html" ]]; then
  mkdir -p "${ARTIFACTS_ROOT}/archify/latest"
  cp -f "${LATEST_ARCHIFY}/candidate.json" "${ARTIFACTS_ROOT}/archify/latest/candidate.json"
  cp -f "${LATEST_ARCHIFY}/knowledgeos-architecture.html" "${ARTIFACTS_ROOT}/archify/latest/knowledgeos-architecture.html"
  echo "Synced Archify snapshot from $(basename "${LATEST_ARCHIFY}")"
else
  echo "No complete Archify snapshot found under ${SOURCE_REPO}/.archify" >&2
fi

# 2. Sync latest Graphify outputs (excluding cache/) and sanitize graph.html DOM sinks
if [[ -d "${SOURCE_REPO}/graphify-out" ]]; then
  mkdir -p "${ARTIFACTS_ROOT}/graphify/latest"
  for name in GRAPH_REPORT.md graph.json graph.html; do
    if [[ -f "${SOURCE_REPO}/graphify-out/${name}" ]]; then
      cp -f "${SOURCE_REPO}/graphify-out/${name}" "${ARTIFACTS_ROOT}/graphify/latest/${name}"
    fi
  done
  if [[ -f "${ARTIFACTS_ROOT}/graphify/latest/graph.html" ]]; then
    python3 - "${ARTIFACTS_ROOT}" <<'PY'
import sys
from pathlib import Path
root = Path(sys.argv[1])
sys.path.insert(0, str(root / "graphify"))
from build import sanitize_graph_html
patched = sanitize_graph_html(root / "graphify/latest/graph.html")
print(f"Graphify graph.html DOM XSS sanitization applied={patched}")
PY
  fi
else
  echo "No Graphify output directory found under ${SOURCE_REPO}/graphify-out" >&2
fi
