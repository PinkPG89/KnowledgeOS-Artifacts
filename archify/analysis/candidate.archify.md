# KnowledgeOS 프로젝트 아키텍처·코드 분석 결과서 {#kos-project-analysis}

KnowledgeOS `adcd61c` 기준 4개 서브프로젝트(`196`개 파일, `75,227` LOC)를 Archify 정적 분석한 결과 오류 `0`건, 경고 `24`건, 정보 `57`건으로 **4개 모듈 모두 기본 `failOn=warning` 기준 `attention`(검사 실패) 판정**입니다. 경고의 83%(`20`건)는 `apps/desktop`(`11`건)과 `frontend`(`9`건) UI 계층에 집중되어 있습니다.

- 정적 오류 0건은 오류급 정적 규칙 미검출을 의미할 뿐이며, 보안·데이터 무결성·운영 안정성을 입증하지 않습니다.
- `c303798`·`adcd61c` 검증에서 원격 삭제·이동 권한 실패 차단, Vault 쓰기 장애 감지, 임시 PostgreSQL `18.7` 포함 Backend `355`건과 Desktop `30`건 테스트를 재확인했습니다.[](source:sync-client)[](source:health-ready)
- 호스팅 인증은 PostgreSQL(`PgAuthStore`)을, 객체 저장은 설정에 따라 SQLite 또는 PostgreSQL(`PgObjectStorage`)을 사용하며 `18.7`은 격리 검증 버전입니다.[](source:pg-auth)[](source:state-object)
- 배포 서버는 `/api/ready`·`/api/web/auth-config`가 `404`인 구형 배포이므로 `adcd61c`은 리허설 후보로 구분하고, 실제 운영 반영과 실 Vault 전환은 별도 승인 전 보류합니다.

@answer scope="KnowledgeOS adcd61c · 4개 모듈 분석·판정"
@meta locale=ko repo_url=https://github.com/PinkPG89/KnowledgeOS repo_revision=adcd61c61fd43941c3531322a8e3c1bf6f42dcf4

@source sync-client title="SyncStore 원격 삭제 선행 저널·실패 처리" path=backend/src/infrastructure/sync_store/client.rs lines=1122:1215
@source sync-recover title="선행 journal 중단 복구 재대조" path=backend/src/infrastructure/sync_store/client.rs lines=90:120
@source sync-disk title="Vault 파일 안전 제거 헬퍼" path=backend/src/infrastructure/sync_store/client_disk.rs lines=602:621
@source sync-scan title="백엔드 경고 1: 증분 Vault 스캔" path=backend/src/infrastructure/sync_store/server_db.rs lines=142:224
@source key-schema title="백엔드 경고 2: SQLite 키 메타데이터 스키마 초기화" path=backend/src/infrastructure/key_metadata_store/schema.rs lines=220:292
@source pg-auth title="PostgreSQL 호스팅 인증 저장소 (PgAuthStore)" path=backend/src/infrastructure/web_account_pg/mod.rs lines=188:234
@source state-object title="설정별 SQLite/PostgreSQL 객체 저장소 선택" path=backend/src/state.rs lines=400:439
@source pg-object title="PostgreSQL 객체 카탈로그 저장소 (PgObjectCatalog)" path=backend/src/infrastructure/object_pg.rs lines=22:89
@source health-ready title="Readiness Vault 쓰기 프로브" path=backend/src/api/health.rs lines=106:163
@source state-probe title="AppState 쓰기 필수 판정 (vault_write_required)" path=backend/src/state.rs lines=147:158
@source desktop-md title="데스크톱 경고: 인라인 토큰 분해" path=apps/desktop/src/app/markdown_view.rs lines=664:820
@source desktop-doc title="데스크톱 경고: 문서 패널 중첩 깊이 9" path=apps/desktop/src/app/ui_document.rs lines=32:120
@source desktop-replies title="데스크톱 경고: 응답 적용 분기" path=apps/desktop/src/app/replies.rs lines=34:120
@source desktop-ws title="데스크톱 경고: DemoVault 처리기·대형 파일" path=apps/desktop/src/workspace.rs lines=607:700
@source web-docpane title="웹 경고 1: DocumentPane 복잡도 80" path=frontend/src/react/document/DocumentPane.tsx lines=71:160
@source web-workflow title="웹 경고 2: useDocumentWorkflow 복잡도 63" path=frontend/src/react/document/useDocumentWorkflow.ts lines=24:120
@source web-tree title="웹 경고 3: FileTreePanel 복잡도 61" path=frontend/src/react/navigation/FileTreePanel.tsx lines=51:140
@source galaxy-screen title="Galaxy 경고 1: NoteScreen 복잡도 38" path=apps/galaxy/app/src/main/kotlin/dev/pinkpg/knowledgeos/galaxy/ui/NoteScreen.kt lines=62:140
@source galaxy-sync title="Galaxy 경고 2: applySnapshot 중첩 깊이 6" path=apps/galaxy/app/src/main/kotlin/dev/pinkpg/knowledgeos/galaxy/sync/PortableVaultSyncEngine.kt lines=206:304

