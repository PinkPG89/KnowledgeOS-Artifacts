<!-- source_repo: KnowledgeOS | source_revision: 69173b59d799cba55e66787c2297ed958d5c5de9 -->
# Graph Report - KnowledgeOS  (2026-12-27)

## Corpus Check
- 232 files · ~203,726 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 6118 nodes · 16537 edges · 229 communities (185 shown, 44 thin omitted)
- Extraction: 97% EXTRACTED · 3% INFERRED · 0% AMBIGUOUS · INFERRED: 507 edges (avg confidence: 0.83)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- Community 0
- Community 1
- Community 2
- Community 3
- Community 4
- Community 5
- Community 6
- Community 7
- Community 8
- Community 9
- Community 10
- Community 11
- Community 12
- Community 13
- Community 14
- Community 15
- Community 16
- Community 17
- Community 18
- Community 19
- Community 20
- Community 21
- Community 22
- Community 23
- Community 24
- Community 25
- Community 26
- Community 27
- Community 28
- Community 29
- Community 30
- Community 31
- Community 32
- Community 33
- Community 34
- Community 35
- Community 36
- Community 37
- Community 38
- Community 39
- Community 40
- Community 41
- Community 42
- Community 43
- Community 44
- Community 45
- Community 46
- Community 47
- Community 48
- Community 49
- Community 50
- Community 51
- Community 52
- Community 53
- Community 54
- Community 55
- Community 56
- Community 57
- Community 58
- Community 59
- Community 60
- Community 61
- Community 62
- Community 63
- Community 64
- Community 65
- Community 66
- Community 67
- Community 68
- Community 69
- Community 70
- Community 71
- Community 72
- Community 73
- Community 74
- Community 75
- Community 76
- Community 77
- Community 78
- Community 79
- Community 80
- Community 81
- Community 82
- Community 83
- Community 84
- Community 85
- Community 86
- Community 87
- Community 88
- Community 89
- Community 90
- Community 91
- Community 92
- Community 93
- Community 94
- Community 95
- Community 96
- Community 97
- Community 98
- Community 99
- Community 100
- Community 101
- Community 102
- Community 103
- Community 104
- Community 105
- Community 106
- Community 107
- Community 108
- Community 109
- Community 110
- Community 111
- Community 112
- Community 113
- Community 114
- Community 115
- Community 116
- Community 117
- Community 118
- Community 119
- Community 120
- Community 121
- Community 122
- Community 123
- Community 124
- Community 125
- Community 126
- Community 127
- Community 128
- Community 129
- Community 130
- Community 131
- Community 132
- Community 133
- Community 134
- Community 135
- Community 136
- Community 137
- Community 138
- Community 139
- Community 140
- Community 141
- Community 142
- Community 143
- Community 144
- Community 145
- Community 146
- Community 147
- Community 148
- Community 149
- Community 150
- Community 151
- Community 152
- Community 153
- Community 154
- Community 155
- Community 156
- Community 157
- Community 158
- Community 159
- Community 160
- Community 161
- Community 162
- Community 163
- Community 164
- Community 165
- Community 166
- Community 167
- Community 168
- Community 169
- Community 170
- Community 171
- Community 172
- Community 173
- Community 174
- Community 175
- Community 176
- Community 177
- Community 178
- Community 179
- Community 180
- Community 181
- Community 182
- Community 183
- Community 184
- Community 185
- Community 186
- Community 187
- Community 188
- Community 189
- Community 190
- Community 191
- Community 192
- Community 193
- Community 194
- Community 195
- Community 196
- Community 197
- Community 198
- Community 199
- Community 200

## God Nodes (most connected - your core abstractions)
1. `ApiError` - 156 edges
2. `AppState` - 156 edges
3. `Timestamp` - 139 edges
4. `SyncStoreError` - 113 edges
5. `CanonicalPath` - 104 edges
6. `HostedAuthError` - 97 edges
7. `KeyMetadataStoreError` - 96 edges
8. `WebAccess` - 80 edges
9. `ObjectStorageError` - 73 edges
10. `MarkdownPath` - 71 edges

## Surprising Connections (you probably didn't know these)
- `router()` --references--> `patch`  [INFERRED]
  backend/src/api/admin.rs → deploy/k3s-hosted-accounts/kustomization.yaml
- `RemoteInkObject` --references--> `dev`  [EXTRACTED]
  apps/galaxy/app/src/main/kotlin/dev/pinkpg/knowledgeos/galaxy/sync/PortableVaultSyncEngine.kt → frontend/package.json
- `connect_device()` --calls--> `endpoint()`  [INFERRED]
  apps/desktop/src/sync.rs → apps/desktop/src/api.rs
- `fetch_remote_blob_text()` --calls--> `endpoint()`  [INFERRED]
  apps/desktop/src/sync.rs → apps/desktop/src/api.rs
- `get_local_status()` --calls--> `endpoint()`  [INFERRED]
  apps/desktop/src/sync.rs → apps/desktop/src/api.rs

## Import Cycles
- 1-file cycle: `apps/desktop/src/api.rs -> apps/desktop/src/api.rs`
- 1-file cycle: `backend/src/application/key_lifecycle_service.rs -> backend/src/application/key_lifecycle_service.rs`
- 1-file cycle: `backend/src/application/key_provisioning_challenge.rs -> backend/src/application/key_provisioning_challenge.rs`
- 1-file cycle: `backend/src/application/local_session_handoff.rs -> backend/src/application/local_session_handoff.rs`
- 1-file cycle: `backend/src/infrastructure/local_provisioning_token_store.rs -> backend/src/infrastructure/local_provisioning_token_store.rs`
- 1-file cycle: `backend/src/application/key_operation_reconciliation.rs -> backend/src/application/key_operation_reconciliation.rs`
- 1-file cycle: `backend/src/application/key_provisioning_approval.rs -> backend/src/application/key_provisioning_approval.rs`
- 1-file cycle: `backend/src/application/local_provisioning_bootstrap.rs -> backend/src/application/local_provisioning_bootstrap.rs`
- 1-file cycle: `backend/src/application/retrieval_service.rs -> backend/src/application/retrieval_service.rs`
- 1-file cycle: `backend/src/application/web_access/sessions.rs -> backend/src/application/web_access/sessions.rs`
- 1-file cycle: `backend/src/bounded_blocking.rs -> backend/src/bounded_blocking.rs`
- 1-file cycle: `backend/src/domain/key_lifecycle.rs -> backend/src/domain/key_lifecycle.rs`
- 1-file cycle: `backend/src/domain/knowledge_object/identity.rs -> backend/src/domain/knowledge_object/identity.rs`
- 1-file cycle: `backend/src/domain/knowledge_object/manifest.rs -> backend/src/domain/knowledge_object/manifest.rs`
- 1-file cycle: `backend/src/domain/path.rs -> backend/src/domain/path.rs`
- 1-file cycle: `backend/src/domain/retrieval.rs -> backend/src/domain/retrieval.rs`
- 1-file cycle: `backend/src/domain/security.rs -> backend/src/domain/security.rs`
- 1-file cycle: `backend/src/infrastructure/aead_payload_codec.rs -> backend/src/infrastructure/aead_payload_codec.rs`
- 1-file cycle: `backend/src/infrastructure/attachment.rs -> backend/src/infrastructure/attachment.rs`
- 1-file cycle: `backend/src/infrastructure/blob_store.rs -> backend/src/infrastructure/blob_store.rs`

## Communities (229 total, 44 thin omitted)

### Community 0 - "Community 0"
Cohesion: 0.03
Nodes (64): ByteSpan, ByteSpanDto, Confidence, default_policy_engine_blocks_credentials_and_requires_external_approval(), DetectionMethod, ImportedMetadata, LocalClassifier, Rule (+56 more)

