#!/usr/bin/env python3
"""Build sanitized Graphify artifacts from a KnowledgeOS checkout."""
from __future__ import annotations

import argparse
import hashlib
from pathlib import Path
import re
from subprocess import check_output

TEST_PATH_MARKERS = ("/tests/", "/__tests__/", "\\tests\\", "\\__tests__\\")

VIS_NETWORK_VERSION = "9.1.9"
VIS_NETWORK_SHA256 = "f53f833ddb9bf97efe856bb0637d4fe88f39e39999c7e94a4b8afc8de8a1a2e5"
VENDOR_VIS_NETWORK = Path(__file__).resolve().parent / "vendor" / "vis-network.min.js"
CDN_SCRIPT_PATTERN = re.compile(
    r'<script\s+src="https://unpkg\.com/vis-network[^"]*"[^>]*></script>'
)
CSP_META_TAG = (
    '<meta http-equiv="Content-Security-Policy" '
    'content="default-src \'none\'; script-src \'unsafe-inline\'; '
    'style-src \'unsafe-inline\'; img-src data:; connect-src \'none\'; '
    'object-src \'none\'; base-uri \'none\'">'
)

OLD_SHOW_INFO = """function showInfo(nodeId) {
  const n = nodesDS.get(nodeId);
  if (!n) return;
  const neighborIds = network.getConnectedNodes(nodeId);
  const neighborItems = neighborIds.map(nid => {
    const nb = nodesDS.get(nid);
    const color = nb ? nb.color.background : '#555';
    return `<span class="neighbor-link" style="border-left-color:${color}" onclick="focusNode('${nid}')">${nb ? nb.label : nid}</span>`;
  }).join('');
  document.getElementById('info-content').innerHTML = `
    <div class="field"><b>${n.label}</b></div>
    <div class="field">Type: ${n._file_type || 'unknown'}</div>
    <div class="field">Community: ${n._community_name}</div>
    <div class="field">Source: ${n._source_file || '-'}</div>
    <div class="field">Degree: ${n._degree}</div>
    ${neighborIds.length ? `<div class="field" style="margin-top:8px;color:#aaa;font-size:11px">Neighbors (${neighborIds.length})</div><div id="neighbors-list">${neighborItems}</div>` : ''}
  `;
}"""

SAFE_SHOW_INFO = """function showInfo(nodeId) {
  const n = nodesDS.get(nodeId);
  if (!n) return;
  const infoEl = document.getElementById('info-content');
  infoEl.textContent = '';

  const titleField = document.createElement('div');
  titleField.className = 'field';
  const bold = document.createElement('b');
  bold.textContent = String(n.label ?? '');
  titleField.appendChild(bold);
  infoEl.appendChild(titleField);

  const metaRows = [
    ['Type', n._file_type || 'unknown'],
    ['Community', n._community_name],
    ['Source', n._source_file || '-'],
    ['Degree', n._degree],
  ];
  metaRows.forEach(([key, val]) => {
    const row = document.createElement('div');
    row.className = 'field';
    row.textContent = `${key}: ${val ?? '-'}`;
    infoEl.appendChild(row);
  });

  const neighborIds = network.getConnectedNodes(nodeId);
  if (neighborIds.length) {
    const header = document.createElement('div');
    header.className = 'field';
    header.style.marginTop = '8px';
    header.style.color = '#aaa';
    header.style.fontSize = '11px';
    header.textContent = `Neighbors (${neighborIds.length})`;
    infoEl.appendChild(header);

    const list = document.createElement('div');
    list.id = 'neighbors-list';
    neighborIds.forEach(nid => {
      const nb = nodesDS.get(nid);
      const color = nb ? nb.color.background : '#555';
      const span = document.createElement('span');
      span.className = 'neighbor-link';
      span.style.borderLeftColor = color;
      span.textContent = String(nb ? nb.label : nid);
      span.addEventListener('click', () => focusNode(nid));
      list.appendChild(span);
    });
    infoEl.appendChild(list);
  }
}"""

OLD_LEGEND_ITEM = """  item.innerHTML = `<div class="legend-dot" style="background:${c.color}"></div>
    <span class="legend-label">${c.label}</span>
    <span class="legend-count">${c.count}</span>`;"""

SAFE_LEGEND_ITEM = """  const dot = document.createElement('div');
  dot.className = 'legend-dot';
  dot.style.background = c.color;
  const labelSpan = document.createElement('span');
  labelSpan.className = 'legend-label';
  labelSpan.textContent = String(c.label ?? '');
  const countSpan = document.createElement('span');
  countSpan.className = 'legend-count';
  countSpan.textContent = String(c.count ?? '');
  item.append(dot, labelSpan, countSpan);"""


