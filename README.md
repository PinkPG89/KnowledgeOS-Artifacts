# KnowledgeOS Artifacts (Archify · Graphify)

이 저장소는 [KnowledgeOS](https://github.com/PinkPG89/KnowledgeOS) 메인 코드 저장소의 Git 히스토리·라이선스 순수성(`Apache-2.0`)을 유지하기 위해 **Archify 아키텍처 다이어그램**과 **Graphify 코드 그래프 산출물**을 분리 보관·동기화하는 전용 저장소입니다.

## 디렉터리 구조

```text
KnowledgeOS-Artifacts/
├── archify/
│   ├── analysis/
│   │   ├── candidate.archify.md                     # Archify Explainer 프로젝트 분석 결과서 원본
│   │   └── knowledgeos-project-analysis-report.html # 오프라인 자립형 프로젝트 분석 결과서 HTML
│   └── latest/
│       ├── candidate.json                  # Archify 아키텍처 명세 (소스 코드 라인 근거 포함)
│       └── knowledgeos-architecture.html   # 독립 실행형 아키텍처 HTML 뷰어
├── graphify/
│   ├── build.py                            # KnowledgeOS 저장소에서 Graphify 산출물 재생성 + DOM XSS·오프라인 번들·CSP 패치
│   ├── vendor/
│   │   ├── vis-network.min.js              # SHA-256 고정 vis-network@9.1.9 UMD 오프라인 번들
│   │   └── LICENSE-vis-network-MIT.txt     # vis-network MIT 라이선스 고지
│   └── latest/
│       ├── GRAPH_REPORT.md                 # 커뮤니티·God Node·지식 공백 분석 리포트
│       ├── graph.json                      # 추출 그래프 데이터
│       └── graph.html                      # 오프라인 자립형 코드 그래프 뷰어 (DOM API 안전 렌더링 + CSP 적용)
└── scripts/
    └── sync-from-knowledgeos.sh            # 메인 저장소의 최신 산출물을 latest/로 안전 복사
```

## 리눅스 서버 ↔ Mac mini 동기화 흐름

### 1. 산출물 갱신 및 푸시 (리눅스 서버 또는 Mac mini)

```bash
# (선택) Graphify 산출물을 KnowledgeOS 메인 저장소 기준으로 재생성 (uv로 graphifyy 자동 실행)
uv run --python 3.12 --with graphifyy graphify/build.py --repo ../KnowledgeOS --out graphify/latest

# 메인 저장소의 최신 .archify / graphify-out 산출물을 latest/로 동기화 (--archify-only / --graphify-only 지원)
./scripts/sync-from-knowledgeos.sh ../KnowledgeOS

# 변경 확인 후 커밋·푸시
git status --short
git add archify/latest graphify/latest
git commit -m "chore(artifacts): update archify and graphify snapshots"
git push origin main
```

### 2. Mac mini에서 최신 산출물 열람 및 시각 검증

```bash
git pull --ff-only origin main
open archify/latest/knowledgeos-architecture.html
open graphify/latest/graph.html
```

## 보안 및 위생 원칙

- **로컬 절대 경로 및 임시 실행본 제외**: `.archify/`의 `*.finalize*.json`, `*.browser-check.json`, `review-*/` 및 `graphify-out/cache/`는 커밋하지 않습니다.
- **`graph.html` 안전 렌더링 및 오프라인 자립**: `graphify/build.py`와 `sync-from-knowledgeos.sh`는 `graph.html`의 `showInfo()`/`LEGEND` 렌더링에서 무이스케이프 `innerHTML`과 인라인 `onclick`을 제거하고 `textContent` 기반 DOM API로 자동 치환합니다. 또한 외부 CDN(`unpkg.com`)을 제거하고 SHA-256이 검증된 로컬 `vis-network@9.1.9` UMD 번들을 인라인하며 `Content-Security-Policy` 메타 태그(`default-src 'none'; ...; connect-src 'none'`)를 삽입해 외부망 차단 환경에서도 안전하게 열람할 수 있습니다.
- **라이선스 분리**: Archify 독립 실행 HTML에는 서드파티 아이콘 고지문이 내장되어 있으므로 메인 `KnowledgeOS` 소스 저장소와 분리 유지합니다.