### Community 1 - "Community 1"
Cohesion: 0.04
Nodes (53): INIT_SCHEMA_SQL, insert_published_object_tx(), object_summary_from_commit(), PgJob, PgObjectCatalog, PgObjectStorage, row_to_summary(), update_object_tx() (+45 more)

### Community 2 - "Community 2"
Cohesion: 0.04
Nodes (58): context_requires_evidence_and_unique_ids(), ContextPack, ContextPackDto, evidence(), EvidenceKind, Metadata, Note, OriginalMedia (+50 more)

### Community 3 - "Community 3"
Cohesion: 0.04
Nodes (42): KeyOperationAuditEvent, KeyOperationAuditOrigin, MigrationSnapshot, Recorded, KeyOperationAuditPage, KeyOperationAuditRepository, KeyOperationJournal, KeyOperationJournalInvariantError (+34 more)

### Community 4 - "Community 4"
Cohesion: 0.06
Nodes (35): approval(), approval_action_mismatch_is_rejected_before_key_generation_or_storage(), FakeSecureStore, FaultRepository, FaultRepositoryError, Injected, Store, FixedGenerator (+27 more)

### Community 5 - "Community 5"
Cohesion: 0.08
Nodes (54): KeyMetadata, KeyMetadataStore, activate_pointer_in_transaction(), database_error(), DATABASE_FILE_NAME, ensure_revision(), ensure_vault(), immediate_transaction() (+46 more)

### Community 6 - "Community 6"
Cohesion: 0.06
Nodes (55): corrupted_schema_is_replaced_and_concurrent_upserts_are_serialized(), CREATE_SCHEMA_SQL, DATABASE_FILE_NAME, database_paths(), delete_and_rebuild_are_projection_only_operations(), entry(), entry_from_row(), identity_conflict_never_reassigns_evidence() (+47 more)

### Community 7 - "Community 7"
Cohesion: 0.05
Nodes (52): case_fold_path_key(), detects_case_folding_collisions_while_preserving_original_path(), enforces_portable_sync_paths_across_windows_and_macos(), EntityKind, Attachment, Folder, KnowledgeObject, Markdown (+44 more)

### Community 8 - "Community 8"
Cohesion: 0.05
Nodes (44): normalize_new_directory_path(), error_message(), Pending, AiDraft, Create, Load, Login, Logout (+36 more)

### Community 9 - "Community 9"
Cohesion: 0.06
Nodes (34): validate_device_name(), JournalRecoveryReport, AuthenticatedDevice, ChangesPage, DEVICE_TOKEN_DOMAIN, ensure_local_journal_path_column(), ensure_vault_meta(), hash_device_token() (+26 more)

### Community 10 - "Community 10"
Cohesion: 0.08
Nodes (46): SearchQuery, count_term(), create_schema(), create_schema_in_transaction(), CREATE_SCHEMA_SQL, DATABASE_FILE_NAME, database_paths(), delete_in_transaction() (+38 more)

### Community 11 - "Community 11"
Cohesion: 0.10
Nodes (42): normalize_new_note_path(), EDITOR_FONT_SIZE, EDITOR_MONO_SIZE, ACCENT, BANNER_BG, BORDER, CANVAS, CODE_BG (+34 more)

### Community 12 - "Community 12"
Cohesion: 0.06
Nodes (50): Backlink, LinkKind, Markdown, MarkdownImage, Wiki, WikiEmbed, RestoreResult, TrashEntry (+42 more)

### Community 13 - "Community 13"
Cohesion: 0.05
Nodes (41): creates_and_reads_vault_scoped_key_without_debug_secret(), CredentialBackend, exact_delete_is_verified_and_missing_retry_is_idempotent(), exact_probe_returns_only_presence_and_missing_state(), existing_key_is_never_passed_to_overwriting_backend(), FakeCredentialBackend, GuardedOsKeyringStoreError, AmbiguousEntry (+33 more)

### Community 14 - "Community 14"
Cohesion: 0.10
Nodes (38): ConflictResolution, AcceptServer, KeepLocal, extract_conflict_row(), insert_journal_tx(), insert_outbox_tx(), load_local_entities_tx(), load_local_entity_by_path_tx() (+30 more)

### Community 15 - "Community 15"
Cohesion: 0.06
Nodes (36): aead_codec(), AeadCodecConfigError, InvalidWriteKeyId, WriteKeyIdTooLong, AeadCodecError, AuthenticationFailed, Candidate, Deserialize (+28 more)

### Community 16 - "Community 16"
Cohesion: 0.06
Nodes (60): DocumentMetadata, Heading, ResolvedLink, anchor_matches(), callout_korean_label(), ColumnAlign, Center, Left (+52 more)

### Community 17 - "Community 17"
Cohesion: 0.07
Nodes (41): IndexedMarkdownWriter, MarkdownDocument, MarkdownPath, SearchResult, accepts_empty_and_exact_limit_but_rejects_larger_content(), allows_only_one_concurrent_create_for_the_same_path(), concurrent_updates_with_one_base_hash_allow_only_one_success(), content_hash() (+33 more)

### Community 18 - "Community 18"
Cohesion: 0.08
Nodes (39): BlobId, BlobStore, BlobStoreError, BlobTooLarge, InputRead, IntegrityMismatch, Io, LockPoisoned (+31 more)

### Community 19 - "Community 19"
Cohesion: 0.07
Nodes (45): BacklinkResponse, LinkResponse, Backlink, DocumentHeading, DocumentMetadata, LinkKind, Markdown, MarkdownImage (+37 more)

### Community 20 - "Community 20"
Cohesion: 0.08
Nodes (5): ApiError, ErrorBody, ErrorEnvelope, map_exchange_error(), map_session_error()

### Community 21 - "Community 21"
Cohesion: 0.08
Nodes (44): assemble_context(), candidate_rejects_unattached_finding_and_nul_mask(), confidential(), credential(), credential_remote_context_is_denied_and_scope_is_rechecked(), evidence(), GovernedRetrievalService, GovernedRetrievalService<S> (+36 more)

### Community 22 - "Community 22"
Cohesion: 0.09
Nodes (35): ACCOUNT_HEADER, ApiTokenListResponse, auth_config(), AuthConfigResponse, check_optional_origin(), client_rate_limit_key(), cookie_name(), create_my_token() (+27 more)

### Community 23 - "Community 23"
Cohesion: 0.05
Nodes (33): accepts_nested_unicode_and_spaces(), accepts_underscore_system_directories(), attachment_path_accepts_images_and_pdf_and_rejects_other_extensions(), AttachmentKind, Gif, Jpeg, Pdf, Png (+25 more)

### Community 24 - "Community 24"
Cohesion: 0.08
Nodes (40): classify_existing_target(), create_manifest_temporary(), enforce_base_hash(), enforce_manifest_size(), enforce_next_revision(), ensure_directory(), manifest_hash_uses_canonical_sha256_tokens(), ManifestHash (+32 more)

### Community 25 - "Community 25"
Cohesion: 0.05
Nodes (45): AcceptDraftRequest, ACCOUNT_HEADER, classify_http_error(), conflict_and_duplicate_errors_decode_structured_backend_codes(), CreateDirectoryRequest, CreateDirectoryResponse, CreateFile, Credentials (+37 more)

### Community 26 - "Community 26"
Cohesion: 0.07
Nodes (10): InkAuthoringHost, ActiveStrokeSession, CommittedInkCanvasView, InkCoordinateMapper, InkBrush, InkSample, InkStroke, InkTool (+2 more)