## 시스템 구성과 핵심 경계는 어떻게 연결되는가? {#system-architecture}

@architecture id=kos-arch title="KnowledgeOS 4개 모듈과 저장소·장애 복구 경계"
| web | Web PWA (React) | frontend | source:web-docpane |
| desktop | Desktop App (Rust) | frontend | source:desktop-doc |
| galaxy | Galaxy App (Kotlin) | frontend | source:galaxy-screen |
| backend | Axum Backend (Rust) | backend | source:state-probe |
| ready | Readiness 쓰기 프로브 | security | source:health-ready |
| sync | 선행 journal 장애 복구 | backend | source:sync-client |
| vault | Portable Vault · SQLite | database | source:sync-disk |
| pg | PostgreSQL 인증·객체 (선택) | database | source:pg-auth |
| web > backend | REST · Sync · PWA | |
| desktop > backend | 내장 LocalCore · Sync | |
| galaxy > backend | Sync v1 · Ink Object | |
| backend > ready | /api/ready 검사 | security |
| backend > sync | 스냅샷 · 변경 적용 | |
| ready > vault | 4KiB 프로브 쓰기·삭제 | security |
| sync > vault | 저널→파일→DB→재대조 | emphasis |
| backend > pg | 인증 · 선택 객체 DB | |

@steps id=arch-walkthrough
| backend-core | Axum Backend (Rust) | 단일 Rust/Axum 코어가 REST, Streamable HTTP `/mcp`, 동기화 v1, AI 초안을 제공합니다. `AppState::vault_write_required`가 쓰기 필수 구성을 판정합니다. | kos-arch | backend |
| readiness-gate | Readiness 쓰기 프로브 | 쓰기 필수 구성에서 `/api/ready`가 숨김 4KiB 임시 파일 생성·`sync_data`·즉시 삭제로 권한(`0555`)·`ENOSPC`·I/O 장애를 `503 not_ready`로 감지하고 `/api/health`는 `200 ok`를 유지합니다. | kos-arch | ready |
| sync-journal | 선행 journal 장애 복구 | 원격 삭제·이동·쓰기를 선행 저널 기록(`pending`)→파일 작업(원자 쓰기·안전 삭제)→DB 완료(`completed`)→중단 시 재대조(`recover_incomplete_local_journals`) 흐름으로 처리합니다. | kos-arch | sync |
| storage-pg | PostgreSQL 인증·객체 (선택) | 호스팅 인증은 `PgAuthStore`를 사용하고, 객체 저장소는 `KNOWLEDGEOS_POSTGRES_URL` 설정에 따라 `SQLite` 또는 `PostgreSQL`(`PgObjectStorage`)을 선택합니다. | kos-arch | pg |
| client-ui | Web PWA (React) | `frontend`는 `40`개 파일(`8,470` LOC) 중 `src/react`에 57%가 집중되어 있으며 `DocumentPane`·`useDocumentWorkflow`·`FileTreePanel`이 주요 분할 후보입니다. | kos-arch | web |
| desktop-ui | Desktop App (Rust) | `apps/desktop`은 로컬 Axum 프로세스를 내장 관리하며 Markdown 렌더링과 문서 패널(`markdown_view.rs`, `ui_document.rs`)에 경고가 집중되어 있습니다. | kos-arch | desktop |
| galaxy-ui | Galaxy App (Kotlin) | Jetpack Ink 필기와 다중 페이지 동기화를 담당합니다. 순환 의존이 0건이며 경고 2건(`NoteScreen`, `applySnapshot`)만 검출됩니다. | kos-arch | galaxy |

선행 journal 중단 복구(`recover_incomplete_local_journals`)는 기동 시 미완료 `pending` 항목을 디스크 해시와 재대조해 적용 완료·롤백·충돌 격리로 수렴시킵니다.[](source:sync-recover) 객체 저장소 어댑터 선택은 `initialize_object_storage`에서 결정되며 PostgreSQL 객체 스키마는 `PgObjectCatalog`가 초기화합니다.[](source:state-object)[](source:pg-object)

