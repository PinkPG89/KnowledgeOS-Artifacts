#!/usr/bin/env python3
"""Build sanitized Graphify artifacts from a KnowledgeOS checkout."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re
from subprocess import check_output
import tempfile
import shutil

TEST_PATH_MARKERS = ("/tests/", "/__tests__/", "/src/test/", "\\tests\\", "\\__tests__\\", "\\src\\test\\")
EXCLUDED_FILENAMES = {"package-lock.json", "tsconfig.vitest.json", "vitest.config.ts"}

VIS_NETWORK_VERSION = "9.1.9"
VIS_NETWORK_SHA256 = "f53f833ddb9bf97efe856bb0637d4fe88f39e39999c7e94a4b8afc8de8a1a2e5"
VENDOR_VIS_NETWORK = Path(__file__).resolve().parent / "vendor" / "vis-network.min.js"
CDN_SCRIPT_PATTERN = re.compile(
    r'<script\s+src="https://unpkg\.com/vis-network[^"]*"[^>]*>\s*</script>',
    re.DOTALL,
)
CSP_META_TAG = (
    '<meta http-equiv="Content-Security-Policy" '
    'content="default-src \'none\'; script-src \'unsafe-inline\'; '
    'style-src \'unsafe-inline\'; img-src data:; connect-src \'none\'; '
    'object-src \'none\'; base-uri \'none\'">'
)

SHOW_INFO_PATTERN = re.compile(
    r"function showInfo\(nodeId\)\s*\{.*?document\.getElementById\('info-content'\)\.innerHTML\s*=\s*[^;]+;\s*\}",
    re.DOTALL,
)

EMPTY_INFO_PATTERN = re.compile(
    r"""document\.getElementById\('info-content'\)\.innerHTML\s*=\s*'<span class="empty">Click a node to inspect it</span>';"""
)

SEARCH_CLEAR_PATTERN = re.compile(r"searchResults\.innerHTML\s*=\s*'';")

LEGEND_ITEM_PATTERN = re.compile(
    r"""item\.innerHTML\s*=\s*`<div class="legend-dot" style="background:\$\{c\.color\}"></div>\s*<span class="legend-label">\$\{c\.label\}</span>\s*<span class="legend-count">\$\{c\.count\}</span>`;""",
    re.DOTALL,
)

SAFE_SHOW_INFO = """function showInfo(nodeId) {
  const n = nodesDS.get(nodeId);
  if (!n) return;
  const infoEl = document.getElementById('info-content');
  infoEl.textContent = '';

  const fileType = n.file_type ?? n._file_type;
  const communityName = n.community_name ?? n._community_name ?? '';
  const sourceFile = n.source_file ?? n._source_file;
  const degree = n.degree ?? n._degree;
  const isMetaNode = !fileType && !sourceFile;

  const titleField = document.createElement('div');
  titleField.className = 'field';
  const bold = document.createElement('b');
  bold.textContent = String(n.label ?? '');
  titleField.appendChild(bold);
  infoEl.appendChild(titleField);

  const metaRows = [];
  if (!isMetaNode) {
    metaRows.push(['Type', fileType || 'unknown']);
  }
  metaRows.push(['Community', communityName]);
  if (!isMetaNode) {
    metaRows.push(['Source', sourceFile || '-']);
  } else if (n.member_count !== undefined && n.member_count !== null) {
    metaRows.push(['Members', n.member_count]);
  }
  metaRows.push(['Degree', degree]);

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
    header.style.color = 'var(--text-2, #aaa)';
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
      span.dataset.nid = String(nid);
      span.textContent = String(nb ? nb.label : nid);
      span.addEventListener('click', () => focusNode(nid));
      list.appendChild(span);
    });
    infoEl.appendChild(list);
  }
}"""

SAFE_EMPTY_INFO = """{
      const infoEl = document.getElementById('info-content');
      infoEl.textContent = '';
      const emptySpan = document.createElement('span');
      emptySpan.className = 'empty';
      emptySpan.textContent = 'Click a node to inspect it';
      infoEl.appendChild(emptySpan);
    }"""

SAFE_LEGEND_ITEM = """const dot = document.createElement('div');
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