### Community 27 - "Community 27"
Cohesion: 0.08
Nodes (36): Directory, Entry, Kind, Directory, File, LinkTargetKind, Attachment, Note (+28 more)

### Community 28 - "Community 28"
Cohesion: 0.07
Nodes (28): router(), router(), read_attachment(), router(), SHA256_HEADER, router(), health(), HealthResponse (+20 more)

### Community 29 - "Community 29"
Cohesion: 0.10
Nodes (22): Api, decode(), Document, document_endpoint(), document_path_segments_remain_distinct_from_url_syntax(), endpoint(), Error, Address (+14 more)

### Community 30 - "Community 30"
Cohesion: 0.07
Nodes (36): MoveResponse, UpdatedLinkResponse, ensure_parent_directories_safe(), is_descendant_of(), map_create_dir_error(), MovedKind, Directory, File (+28 more)

### Community 31 - "Community 31"
Cohesion: 0.07
Nodes (19): KeyLifecycleService, BoundedBlockingExecutorConfigurationError, ZeroLimit, approval(), CompletedNativeKeyOperation, Provisioned, Rotated, RotationCommitted (+11 more)

### Community 32 - "Community 32"
Cohesion: 0.08
Nodes (22): classifies_ready_uninitialized_and_review_required_purposes(), cross_checks_interrupted_operations_without_reading_secure_storage(), InterruptedKeyOperation, KeyLifecycleReviewItem, KeyLifecycleReviewReason, KeyLost, PublishIncomplete, RetirementTransitionIncomplete (+14 more)

### Community 33 - "Community 33"
Cohesion: 0.08
Nodes (42): FrontmatterStatus, Absent, Malformed, Parsed, MarkdownProjection, ProjectionLink, ProjectionLinkKind, Markdown (+34 more)

### Community 35 - "Community 35"
Cohesion: 0.08
Nodes (37): ActiveVaultIdentity, BINDING_PREFIX, concurrent_stores_converge_on_one_identity(), creates_private_identity_once_and_reloads_stable_ids(), FILE_NAME, invalid_schema_and_unknown_fields_fail_closed(), LOCK_FILE_NAME, MAX_RECORD_BYTES (+29 more)

### Community 36 - "Community 36"
Cohesion: 0.07
Nodes (27): active_pointer_rejects_unpublished_key_and_zero_generation(), ActiveKeyPointer, ActiveKeyPointerDto, invalid_state_transitions_and_timestamp_regression_are_rejected(), KEY_ID, KeyLifecycleError, InvalidProvisioningMetadata, InvalidStateTransition (+19 more)

### Community 37 - "Community 37"
Cohesion: 0.08
Nodes (21): KeyMaterialGenerator, LocalProvisioningTokenSource, creates_once_in_dedicated_service_and_loads_without_regeneration(), debug_does_not_expose_token_material_or_backend(), EntropyError, FailingGenerator, FakeBackend, FixedGenerator (+13 more)

### Community 38 - "Community 38"
Cohesion: 0.06
Nodes (18): account_role(), ACCOUNTS_POSTGRES_URL_ENV, bounded_pool_enforces_max_active_limit_and_releases_on_drop(), BoundedConnectionPool, BoundedConnectionPool<C>, configured_max_active_pg_connections(), connect(), DEFAULT_MAX_ACTIVE_PG_CONNECTIONS (+10 more)

### Community 39 - "Community 39"
Cohesion: 0.08
Nodes (25): acquire_writer_lock(), BACKEND_BIN_ENV, ensure_private_dir(), generate_ephemeral_hex_key(), generates_distinct_64_char_lowercase_hex_keys(), LOCAL_OWNER_ACCOUNT, LocalCore, LocalCoreError (+17 more)

### Community 40 - "Community 40"
Cohesion: 0.10
Nodes (10): SharePdfExporter, PublishedInkReceipt, SyncEndpointConfig, decodeInkDocumentV1(), encode(), InkCanvas, InkDocumentV1, InkLayer (+2 more)

### Community 41 - "Community 41"
Cohesion: 0.08
Nodes (37): apply_markdown_tool(), apply_tool_with_editor_state(), byte_to_char(), char_to_byte(), expanded_line_range(), find_toggle_button(), insert_block_snippet(), insert_code_block() (+29 more)

### Community 42 - "Community 42"
Cohesion: 0.17
Nodes (12): GalaxyOutboxEntry, GalaxySyncConflict, LocalNoteSearchHit, LocalVaultRepository, VaultNoteKind, INK, MARKDOWN, VaultNoteRecord (+4 more)

### Community 43 - "Community 43"
Cohesion: 0.11
Nodes (26): update_search_index_for_operation(), index_document(), IndexSyncError, Index, Path, Read, ScanIo, IndexSyncReport (+18 more)

### Community 44 - "Community 44"
Cohesion: 0.08
Nodes (29): TrustedLocalProvisioningBootstrap, LocalSessionHandoffConfigurationError, InvalidHandoffTimeToLive, InvalidSessionTimeToLive, ZeroHandoffCapacity, ZeroSessionCapacity, OsNativeKeyLifecycleRuntime, DEFAULT_BLOCKING_LIMIT (+21 more)

### Community 45 - "Community 45"
Cohesion: 0.06
Nodes (14): BLOB_ID, blob_ids_require_canonical_sha256_and_round_trip(), IdentityError, InvalidBlobId, InvalidMediaType, InvalidUuid, UuidV7Required, uuid_v7_id! (+6 more)

### Community 46 - "Community 46"
Cohesion: 0.08
Nodes (31): LaunchOption, Demo, LocalVault, Picker, main(), parse_cli_args(), app_data_dir(), default_attachment_dir() (+23 more)

### Community 47 - "Community 47"
Cohesion: 0.12
Nodes (30): action_name(), DEFAULT_AUDIT_PAGE_SIZE, execute_challenge(), ExecuteProvisioningChallengeRequest, is_challenge_id(), issue_challenge(), IssueProvisioningChallengeResponse, journal_stage_name() (+22 more)

### Community 48 - "Community 48"
Cohesion: 0.08
Nodes (35): DirectoryLoadStatus, TreeDirectoryState, TreeLoadError, TreeLoadResult, TreeNode, TreeNodeKind, appendVisibleChildren(), buildVisibleTreeItems() (+27 more)

### Community 49 - "Community 49"
Cohesion: 0.11
Nodes (9): PalmRejectionFilter, MainActivity, SamsungImportReport, SamsungNotesImporter, PdfAnnotationStore, PreservedPdfSource, LocalInkRepository, StoredMeta (+1 more)

### Community 50 - "Community 50"
Cohesion: 0.08
Nodes (26): fails_closed_for_missing_locked_and_wrong_length_keys(), FakeSecretReader, KEY_BYTES, map_keyring_error(), MAX_KEY_ID_CHARS, MAX_NAMESPACE_CHARS, NativeSecretReader, OsKeyringConfigError (+18 more)

### Community 51 - "Community 51"
Cohesion: 0.07
Nodes (30): AdminPanel(), approveUser(), revokeInvite(), saveUserPermissions(), submitInvite(), toggleUserStatus(), AdminPanelProps, AdminSection (+22 more)

### Community 52 - "Community 52"
Cohesion: 0.10
Nodes (11): access_from_fields(), intersect_token_access(), intersect_clamps_role_scope_and_strips_platform_admin(), PlatformRole, OpsAdmin, User, WebAccess, PgAuthStore (+3 more)

### Community 53 - "Community 53"
Cohesion: 0.09
Nodes (20): DocumentSession, DRAFT_DEBOUNCE, DraftBackupState, Error, Idle, Pending, Saved, SaveState (+12 more)