## 모듈별 코드 규모와 정적 진단 판정은 어떠한가? {#module-metrics}

Archify Code Analysis는 `rust-syn@2.0.119`, `typescript@5.9.3`, `kotlin-source@1` 어댑터로 4개 서브프로젝트의 작업 트리를 파싱 오류 0건으로 분석했습니다. 합계는 파일 `116 + 23 + 40 + 17 = 196`개, 코드 `48,845 + 13,244 + 8,470 + 4,668 = 75,227` LOC, 진단 `21 + 30 + 25 + 5 = 81`건(오류 `0`, 경고 `2 + 11 + 9 + 2 = 24`, 정보 `19 + 19 + 16 + 3 = 57`)이며 네 모듈 모두 기본 `failOn=warning` 기준 `attention`(검사 실패)입니다.

@callout level=warning title="정적 판정 한계 및 제외 범위"
| 4개 모듈 모두 기본 `failOn=warning` 게이트에서 `attention`(검사 실패) 판정을 받았습니다. 정적 오류 0건은 런타임 보안·데이터 무결성·운영 안정성을 보장하지 않습니다. |
| 분석 대상은 커밋 `adcd61c`의 깨끗한 작업 트리이며, `frontend`(18개)와 `apps/galaxy`(10개)는 테스트·생성 파일을 제외했습니다. |

```mermaid title="모듈별 정적 진단 분포 (Archify 실측, 4개 모듈 모두 failOn=warning 실패)"
xychart-beta
  x-axis ["backend", "desktop", "frontend", "galaxy"]
  y-axis "진단 건수" 0 --> 22
  bar "경고(warning)" [2, 11, 9, 2]
  bar "정보(info)" [19, 19, 16, 3]
```

| 모듈 (언어) | 분석 파일 · LOC | 오류 / 경고 / 정보 (`failOn=warning`) |
| --- | --- | --- |
| `backend` (Rust) | 116개 · 48,845 LOC | 0 / 2 / 19 {caution:attention · 실패} |
| `apps/desktop` (Rust) | 23개 · 13,244 LOC | 0 / 11 / 19 {bad:attention · UI 집중} |
| `frontend` (TypeScript) | 40개 · 8,470 LOC | 0 / 9 / 16 {bad:attention · UI 집중} |
| `apps/galaxy` (Kotlin) | 17개 · 4,668 LOC | 0 / 2 / 3 {caution:attention · 실패} |

## 백엔드 · Galaxy 경고는 무엇인가? {#backend-galaxy-hotspots}

경고 24건은 모두 함수 복잡도(`complexity/function` 21건)와 파일·모듈 집중도(`coupling/concentration` 3건)에서 나왔습니다. Rust 모듈의 `coupling/import-cycle`(백엔드 5건, 데스크톱 2건)은 컴파일 타임 `mod`/`use` 선언 관계이므로 모두 정보(info) 수준입니다.

| 위치 · 심볼 | 실측 지표 | 권장 정리 방향 |
| --- | --- | --- |
| `server_db.rs:142` `scan_vault_files_incremental`[](source:sync-scan) | 중첩 깊이 6 · 83줄 | 엔트리 판정·캐시 갱신 헬퍼 분리 |
| `schema.rs:220` `KeyMetadataStore::initialize`[](source:key-schema) | 중첩 깊이 6 · 73줄 | SQLite 키 스키마 검증·마이그레이션 분리 |
| `NoteScreen.kt:62` `NoteScreen`[](source:galaxy-screen) | 순환 복잡도 38 · 582줄 {caution:집중} | 상단 바·SAF 다이얼로그·필기 호스트 분리 |
| `PortableVaultSyncEngine.kt:206` `applySnapshot`[](source:galaxy-sync) | 중첩 깊이 6 · 99줄 | 페이지 소비와 충돌 판정 헬퍼 분리 |

## Desktop · Frontend 핵심 핫스팟은 어디인가? {#client-hotspots}

전체 경고 24건 중 20건(`83%`)이 데스크톱(`11`건)과 웹 PWA(`9`건)의 편집기·문서 패널·워크플로 훅에 몰려 있습니다.