def verify_sanitized_html(html_text: str) -> None:
    """Fail closed if unsafe sinks, CDN scripts, or missing CSP remain in graph.html."""
    vis_marker = f"/* vendored vis-network@{VIS_NETWORK_VERSION} sha256:{VIS_NETWORK_SHA256} */"
    is_large_canvas = 'id="graphify-payload"' in html_text
    if not is_large_canvas and vis_marker not in html_text:
        raise RuntimeError(
            "graph.html verification failed: neither vendored vis-network marker nor large-canvas payload found"
        )
    if "Content-Security-Policy" not in html_text:
        raise RuntimeError("graph.html verification failed: CSP meta tag missing")
    if "unpkg.com" in html_text or "https://cdn." in html_text:
        raise RuntimeError("graph.html verification failed: external CDN script reference remains")
    if re.search(r"<script[^>]+src=", html_text, re.IGNORECASE):
        raise RuntimeError("graph.html verification failed: external <script src=...> tag remains")
    if ".innerHTML" in html_text:
        # Strip inline vendor script before scanning graphify wrapper JS
        wrapper_only = re.sub(
            r"<script>/\* vendored vis-network@.*?</script>",
            "",
            html_text,
            flags=re.DOTALL,
        )
        if ".innerHTML" in wrapper_only:
            raise RuntimeError("graph.html verification failed: .innerHTML sink remains in wrapper JS")


def sanitize_graph_html(html_path: Path) -> bool:
    """Sanitize graphify HTML: DOM XSS removal, offline vendored vis-network inline, and strict CSP."""
    content = html_path.read_text(encoding="utf-8", errors="replace")
    original = content

    if SHOW_INFO_PATTERN.search(content):
        content = SHOW_INFO_PATTERN.sub(lambda _: SAFE_SHOW_INFO, content, count=1)
    if EMPTY_INFO_PATTERN.search(content):
        content = EMPTY_INFO_PATTERN.sub(lambda _: SAFE_EMPTY_INFO, content)
    if SEARCH_CLEAR_PATTERN.search(content):
        content = SEARCH_CLEAR_PATTERN.sub("searchResults.textContent = '';", content)
    if LEGEND_ITEM_PATTERN.search(content):
        content = LEGEND_ITEM_PATTERN.sub(lambda _: SAFE_LEGEND_ITEM, content, count=1)

    if "Content-Security-Policy" not in content and '<meta charset="UTF-8">' in content:
        content = content.replace(
            '<meta charset="UTF-8">',
            f'<meta charset="UTF-8">\n{CSP_META_TAG}',
            1,
        )

    if CDN_SCRIPT_PATTERN.search(content):
        vis_bundle = load_verified_vis_network()
        inline_tag = (
            f"<script>/* vendored vis-network@{VIS_NETWORK_VERSION} sha256:{VIS_NETWORK_SHA256} */\n"
            f"{vis_bundle}\n</script>"
        )
        content = CDN_SCRIPT_PATTERN.sub(lambda _: inline_tag, content, count=1)

    verify_sanitized_html(content)
    changed = content != original
    if changed:
        html_path.write_text(content, encoding="utf-8")
    return changed


def is_test_file(rel: Path) -> bool:
    as_posix = f"/{rel.as_posix()}"
    name = rel.name
    return (
        any(marker in as_posix for marker in TEST_PATH_MARKERS)
        or name in ("tests.rs",)
        or name.endswith((".spec.ts", ".spec.tsx", ".test.ts", ".test.tsx", "Test.kt", "_test.rs"))
    )