### Community 54 - "Community 54"
Cohesion: 0.08
Nodes (26): isRetryable(), resolveMarkdownLink(), AttachmentPreviewState, DisambiguationPrompt, DocumentPane(), activateResolvedLink(), handlePreviewClick(), openAttachmentPreview() (+18 more)

### Community 55 - "Community 55"
Cohesion: 0.15
Nodes (29): exchange_raw(), request(), standalone_desktop_preserves_preexisting_local_note_on_first_connect_and_converges_after_restart(), ApplyChangesResponse, ChangesPage, classify_status(), connect_device(), fetch_local_status() (+21 more)

### Community 56 - "Community 56"
Cohesion: 0.13
Nodes (21): AdminCreatedTokenResponse, AdminCreateTokenBody, AdminTokensResponse, AuditEventsResponse, AuditQuery, create_invite(), create_user_token(), CreateInviteBody (+13 more)

### Community 57 - "Community 57"
Cohesion: 0.11
Nodes (13): CommittedOperationRepair, ExplicitKeyReconciliationApproval, KeyOperationReconciliationError, OperationNotFound, OrphanCleanupNotAllowed, RepositoryRead, RepositoryWrite, SecureDelete (+5 more)

### Community 58 - "Community 58"
Cohesion: 0.15
Nodes (33): CallToolResult, call_tool(), CreateDirectoryArgs, CreateNoteArgs, DEFAULT_SEARCH_LIMIT, EmptyArgs, FetchArgs, format_system_time() (+25 more)

### Community 59 - "Community 59"
Cohesion: 0.05
Nodes (38): accounts-url, remoteRef, secretKey, SecretStore bw-knowledgeos-store, ExternalSecret knowledgeos-postgres, apiVersion, kind, metadata (+30 more)

### Community 60 - "Community 60"
Cohesion: 0.10
Nodes (26): BrowserDraft, DocumentLoadError, DocumentLoadStatus, DocumentSaveError, DocumentSaveStatus, DraftBackupStatus, DraftRecoveryStatus, describeError() (+18 more)

### Community 61 - "Community 61"
Cohesion: 0.11
Nodes (27): api_token_digest(), API_TOKEN_DOMAIN, API_TOKEN_PREFIX, CreateApiTokenRequest, CreatedApiToken, CreatedInvite, CreateInviteRequest, ensure_token_within_owner_scope() (+19 more)

### Community 62 - "Community 62"
Cohesion: 0.09
Nodes (22): SearchResult, AiDraftPanel(), Navigation(), NavigationMode, NavigationProps, handleSearchKeyDown(), LoadStatus, SearchPanel() (+14 more)

### Community 63 - "Community 63"
Cohesion: 0.11
Nodes (19): AuthenticatedSyncDevice, BLOB_UPLOAD_BODY_LIMIT, BlobQuery, ChangesQuery, DEFAULT_PAGE_LIMIT, DEVICE_ID_HEADER, get_blob(), get_changes() (+11 more)

### Community 64 - "Community 64"
Cohesion: 0.10
Nodes (20): notifyOtherTabs(), useWebSession(), login(), logout(), readInviteFromUrl(), scrubInviteFromUrl(), WebWorkspace(), handleRegister() (+12 more)

### Community 65 - "Community 65"
Cohesion: 0.11
Nodes (13): HostedUserRecord, RegisterPendingRequest, RegisterWithInviteRequest, resolve_invite_display_and_scope(), API_TOKEN_SELECT_COLS, insert_audit_tx(), INVITE_SELECT_COLS, parse_role() (+5 more)

### Community 66 - "Community 66"
Cohesion: 0.12
Nodes (18): AUTH_DOMAIN, authentication_digest(), authentication_is_required_for_issue_and_consume(), capacity_and_identifier_collisions_fail_closed(), CHALLENGE_BYTES, ChallengeState, debug_output_redacts_authentication_material(), expired_challenge_is_consumed_and_old_entries_release_capacity() (+10 more)

### Community 67 - "Community 67"
Cohesion: 0.08
Nodes (21): ApiTokenRecord, AuditEventRecord, HostedAuthError, AccountAlreadyExists, InvalidInvite, InvalidPassword, InvalidSession, InviteNotFound (+13 more)

### Community 68 - "Community 68"
Cohesion: 0.11
Nodes (25): accepts_empty_and_exact_limit_files_but_rejects_larger_files(), accepts_the_default_five_mib_boundary(), computes_the_standard_sha256_digest(), enforce_size(), map_io_error(), markdown_path(), MarkdownReadError, FileTooLarge (+17 more)

### Community 69 - "Community 69"
Cohesion: 0.08
Nodes (34): devDependencies, jiti@^2.6.1, jsdom@^28.1.0, npm-run-all2@^8.0.4, oxlint@~1.47.0, prettier@3.8.1, @tsconfig/node20@^20.1.6, @types/jsdom@^27.0.0 (+26 more)

### Community 70 - "Community 70"
Cohesion: 0.12
Nodes (29): append_code_line_tokens(), append_inline_markdown_tokens(), append_plain(), callout_accent_color(), classify_code_identifier(), detect_frontmatter_end_line(), find_delimited_span(), find_markdown_link_bounds() (+21 more)

### Community 71 - "Community 71"
Cohesion: 0.11
Nodes (19): does_not_return_non_matching_or_out_of_scope_rows(), evidence(), FakeCodecError, MAX_SOURCE_SCAN, ObjectIndexRetrievalSource, ObjectIndexRetrievalSource<C>, rejects_ciphertext_swap_and_codec_failures(), request() (+11 more)

### Community 72 - "Community 72"
Cohesion: 0.13
Nodes (17): configuration_and_capacity_are_bounded(), exchanges_once_and_authenticates_vault_bound_session(), expiration(), expired_handoff_and_revoked_session_fail_closed(), HANDOFF_DOMAIN, IssuedLocalSession, IssuedLocalSessionHandoff, local_session_handoff_pair() (+9 more)

### Community 73 - "Community 73"
Cohesion: 0.24
Nodes (27): LinkedMarkdownUpdate, validate_content_hash(), validate_portable_sync_path(), now_rfc3339(), scope_allows_path(), apply_create(), apply_move(), apply_move_with_links() (+19 more)

### Community 74 - "Community 74"
Cohesion: 0.20
Nodes (21): apply_changes(), apply_snapshot(), ApplyChangesBody, ApplyChangesResponse, ApplySnapshotBody, ensure_local_sync_enabled(), ensure_path_in_scope(), local_status() (+13 more)

### Community 75 - "Community 75"
Cohesion: 0.08
Nodes (14): AiDraftPanelProps, WebSession, WorkspaceAccess, ApiTokenClient, PlatformRole, AcceptedDraftResult, AiDraftClient, GroundedCitation (+6 more)

### Community 76 - "Community 76"
Cohesion: 0.10
Nodes (13): Account, AccountConfig, hosted_passwords_and_mcp_tokens_are_separate(), InvalidWebAccounts, PasswordAccount, validate_account(), WebAccounts, DEFAULT_INVITE_TTL_HOURS (+5 more)

### Community 77 - "Community 77"
Cohesion: 0.18
Nodes (13): GalaxySyncMeta, GalaxySyncOutcome, PortableVaultSyncEngine, ChangesFetchResult, Page, ResnapshotRequired, OpSubmitResult, Accepted (+5 more)

### Community 78 - "Community 78"
Cohesion: 0.14
Nodes (15): OfflineSyncPanel(), handleResolve(), handleSaveOfflineEdit(), handleSync(), OfflineSyncStore, applyChangesPage(), applySnapshot(), ensureRegisteredDevice() (+7 more)

