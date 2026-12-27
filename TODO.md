# KnowledgeOS-Artifacts TODO

## 2026-12-27 최신화 기록

KnowledgeOS `main` `13e0ca5` 기준으로 Archify(`archify/latest/*`, 소스 참조 71건 검증 및 `validate`/`deliver`/`check`/헤드리스 Chromium `browser-check` 통과)와 Graphify(`graphify/latest/*`, 232개 추적 프로덕션 파일 · 6,183개 노드 · 16,829개 간선, 로컬 절대 경로 0건, 외부 CDN 0건, CSP 적용)를 갱신했다.

(이전 기록: `d7765c6` — 71건 소스 참조, 232개 파일 · 6,148개 노드 · 16,640개 간선 / `69173b5` — 70건 소스 참조, 232개 파일 · 6,118개 노드 · 16,537개 간선.)

## 2026-12-26 Mac mini 점검

`main`의 `470eba0`과 KnowledgeOS `8cfb8ca`를 대조했다. **기존 HTML은 열람 가능하다. 생성·동기화 절차는 새 체크아웃에서 재현되지 않았다.**

- [x] Archify 후보의 저장소 SHA가 일치하고 소스 참조 70건의 파일과 줄 범위가 유효하다. 인용 내용의 의미까지 검증한 것은 아니다. macOS arm64 Chrome에서 `browser-check` 기본 검사(배치·가독성·뷰어·테마)가 통과했다.
- [x] Graphify HTML을 로컬 Chrome headless에서 열어 그래프 canvas 생성을 확인했다. 벤더 JS SHA-256은 스크립트의 고정값과 일치한다. JSON과 보고서는 3,240개 노드와 5,309개 간선으로 일치한다. 검색·선택·대규모 그래프 응답성은 미검증이다.

### P1 · 갱신 신뢰성

- [x] **동기화 실패와 부분 교체 방지.** `scripts/sync-from-knowledgeos.sh`가 `.archify`/`graphify-out` 부재 시 실패하지 않고 기존 스냅샷을 보존하며 `--archify-only`/`--graphify-only` 분리와 임시 스테이징 검증 후 교체를 지원하도록 보완했다. (실패 시나리오 자동 회귀 테스트는 후속 보강.)
- [ ] **빌드 환경 명시.** `uv run --python 3.12 --with graphifyy`로 Mac에서 재생성(`graphifyy==0.9.134`)을 확인하고 README에 반영했다. 버전 잠금 파일(`requirements.lock` 등)과 Chrome 검색·노드 선택 검증이 남아 있다.
- [ ] **출처 검증 복구.** `.gitignore`에서 제외한 `*.delivery.json`이 없어 `check`와 `browser-check` 모두 `--require-provenance`에서 실패한다. 경로 정보가 노출되지 않는 검증 가능한 배포 묶음 또는 고정 소스에서 재생성하는 절차를 제공한다. 새 체크아웃에서 엄격 검사 두 개를 통과시킨다.
- [x] **HTML 후처리 검증.** `graphify/build.py:verify_sanitized_html`에서 CSP, 외부 CDN(`<script src=...>`, `unpkg.com`), `.innerHTML` 잔존, 대형 Canvas/벤더 번들 표식을 강제 검증해 실패 시 게시를 중단하도록 보완했다.

### P2 · 경로와 분석 잡음

- [x] **절대 경로 제거.** `graphify/build.py`가 `graph.json`, `GRAPH_REPORT.md`, `graph.html`에서 저장소 절대 경로 접두어를 제거하고 `source_revision` SHA(`69173b5`)를 기록하며 유출 시 빌드를 중단하도록 보완했다.
- [x] **프로덕션 범위 정리.** `graphify/build.py`의 기본 입력을 `git ls-files` 추적 파일로 제한하고 `tests.rs`, `/src/test/`, `*_test.rs`, `package-lock.json`, Vitest 설정을 제외했다. (`--include-tests` 비교 테스트 추가는 후속 보강.)