def normalize_relative_path(value: str, repo_prefix: str) -> str:
    if not value:
        return value
    normalized = value.replace("\\", "/")
    if normalized.startswith(repo_prefix):
        return normalized[len(repo_prefix) :]
    return normalized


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
    parser.add_argument(
        "--include-untracked",
        action="store_true",
        help="Include untracked working-tree files in addition to git-tracked files",
    )
    parser.add_argument(
        "--node-limit",
        type=int,
        default=10000,
        help="Maximum node count allowed for HTML visualization (default: 10000)",
    )
    args = parser.parse_args()

    repo = args.repo.resolve()
    output = args.out.resolve()
    repo_prefix = repo.as_posix().rstrip("/") + "/"
    commit_sha = check_output(["git", "-C", str(repo), "rev-parse", "HEAD"]).decode("utf-8").strip()

    git_cmd = ["git", "-C", str(repo), "ls-files", "-z"]
    if args.include_untracked:
        git_cmd.extend(["-c", "-o", "--exclude-standard"])
    raw_paths = check_output(git_cmd).decode("utf-8")

    files: list[Path] = []
    for entry in raw_paths.split("\0"):
        if not entry:
            continue
        rel = Path(entry)
        if rel.parts[0].startswith(".") or rel.parts[0] == "graphify-out":
            continue
        if rel.name in EXCLUDED_FILENAMES:
            continue
        if rel.suffix not in CODE_EXTENSIONS:
            continue
        if not args.include_tests and is_test_file(rel):
            continue
        abs_path = repo / rel
        if abs_path.is_file() and not abs_path.is_symlink():
            files.append(abs_path)

    data = extract(files)
    for node in data.get("nodes", []):
        if isinstance(node.get("source_file"), str):
            node["source_file"] = normalize_relative_path(node["source_file"], repo_prefix)
    for edge in data.get("edges", []):
        if isinstance(edge.get("source_file"), str):
            edge["source_file"] = normalize_relative_path(edge["source_file"], repo_prefix)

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
    report = report.replace(repo_prefix, "")
    report = f"<!-- source_repo: {repo.name} | source_revision: {commit_sha} -->\n" + report

    output.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix=".graphify-staging-", dir=str(output.parent)) as tmp_str:
        staging = Path(tmp_str)
        report_path = staging / "GRAPH_REPORT.md"
        json_path = staging / "graph.json"
        html_path = staging / "graph.html"

        report_path.write_text(report, encoding="utf-8")
        to_json(graph, groups, str(json_path))

        # Embed source revision metadata and guarantee relative paths in graph.json
        graph_doc = json.loads(json_path.read_text(encoding="utf-8"))
        graph_doc.setdefault("graph", {})["source_revision"] = commit_sha
        for node in graph_doc.get("nodes", []):
            if isinstance(node.get("source_file"), str):
                node["source_file"] = normalize_relative_path(node["source_file"], repo_prefix)
        json_text = json.dumps(graph_doc, ensure_ascii=False, indent=2)
        if repo_prefix in json_text:
            raise RuntimeError("Absolute repository path leaked into graph.json")
        json_path.write_text(json_text, encoding="utf-8")

        to_html(
            graph,
            groups,
            str(html_path),
            community_labels=labels,
            node_limit=max(args.node_limit, graph.number_of_nodes() + 100),
        )
        sanitize_graph_html(html_path)
        html_text = html_path.read_text(encoding="utf-8")
        if repo_prefix in html_text:
            html_text = html_text.replace(repo_prefix, "")
            verify_sanitized_html(html_text)
            html_path.write_text(html_text, encoding="utf-8")

        for name in ("GRAPH_REPORT.md", "graph.json", "graph.html"):
            shutil.move(str(staging / name), str(output / name))

    print(
        f"Generated sanitized Graphify artifacts in {output} "
        f"({len(files)} files, {graph.number_of_nodes()} nodes, {graph.number_of_edges()} edges, rev {commit_sha[:7]})"
    )


if __name__ == "__main__":
    main()