### Community 79 - "Community 79"
Cohesion: 0.14
Nodes (15): get_object(), get_object_blob(), IDEMPOTENCY_KEY_HEADER, list_objects(), ObjectDetailResponse, ObjectListResponse, ObjectSummaryResponse, publish_ink() (+7 more)

### Community 80 - "Community 80"
Cohesion: 0.13
Nodes (23): TreeEntryResponse, TreeEntryType, Directory, File, TreeResponse, DirectoryListing, TreeEntry, TreeEntryKind (+15 more)

### Community 81 - "Community 81"
Cohesion: 0.09
Nodes (31): InkDocumentError, CountOverflow, DuplicateLayerId, DuplicateStrokeId, EmptySource, EmptyStroke, InvalidBrushSize, InvalidCanvasDimension (+23 more)

### Community 82 - "Community 82"
Cohesion: 0.14
Nodes (24): build_initialize_result(), CallToolParams, handle_message(), handle_tools_call(), InitializeParams, DEFAULT_PROTOCOL_VERSION, ERR_INTERNAL_ERROR, ERR_INVALID_PARAMS (+16 more)

### Community 83 - "Community 83"
Cohesion: 0.14
Nodes (18): KeyProvisioningChallengeRegistry, KeyProvisioningChallengeService, concurrent_requests_share_one_lazy_token_load(), FixedTokenSource, lazily_loads_once_and_completes_one_time_challenge_flow(), NativeProvisioningRuntime, NativeProvisioningRuntimeError, Authentication (+10 more)

### Community 84 - "Community 84"
Cohesion: 0.14
Nodes (17): ACCOUNT_FREE_FAILURE_BURST, account_only_bucket_blocks_distributed_ip_brute_force(), account_only_key(), BASE_LOCKOUT_SECS, bucket_key(), check_entry_blocked(), FAILURE_WINDOW, FailureState (+9 more)

### Community 85 - "Community 85"
Cohesion: 0.12
Nodes (19): distinguishes_missing_file_and_unavailable_roots(), distinguishes_missing_read_targets_and_create_parents(), map_root_error(), path(), reject_symlink(), rejects_an_existing_create_target_symlink(), rejects_descendant_symlinks_to_inside_and_outside_the_vault(), rejects_intermediate_and_create_parent_symlinks() (+11 more)

### Community 86 - "Community 86"
Cohesion: 0.07
Nodes (29): APP_GID, APP_UID, build, cap_drop, environment, image, init, ports (+21 more)

### Community 87 - "Community 87"
Cohesion: 0.12
Nodes (24): accepted_ai_artifact_requires_derivation(), ARTIFACT_ID, BLOB_ID, DERIVATION_ID, duplicate_artifact_ids_and_tags_are_rejected(), empty_audio_invalid_text_and_time_regression_are_rejected(), invalid_extension_keys_are_rejected(), is_namespaced_extension() (+16 more)

### Community 88 - "Community 88"
Cohesion: 0.11
Nodes (23): ManifestError, AcceptedAiArtifactRequiresDerivation, DuplicateArtifactId, DuplicateTag, EmptyArtifactBlob, InvalidArtifactSource, InvalidExtensionKey, InvalidText (+15 more)

### Community 89 - "Community 89"
Cohesion: 0.21
Nodes (22): concurrent_same_object_id_allows_exactly_one_publish(), concurrent_updates_with_one_base_hash_allow_one_success(), create_verifies_blob_then_atomically_publishes_manifest(), duplicate_object_id_is_a_conflict_and_never_replaces_manifest(), failed_update_write_preserves_manifest_and_cleans_temporary_file(), manifest(), MANIFEST_FILE_NAME, manifest_write_failure_removes_partial_staging_directory() (+14 more)

### Community 90 - "Community 90"
Cohesion: 0.14
Nodes (9): ActiveEditorTool, Eraser, Highlighter, Lasso, Pen, InkCanvasController, HistorySnapshot, InkPageState (+1 more)

### Community 91 - "Community 91"
Cohesion: 0.13
Nodes (15): accepts_only_exact_lowercase_32_byte_hex(), AuthenticatedLocalSession, decode_secret(), enforce_trusted_origin(), exchange_handoff(), extracts_one_exact_session_cookie_and_rejects_duplicates(), HandoffExchangeRequest, map_session_authentication_error() (+7 more)

### Community 92 - "Community 92"
Cohesion: 0.13
Nodes (13): Artifact, ArtifactDto, ArtifactRole, AcceptedSummary, AcceptedTranscript, OriginalAudio, OriginalInk, ArtifactSourceKind (+5 more)

### Community 93 - "Community 93"
Cohesion: 0.12
Nodes (13): ensure_private_dir(), MAX_DECODED_IMAGE_PIXELS, open_with_system_viewer(), TEMP_COUNTER, Draft, DRAFT_SCHEMA_VERSION, draft_store_round_trips_and_isolates_accounts_and_origins(), ensure_private_dir() (+5 more)

### Community 94 - "Community 94"
Cohesion: 0.15
Nodes (20): AttachmentPayload, AttachmentReader, AttachmentReadError, FileTooLarge, Io, Metadata, NotFound, NotRegularFile (+12 more)

### Community 95 - "Community 95"
Cohesion: 0.17
Nodes (17): RFC-3339, MarkdownDocument, resumeRecoveredDraft(), Fetcher, HttpMarkdownClient, httpMarkdownClient, invalidResponse(), isRecord() (+9 more)

### Community 96 - "Community 96"
Cohesion: 0.09
Nodes (19): AppError, InsecureTrustedOrigin, InvalidLogFilter, InvalidMaxAttachmentBytes, InvalidMaxMarkdownBytes, InvalidSocketAddress, InvalidTrustedOrigin, InvalidWebAccounts (+11 more)

### Community 97 - "Community 97"
Cohesion: 0.14
Nodes (14): LinkStatus, Ambiguous, Resolved, Unresolved, decode_png_rgba(), materializes_exact_bytes_and_decodes_valid_png(), BackendServer, live_axum_end_to_end_reader_editor_create_save_conflict_and_restart_recovery() (+6 more)

### Community 98 - "Community 98"
Cohesion: 0.14
Nodes (21): ActiveKeyStatusResponse, ExecuteProvisioningChallengeResponse, exposes_only_observation_appropriate_reconciliation_actions(), InterruptedOperationResponse, KeyLifecycleStatusResponse, KeyPurposeStatusResponse, KeyReconciliationAction, KeyReviewItemResponse (+13 more)

### Community 100 - "Community 100"
Cohesion: 0.13
Nodes (9): Response, App, LoginTab, LocalVault, Server, leading_label(), login_field(), App (+1 more)

### Community 101 - "Community 101"
Cohesion: 0.12
Nodes (14): bootstrap_local_auth(), BOOTSTRAP_LOCAL_AUTH_COMMAND, init_tracing(), init_tracing_stderr(), main(), MCP_STDIO_COMMAND, MCP_STDIO_FLAG, preserves_explicit_trusted_origin_when_ephemeral_port_binds() (+6 more)

### Community 102 - "Community 102"
Cohesion: 0.19
Nodes (13): get_configured_origin(), loopback_request(), main(), patch_origin(), pause_active_timers(), record_timers(), restart_backend(), restore_timers() (+5 more)

### Community 103 - "Community 103"
Cohesion: 0.19
Nodes (15): create_directory(), CreateDirectoryRequest, CreateDirectoryResponse, list_trash(), move_entry(), MoveRequest, restore_trash(), RestoreTrashRequest (+7 more)