def load_verified_vis_network() -> str:
    """Load the vendored vis-network UMD bundle after verifying its pinned SHA-256."""
    raw = VENDOR_VIS_NETWORK.read_bytes()
    actual = hashlib.sha256(raw).hexdigest()
    if actual != VIS_NETWORK_SHA256:
        raise RuntimeError(
            f"vis-network vendor hash mismatch: expected {VIS_NETWORK_SHA256}, got {actual}"
        )
    return raw.decode("utf-8").replace("</script>", "<\\/script>")


def sanitize_graph_html(html_path: Path) -> bool:
    """Sanitize graphify HTML: DOM XSS removal, offline vendored vis-network inline, and strict CSP."""
    content = html_path.read_text(encoding="utf-8", errors="replace")
    changed = False
    if OLD_SHOW_INFO in content:
        content = content.replace(OLD_SHOW_INFO, SAFE_SHOW_INFO, 1)
        changed = True
    if OLD_LEGEND_ITEM in content:
        content = content.replace(OLD_LEGEND_ITEM, SAFE_LEGEND_ITEM, 1)
        changed = True
    if "Content-Security-Policy" not in content and '<meta charset="UTF-8">' in content:
        content = content.replace(
            '<meta charset="UTF-8">',
            f'<meta charset="UTF-8">\n{CSP_META_TAG}',
            1,
        )
        changed = True
    if CDN_SCRIPT_PATTERN.search(content):
        vis_bundle = load_verified_vis_network()
        inline_tag = (
            f"<script>/* vendored vis-network@{VIS_NETWORK_VERSION} sha256:{VIS_NETWORK_SHA256} */\n"
            f"{vis_bundle}\n</script>"
        )
        content = CDN_SCRIPT_PATTERN.sub(lambda _: inline_tag, content, count=1)
        changed = True
    if changed:
        html_path.write_text(content, encoding="utf-8")
    return changed


def is_test_file(rel: Path) -> bool:
    as_posix = f"/{rel.as_posix()}"
    name = rel.name
    return (
        any(marker in as_posix for marker in TEST_PATH_MARKERS)
        or name.endswith((".spec.ts", ".spec.tsx", ".test.ts", ".test.tsx", "Test.kt"))
    )


def main() -> None:
    from graphify.analyze import god_nodes, suggest_questions, surprising_connections
    from graphify.build import build_from_json
    from graphify.cluster import cluster, score_all
    from graphify.detect import CODE_EXTENSIONS
    from graphify.export import to_html, to_json
    from graphify.extract import extract
    from graphify.report import generate

    parser = argparse.ArgumentParser(description="Build KnowledgeOS Graphify artifacts")
    parser.add_argument(
        "--repo",
        type=Path,
        default=Path(__file__).resolve().parents[2] / "KnowledgeOS",
        help="Path to the KnowledgeOS repository root",
    )
    parser.add_argument(
        "--out",
        type=Path,
        default=Path(__file__).resolve().parent / "latest",
        help="Destination directory for GRAPH_REPORT.md, graph.json, and graph.html",
    )
    parser.add_argument(
        "--include-tests",
        action="store_true",
        help="Include test files in the graph corpus (default: production code only)",
    )
    args = parser.parse_args()

    repo = args.repo.resolve()
    output = args.out.resolve()
    output.mkdir(parents=True, exist_ok=True)

    raw_paths = check_output(
        ["git", "-C", str(repo), "ls-files", "-z", "-c", "-o", "--exclude-standard"]
    ).decode("utf-8")
    files: list[Path] = []
    for entry in raw_paths.split("\0"):
        if not entry:
            continue
        rel = Path(entry)
        if rel.parts[0].startswith(".") or rel.parts[0] == "graphify-out":
            continue
        if rel.suffix not in CODE_EXTENSIONS:
            continue
        if not args.include_tests and is_test_file(rel):
            continue
        abs_path = repo / rel
        if abs_path.is_file() and not abs_path.is_symlink():
            files.append(abs_path)

    data = extract(files)
    graph = build_from_json(data)
    groups = cluster(graph)
    labels = {i: f"Community {i}" for i in groups}
    stats = {
        "total_files": len(files),
        "total_words": sum(len(p.read_bytes().split()) for p in files),
    }
    report = generate(
        graph,
        groups,
        score_all(graph, groups),
        labels,
        god_nodes(graph),
        surprising_connections(graph, groups),
        stats,
        {"input": 0, "output": 0},
        repo.name,
        suggested_questions=suggest_questions(graph, groups, labels),
    )
    (output / "GRAPH_REPORT.md").write_text(report, encoding="utf-8")
    to_json(graph, groups, str(output / "graph.json"))
    html_path = output / "graph.html"
    to_html(graph, groups, str(html_path), community_labels=labels)
    sanitize_graph_html(html_path)
    print(f"Generated sanitized Graphify artifacts in {output} ({len(files)} files)")


if __name__ == "__main__":
    main()