| 위치 · 심볼 | 실측 지표 | 권장 정리 방향 |
| --- | --- | --- |
| `DocumentPane.tsx:71` `DocumentPane`[](source:web-docpane) | 순환 복잡도 80 · 676줄 {bad:최상위} | 미리보기·메타데이터·첨부 배너 하위 컴포넌트화 |
| `useDocumentWorkflow.ts:24` `useDocumentWorkflow`[](source:web-workflow) | 순환 복잡도 63 · 351줄 {bad:고복잡도} | 저장·충돌 복구·자동 초안 훅 분리 |
| `FileTreePanel.tsx:51` `FileTreePanel`[](source:web-tree) | 순환 복잡도 61 · 298줄 {caution:고복잡도} | 트리 노드 렌더러와 이동·휴지통 모달 분리 |
| `ui_document.rs:32` `Workspace::document_pane`[](source:desktop-doc) | 중첩 깊이 9 · 746줄 {bad:깊은 중첩} | 열람·편집·분할 레이아웃 메서드 분리 |
| `markdown_view.rs:664` `split_interactive_atoms`[](source:desktop-md) | 복잡도 38 · 깊이 6 · 파일 1,756줄 {caution:대형 파일} | 파서·위키링크 해석과 egui 렌더링 분리 |
| `replies.rs:34` `Workspace::apply`[](source:desktop-replies) | 순환 복잡도 35 · 230줄 | 응답 종류별 상태 전이 핸들러 분리 |
| `workspace.rs:607` `DemoVault::handle`[](source:desktop-ws) | 복잡도 35 · 파일 1,507줄 | 데모 처리기와 운영 상태 로직 분리 |

## 운영 준비도 검증 현황과 리허설·운영 구분은 어떠한가? {#readiness-status}

`adcd61c`(백엔드 P0 수정 `c303798` + 데스크톱 기동 진단 로그 `adcd61c`)은 격리 환경 검증을 통과한 **리허설 후보**이며, 실제 운영 반영과는 엄격히 구분해야 합니다. 현재 배포 서버는 `/api/ready`와 `/api/web/auth-config`가 모두 `404`인 구형 배포 상태입니다.

@facts id=verification-facts
| 기준 커밋 | `adcd61c` (리허설 후보 · Linux x86_64 비관리자 `uid=1000`) |
| 원격 삭제·이동 권한 실패 | `0555` 차단 시 HTTP `500`, `cursor 1` 유지, 권한 복구 후 잘못된 `create 0`건 |
| Vault 권한·DB·용량 프로브 | `0755→0555→0755`에서 `/api/ready` `200→503→200`, `/api/health` `200` 유지 (DB 중단·4KiB `ENOSPC` 모두 `503` 확인) |
| 최신 실행 테스트 | Backend `355`건(격리 임시 PostgreSQL `18.7` 포함), Desktop `30`건 통과 |
| 이전 기준선 (`13e0ca5`) | Web `63`건(`npm run validate`), Galaxy Debug·Release 각 `22`건 통과 (이번 턴 미재실행) |

| 구분 | 현재 상태 | 근거 및 승인 경계 |
| --- | --- | --- |
| 리허설 후보 (`adcd61c`) | 격리 검증 통과 {good:후보 준비} | Backend `355`건·Desktop `30`건 및 권한·DB·`ENOSPC` 실바이너리 E2E 통과 |
| 클라이언트 잔여 범위 | 기준선 유지 · 실기기 남음 {caution:부분 남음} | Web `63`·Galaxy `22×2` 이전 기준선; Windows/macOS/Galaxy 실기기 및 P1 기능 남음 |
| 실제 운영 배포 서버 | 구형 배포 유지 {bad:운영 미반영} | `/api/ready`·`/api/web/auth-config` `404`; 운영 반영·실 Vault 변경은 별도 승인 필요 |

## 다음 실행 체크리스트 {#next-actions}

- [ ] 별도 승인 후 리허설 후보(`adcd61c` 이상)의 운영 배포 이미지를 갱신하고 `/api/ready`, `/api/web/auth-config`, k3s 프로브 전환을 검증한다.
- [ ] Frontend 최상위 핫스팟 `DocumentPane.tsx`(복잡도 80)와 `useDocumentWorkflow.ts`(복잡도 63)를 기능별 하위 컴포넌트·훅으로 분리한다.
- [ ] Desktop 대형 UI 모듈 `ui_document.rs`(깊이 9)와 `markdown_view.rs`(1,756줄)를 렌더링·파싱 단위로 분리한다.
- [ ] Galaxy P1 항목(올가미 선택 연결, PDF 원본 페이지 배경+주석 합성)을 구현하고 S펜·강제 종료 복원을 실기기에서 검증한다.
- [ ] Windows·macOS 실기기에서 `adcd61c` 데스크톱 기동 진단 로그(`desktop.log`)와 `Diagnose-KnowledgeOS.cmd`·ZIP 패키징을 수동 확인한다.