### Community 104 - "Community 104"
Cohesion: 0.15
Nodes (13): ALLOW_INSECURE_LOOPBACK_ENV, build_tls_connector(), connect_accounts_postgres(), connect_object_postgres(), CONNECT_TIMEOUT, connect_tls_required(), is_loopback_only_pg(), loopback_detection_accepts_only_local_hosts() (+5 more)

### Community 105 - "Community 105"
Cohesion: 0.15
Nodes (4): AesGcmDeviceTokenProtector, AndroidKeyStoreTokenProtector, DeviceTokenCipher, DeviceTokenProtector

### Community 106 - "Community 106"
Cohesion: 0.10
Nodes (18): reconciliation_review_reason_name(), secure_key_probe_name(), InterruptedOperationObservation, CommittedNeedsJournalRepair, PublishIncomplete, SecureStateUnknown, KeyReconciliationOutcome, CommittedOperationCompleted (+10 more)

### Community 107 - "Community 107"
Cohesion: 0.14
Nodes (11): BootstrapError, LocalProvisioningBootstrapReceipt, LocalProvisioningTokenBootstrap, RecordingBootstrap, redacts_platform_failure_and_rejects_zero_limit(), returns_only_vault_bound_non_secret_receipt(), TrustedLocalProvisioningBootstrap<B>, TrustedLocalProvisioningBootstrapConfigurationError (+3 more)

### Community 108 - "Community 108"
Cohesion: 0.13
Nodes (13): BoundedLine, Eof, Line, TooLarge, max_stdio_line_bytes(), read_bounded_line_async(), read_bounded_line_sync(), run_stdio() (+5 more)

### Community 109 - "Community 109"
Cohesion: 0.13
Nodes (15): ensure_remaining_active_admin(), QuotaPatch, Bytes, Unchanged, Unlimited, resolve_user_patch(), ResolvedUserPatch, UpdateUserOutcome (+7 more)

### Community 110 - "Community 110"
Cohesion: 0.17
Nodes (11): token_digest(), editor(), expired_sessions_are_neither_resolved_nor_counted_toward_capacity(), MAX_SESSIONS, replacing_current_session_at_capacity_does_not_revoke_other_sessions(), Session, SessionError, Capacity (+3 more)

### Community 111 - "Community 111"
Cohesion: 0.13
Nodes (6): KnowledgeObjectType, InkNote, VoiceNote, ObjectManifest, ObjectManifestDto, parse_object_type()

### Community 112 - "Community 112"
Cohesion: 0.21
Nodes (17): count_rows(), create_and_seed_audit(), CREATE_AUDIT_TABLE_SQL, CREATE_SCHEMA_SQL, KeyMetadataStore, MIGRATE_V1_TO_V4_SQL, MIGRATE_V2_TO_V4_SQL, MIGRATE_V3_TO_V4_SQL (+9 more)

### Community 113 - "Community 113"
Cohesion: 0.11
Nodes (20): apiVersion, data, kind, metadata, apiVersion, data, kind, metadata (+12 more)

### Community 114 - "Community 114"
Cohesion: 0.12
Nodes (20): PersistentVolumeClaim knowledgeos-rehearsal-vault, PersistentVolumeClaim knowledgeos-rehearsal-state, app.kubernetes.io/component, app.kubernetes.io/name, labels, name, namespace, apiVersion (+12 more)

### Community 115 - "Community 115"
Cohesion: 0.10
Nodes (13): dependencies, codemirror@^6.0.2, @codemirror/lang-markdown@^6.5.1, markdown-it@^14.3.4, react@^19.0.0, codeLanguages, extendedKeywordDecorator, extendedKeywordPlugin (+5 more)

### Community 116 - "Community 116"
Cohesion: 0.10
Nodes (20): compilerOptions, composite, isolatedModules, jsx, jsxImportSource, lib, module, moduleDetection (+12 more)

### Community 117 - "Community 117"
Cohesion: 0.12
Nodes (10): HANDOFF_FRAME_BYTES, HANDOFF_FRAME_VERSION, IPC_DIRECTORY_NAME, peer_policy_requires_exact_socket_owner_uid(), peer_uid_is_authorized(), PRIVATE_DIRECTORY_MODE, PRIVATE_SOCKET_MODE, SharedSequenceGenerator (+2 more)

### Community 118 - "Community 118"
Cohesion: 0.27
Nodes (15): abandon_records_present_or_missing_without_creating_metadata(), approval_is_bound_to_exact_vault_and_key(), approved_orphan_cleanup_is_audited_and_clears_required_status(), committed_provision(), committed_rotation_moves_previous_key_to_retiring_atomically(), ExactSecureKeyDelete, ExactSecureKeyProbe, FixedDelete (+7 more)

### Community 119 - "Community 119"
Cohesion: 0.12
Nodes (19): INK_DOCUMENT_MEDIA_TYPE, INK_DOCUMENT_SCHEMA_VERSION, InkBrushDto, is_namespaced_extension(), MAX_BRUSH_SIZE_UM, MAX_CANVAS_DIMENSION_UM, MAX_CANVAS_OVERSCAN_UM, MAX_EXTENSION_FIELDS (+11 more)

### Community 121 - "Community 121"
Cohesion: 0.14
Nodes (15): AuthenticatedLocalProvisioningRequest, constant_time_eq(), KeyProvisioningAuthenticationError, InvalidCredentials, KeyProvisioningChallengeError, Authentication, CapacityReached, ChallengeExpired (+7 more)

### Community 122 - "Community 122"
Cohesion: 0.13
Nodes (13): PolicyAction, Allow, Deny, Mask, RequireApproval, PolicyDecision, PolicyDecisionDto, PolicyDestination (+5 more)

### Community 123 - "Community 123"
Cohesion: 0.12
Nodes (19): prepare_private_ipc_directory(), reject_existing_endpoint(), UnixLocalSessionHandoffBindError, Bind, CanonicalizeStateRoot, ConfigureNonblocking, ConfigureTokioListener, CreateIpcDirectory (+11 more)

### Community 124 - "Community 124"
Cohesion: 0.21
Nodes (15): TreeListing, Fetcher, invalidResponse(), isDirectoryPath(), isRecord(), isTreeNodeKind(), parseApiError(), parseTreeListing() (+7 more)

### Community 125 - "Community 125"
Cohesion: 0.13
Nodes (12): ObjectsPanelProps, HttpObjectClient, InkBrushV1, InkCanvasV1, InkDocumentView, InkLayerV1, InkSampleV1, InkStrokeV1 (+4 more)

### Community 126 - "Community 126"
Cohesion: 0.14
Nodes (11): dummy_hosted_password_hash(), hash_hosted_password(), verify_hosted_password(), CURRENT_KDF_VERSION, dummy_hash(), hash_password(), is_valid_new_password(), MAX_PASSWORD_BYTES (+3 more)

### Community 127 - "Community 127"
Cohesion: 0.25
Nodes (9): create_file(), CreateFileRequest, FileResponse, is_valid_sha256_hash(), parse_json_body(), read_file(), RFC3339_MILLISECONDS, update_file() (+1 more)

### Community 128 - "Community 128"
Cohesion: 0.16
Nodes (16): dompurify@^3.5.1, BUILTIN_TYPES, calloutLabel(), classifyToken(), CODE_KEYWORDS, enhanceRenderedHtml(), extractFrontmatter(), highlightCodeLine() (+8 more)

### Community 130 - "Community 130"
Cohesion: 0.12
Nodes (13): KeyReconciliationAction, Abandon, CompleteCommitted, DeleteOrphan, Resume, OrphanKeyCleanupReport, SecureKeyDeleteResult, AlreadyMissing (+5 more)

### Community 131 - "Community 131"
Cohesion: 0.26
Nodes (16): ContentTrustSummary, credential_frontmatter_masks_full_body_and_snippet(), extract_frontmatter_block(), FrontmatterFlags, govern_markdown_content(), govern_search_snippet(), GovernedMarkdown, is_token_char() (+8 more)

### Community 132 - "Community 132"
Cohesion: 0.15
Nodes (7): accept_loop_stops_on_shutdown_and_removes_its_socket(), same_uid_receives_one_binary_handoff_and_socket_is_private(), timestamp(), UnixLocalSessionHandoffRunError, Accept, ClockUnavailable, UnixLocalSessionHandoffServer<G>

### Community 133 - "Community 133"
Cohesion: 0.23
Nodes (8): DEFAULT_SEARCH_LIMIT, MAX_SEARCH_LIMIT, MAX_SEARCH_QUERY_BYTES, RawSearchQuery, search(), SearchResponse, SearchResultResponse, validate_query()

### Community 134 - "Community 134"
Cohesion: 0.20
Nodes (7): TrashEntryResponse, CanonicalPath, is_under_trash(), scope_allows_path(), TrashEntry, parse_trash_components(), scan_trash_directory()

### Community 135 - "Community 135"
Cohesion: 0.24
Nodes (6): exact_confirmation_creates_matching_single_use_capability(), ExplicitKeyProvisioningApproval, KeyProvisioningApprovalError, ConfirmationMismatch, KeyProvisioningRequest, normalization_typo_and_wrong_action_fail_closed()

### Community 136 - "Community 136"
Cohesion: 0.12
Nodes (16): LocalSessionHandoffError, ExpirationOverflow, Generate, HandoffCapacityReached, HandoffExpired, HandoffUnavailable, IdentifierCollision, SessionCapacityReached (+8 more)

### Community 137 - "Community 137"
Cohesion: 0.17
Nodes (11): AccessDenied, AccountStatus, Active, Disabled, PendingApproval, DirectoryAccess, Denied, List (+3 more)

### Community 138 - "Community 138"
Cohesion: 0.17
Nodes (7): BoundedBlockingError, Operation, TaskFailed, Unavailable, BoundedBlockingExecutor, limits_concurrent_blocking_operations(), maps_panics_without_exposing_payload()

### Community 139 - "Community 139"
Cohesion: 0.17
Nodes (4): InkCanvas, InkCanvasDto, InkDocument, InkDocumentDto

### Community 140 - "Community 140"
Cohesion: 0.12
Nodes (16): scripts, build, build-only, dev, format, format:check, generate:pwa-assets, lint (+8 more)

### Community 141 - "Community 141"
Cohesion: 0.26
Nodes (12): SearchResponse, Fetcher, invalidResponse(), isRecord(), parseApiError(), parseSearchResponse(), parseSearchResult(), readJson() (+4 more)

### Community 142 - "Community 142"
Cohesion: 0.27
Nodes (10): accept_draft(), AcceptDraftRequest, build_grounded_markdown(), CitationResponse, create_grounded_draft(), DEFAULT_CITATION_LIMIT, GroundedDraftRequest, GroundedDraftResponse (+2 more)

### Community 143 - "Community 143"
Cohesion: 0.13
Nodes (15): KeyLifecycleServiceError, ActiveKeyAlreadyExists, ActiveKeyMissing, ActiveMetadataMissing, ApprovalActionMismatch, Generate, JournalAdvance, JournalBegin (+7 more)

### Community 144 - "Community 144"
Cohesion: 0.17
Nodes (7): InkBrush, InkLayerDto, InkStroke, InkStrokeDto, InkTool, Highlighter, Pen

### Community 145 - "Community 145"
Cohesion: 0.27
Nodes (11): accepts_a_positive_custom_markdown_limit(), is_loopback_http_origin(), non_loopback_bind_requires_https_origin(), parse_max_attachment_bytes(), parse_max_markdown_bytes(), rejects_zero_and_non_numeric_markdown_limits(), trusted_origin_requires_exact_http_or_https_origin_without_path(), uses_five_mib_as_the_default_markdown_limit() (+3 more)

### Community 146 - "Community 146"
Cohesion: 0.30
Nodes (8): ACCOUNT_HEADER, authenticate_bearer(), forbidden_origin_response(), handle_delete(), handle_get(), handle_post(), unauthorized_response(), validate_optional_origin()

### Community 147 - "Community 147"
Cohesion: 0.20
Nodes (5): NativeProvisioningRuntime<S, G>, NativeProvisioningRuntimeConfigurationError, Blocking, InvalidChallengeTimeToLive, ZeroChallengeCapacity

### Community 148 - "Community 148"
Cohesion: 0.21
Nodes (10): browserOfflineStores, buildSnippet(), extractMarkdownTitle(), LocalSearchHit, OfflineConflictRecord, OfflineDocumentRecord, OfflineOutboxRecord, OfflineStorageQuotaError (+2 more)

### Community 149 - "Community 149"
Cohesion: 0.21
Nodes (6): AttachmentData, AttachmentPreview, AttachmentViewerAction, render_attachment_preview(), Workspace, AttachmentCache

### Community 150 - "Community 150"
Cohesion: 0.18
Nodes (11): InputDecision, AcceptDraw, AcceptErase, RejectPalmOrTouch, PointerSampleInfo, PointerToolKind, Finger, Mouse (+3 more)

### Community 152 - "Community 152"
Cohesion: 0.15
Nodes (13): env, envFrom, image, imagePullPolicy, livenessProbe, name, ports, readinessProbe (+5 more)

### Community 153 - "Community 153"
Cohesion: 0.27
Nodes (8): append_prose_with_keywords(), append_rendered_inline_spans(), blend_colors(), build_inline_styled_job(), match_delimited(), match_single_emphasis(), SpanStyle, status_keyword_badge()

### Community 154 - "Community 154"
Cohesion: 0.17
Nodes (11): apiVersion, images, name, newTag, kind, patches, patch, target (+3 more)

### Community 155 - "Community 155"
Cohesion: 0.30
Nodes (10): PwaSyncOutcome, ChangesPageDto, ChangesResult, OperationSubmitResult, RegisterDeviceDto, SnapshotPageDto, SyncChangeEventDto, SyncConflictErrorDetails (+2 more)

### Community 156 - "Community 156"
Cohesion: 0.18
Nodes (5): KeyProvisioningChallengeConfigurationError, AuthenticationTokenTooShort, InvalidTimeToLive, ZeroCapacity, KeyProvisioningChallengeRegistry<G>

### Community 158 - "Community 158"
Cohesion: 0.31
Nodes (4): PendingSocketCleanup, remove_socket_if_unchanged(), SocketIdentity, validate_private_ipc_directory()

### Community 159 - "Community 159"
Cohesion: 0.18
Nodes (11): kubernetes.io/hostname, automountServiceAccountToken, enableServiceLinks, nodeSelector, terminationGracePeriodSeconds, volumes, spec, emptyDir (+3 more)

### Community 160 - "Community 160"
Cohesion: 0.18
Nodes (10): Service knowledgeos-frontend, name, port, protocol, targetPort, apiVersion, kind, spec (+2 more)

### Community 161 - "Community 161"
Cohesion: 0.18
Nodes (11): image, imagePullPolicy, livenessProbe, name, ports, readinessProbe, resources, securityContext (+3 more)

### Community 162 - "Community 162"
Cohesion: 0.18
Nodes (10): eslint@^9.39.2, eslint-config-prettier@^10.1.8, eslint-plugin-oxlint@~1.46.0, typescript-eslint@^8.76.0, @vitest/eslint-plugin@^1.6.9, eslint, eslint-config-prettier, eslint-plugin-oxlint (+2 more)

### Community 164 - "Community 164"
Cohesion: 0.40
Nodes (3): HeadingResponse, MetadataResponse, read_metadata()

### Community 165 - "Community 165"
Cohesion: 0.24
Nodes (9): defaults_to_server_and_accepts_bootstrap_and_mcp_stdio_commands(), parse_mcp_stdio_args(), parse_role(), parse_run_mode(), RunMode, BootstrapLocalAuth, McpStdio, Serve (+1 more)

### Community 166 - "Community 166"
Cohesion: 0.20
Nodes (10): kubernetes.io/hostname, automountServiceAccountToken, enableServiceLinks, nodeSelector, terminationGracePeriodSeconds, volumes, spec, configMap (+2 more)

### Community 167 - "Community 167"
Cohesion: 0.20
Nodes (9): compilerOptions, module, moduleResolution, noEmit, tsBuildInfoFile, types, extends, include (+1 more)

### Community 168 - "Community 168"
Cohesion: 0.38
Nodes (9): archive_app_state(), ensure_target_layout(), main(), require_source(), migrate-obsidian-vault.sh script, sync_active_content(), sync_legacy_trash(), usage() (+1 more)

### Community 170 - "Community 170"
Cohesion: 0.28
Nodes (6): bootstrap-rehearsal-accounts.sh script, ORIG_ACTIVE, ORIG_ENABLED, pause_active_timers(), record_timers(), deploy-and-verify-rehearsal.sh script

### Community 172 - "Community 172"
Cohesion: 0.32
Nodes (8): metadata, app.kubernetes.io/component, app.kubernetes.io/name, monitoring.pinkpg.hs/exclude, labels, name, namespace, metadata

### Community 173 - "Community 173"
Cohesion: 0.25
Nodes (8): type, fsGroup, fsGroupChangePolicy, runAsGroup, runAsNonRoot, runAsUser, seccompProfile, securityContext

### Community 174 - "Community 174"
Cohesion: 0.25
Nodes (8): apiVersion, kind, spec, Deployment knowledgeos-frontend, replicas, revisionHistoryLimit, template, metadata

### Community 175 - "Community 175"
Cohesion: 0.32
Nodes (8): metadata, app.kubernetes.io/component, app.kubernetes.io/name, monitoring.pinkpg.hs/exclude, labels, name, namespace, metadata

### Community 176 - "Community 176"
Cohesion: 0.25
Nodes (6): react-dom@^19.0.0, react-router@^7.0.0, mountPoint, router, react-dom, react-router

### Community 177 - "Community 177"
Cohesion: 0.25
Nodes (6): vite@^7.3.8, vite-plugin-pwa@^1.3.0, @vitejs/plugin-react@^5.0.0, vite, vite-plugin-pwa, @vitejs/plugin-react

### Community 178 - "Community 178"
Cohesion: 0.38
Nodes (3): ProvisioningChallengeGenerator, generates_nonzero_distinct_challenge_ids(), OsRandomChallengeGenerator

### Community 179 - "Community 179"
Cohesion: 0.33
Nodes (4): InkClock, CaptureMonotonic, InkTimeline, InkTimelineDto

### Community 181 - "Community 181"
Cohesion: 0.29
Nodes (6): apiVersion, kind, Service knowledgeos-backend, Deployment knowledgeos-backend, apiVersion, kind

### Community 182 - "Community 182"
Cohesion: 0.29
Nodes (7): spec, replicas, revisionHistoryLimit, strategy, template, type, metadata

### Community 183 - "Community 183"
Cohesion: 0.29
Nodes (7): command, image, imagePullPolicy, name, securityContext, volumeMounts, initContainers

### Community 184 - "Community 184"
Cohesion: 0.29
Nodes (7): name, port, protocol, targetPort, spec, ports, type

### Community 185 - "Community 185"
Cohesion: 0.29
Nodes (6): categories, correctness, env, browser, plugins, $schema

### Community 187 - "Community 187"
Cohesion: 0.40
Nodes (5): IssueProvisioningChallengeRequest, KeyProvisioningAction, ProvisioningActionDto, Provision, Rotate

### Community 188 - "Community 188"
Cohesion: 0.33
Nodes (6): app.kubernetes.io/component, app.kubernetes.io/name, app.kubernetes.io/component, app.kubernetes.io/name, matchLabels, selector

### Community 189 - "Community 189"
Cohesion: 0.33
Nodes (6): app.kubernetes.io/component, app.kubernetes.io/name, app.kubernetes.io/component, app.kubernetes.io/name, matchLabels, selector

### Community 190 - "Community 190"
Cohesion: 0.33
Nodes (6): type, runAsGroup, runAsNonRoot, runAsUser, seccompProfile, securityContext

### Community 191 - "Community 191"
Cohesion: 0.40
Nodes (4): apiVersion, kind, namespace, resources

### Community 192 - "Community 192"
Cohesion: 0.40
Nodes (4): printWidth, $schema, semi, singleQuote

### Community 193 - "Community 193"
Cohesion: 0.40
Nodes (3): iconSizes, manifest, requiredFiles

### Community 194 - "Community 194"
Cohesion: 0.50
Nodes (4): FakeSecureStoreError, AlreadyExists, InjectedReadFailure, Missing

### Community 195 - "Community 195"
Cohesion: 0.50
Nodes (4): overrides, glob, minimatch, sharp

## Knowledge Gaps
- **745 isolated node(s):** `Reader`, `Editor`, `Directory`, `File`, `Markdown` (+740 more)
  These have ≤1 connection - possible missing edges. (Counts symbols only; 1784 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **44 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Error` connect `Community 29` to `Community 0`, `Community 1`, `Community 2`, `Community 4`, `Community 5`, `Community 6`, `Community 7`, `Community 8`, `Community 9`, `Community 10`, `Community 11`, `Community 12`, `Community 13`, `Community 15`, `Community 17`, `Community 18`, `Community 21`, `Community 23`, `Community 25`, `Community 27`, `Community 30`, `Community 31`, `Community 35`, `Community 36`, `Community 37`, `Community 43`, `Community 44`, `Community 45`, `Community 50`, `Community 53`, `Community 55`, `Community 61`, `Community 66`, `Community 68`, `Community 71`, `Community 72`, `Community 76`, `Community 80`, `Community 83`, `Community 85`, `Community 87`, `Community 89`, `Community 94`, `Community 96`, `Community 97`, `Community 100`, `Community 104`, `Community 107`, `Community 110`, `Community 117`, `Community 118`, `Community 119`, `Community 135`, `Community 138`, `Community 178`?**
  _High betweenness centrality (0.195) - this node is a cross-community bridge._
- **What connects `Reader`, `Editor`, `Directory` to the rest of the system?**
  _745 weakly-connected nodes found - possible missing edges._
- **Should `Community 0` be split into smaller, more focused modules?**
  _Cohesion score 0.032109470261482184 - nodes in this community are weakly interconnected._
- **Why does `name` connect `Community 11` to `Community 27`, `Community 69`?**
  _High betweenness centrality (0.169) - this node is a cross-community bridge._
- **Should `Community 1` be split into smaller, more focused modules?**
  _Cohesion score 0.04272895598917533 - nodes in this community are weakly interconnected._
- **Why does `react` connect `Community 62` to `Community 48`, `Community 51`, `Community 54`, `Community 60`, `Community 64`, `Community 69`, `Community 75`, `Community 115`, `Community 125`, `Community 148`, `Community 176`?**
  _High betweenness centrality (0.147) - this node is a cross-community bridge._
- **Should `Community 2` be split into smaller, more focused modules?**
  _Cohesion score 0.03920792079207921 - nodes in this community are weakly interconnected._