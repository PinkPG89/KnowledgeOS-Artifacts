<!-- source_repo: KnowledgeOS | source_revision: d7765c6784aada295fa08fc556384836fd94014e -->
# Graph Report - KnowledgeOS  (2026-12-27)

## Corpus Check
- 232 files · ~205,990 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 6148 nodes · 16640 edges · 206 communities (166 shown, 40 thin omitted)
- Extraction: 97% EXTRACTED · 3% INFERRED · 0% AMBIGUOUS · INFERRED: 517 edges (avg confidence: 0.84)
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

## God Nodes (most connected - your core abstractions)
1. `AppState` - 157 edges
2. `ApiError` - 156 edges
3. `Timestamp` - 139 edges
4. `SyncStoreError` - 115 edges
5. `CanonicalPath` - 104 edges
6. `HostedAuthError` - 99 edges
7. `KeyMetadataStoreError` - 96 edges
8. `WebAccess` - 80 edges
9. `ObjectStorageError` - 73 edges
10. `MarkdownPath` - 71 edges

## Surprising Connections (you probably didn't know these)
- `router()` --references--> `patch`  [INFERRED]
  backend/src/api/admin.rs → deploy/k3s-hosted-accounts/kustomization.yaml
- `RemoteInkObject` --references--> `dev`  [EXTRACTED]
  apps/galaxy/app/src/main/kotlin/dev/pinkpg/knowledgeos/galaxy/sync/PortableVaultSyncEngine.kt → frontend/package.json
- `render_editor_card()` --references--> `Entry`  [INFERRED]
  apps/desktop/src/app/ui_document.rs → apps/desktop/src/api.rs
- `connect_device()` --calls--> `endpoint()`  [INFERRED]
  apps/desktop/src/sync.rs → apps/desktop/src/api.rs
- `fetch_remote_blob_text()` --calls--> `endpoint()`  [INFERRED]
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

## Communities (206 total, 40 thin omitted)

### Community 0 - "Community 0"
Cohesion: 0.03
Nodes (71): ByteSpan, ByteSpanDto, Confidence, default_policy_engine_blocks_credentials_and_requires_external_approval(), DetectionMethod, ImportedMetadata, LocalClassifier, Rule (+63 more)

### Community 1 - "Community 1"
Cohesion: 0.04
Nodes (64): context_requires_evidence_and_unique_ids(), ContextPack, ContextPackDto, evidence(), EvidenceKind, Metadata, Note, OriginalMedia (+56 more)

### Community 2 - "Community 2"
Cohesion: 0.04
Nodes (65): accepted_ai_artifact_requires_derivation(), Artifact, ARTIFACT_ID, ArtifactDto, ArtifactRole, AcceptedSummary, AcceptedTranscript, OriginalAudio (+57 more)

### Community 3 - "Community 3"
Cohesion: 0.06
Nodes (69): KeyMetadataStore, RECENT_TERMINAL_OPERATION_LIMIT, activate_pointer_in_transaction(), database_error(), DATABASE_FILE_NAME, ensure_revision(), ensure_vault(), immediate_transaction() (+61 more)

### Community 4 - "Community 4"
Cohesion: 0.05
Nodes (46): OBJECT_MANIFEST_SCHEMA_VERSION, INIT_SCHEMA_SQL, insert_published_object_tx(), object_summary_from_commit(), PgJob, PgObjectCatalog, PgObjectStorage, row_to_summary() (+38 more)

### Community 5 - "Community 5"
Cohesion: 0.05
Nodes (38): KeyOperationAuditEvent, KeyOperationAuditOrigin, MigrationSnapshot, Recorded, KeyOperationAuditPage, KeyOperationAuditRepository, KeyOperationJournal, KeyOperationJournalInvariantError (+30 more)

### Community 6 - "Community 6"
Cohesion: 0.05
Nodes (42): creates_and_reads_vault_scoped_key_without_debug_secret(), CredentialBackend, exact_delete_is_verified_and_missing_retry_is_idempotent(), exact_probe_returns_only_presence_and_missing_state(), existing_key_is_never_passed_to_overwriting_backend(), FakeCredentialBackend, GuardedOsKeyringStore, GuardedOsKeyringStoreError (+34 more)

### Community 7 - "Community 7"
Cohesion: 0.07
Nodes (53): EntityKind, Attachment, Folder, KnowledgeObject, Markdown, SyncChangeEvent, SyncEntityRecord, SyncOperationReceipt (+45 more)

### Community 8 - "Community 8"
Cohesion: 0.06
Nodes (47): reconciliation_request(), secure_key_probe_name(), abandon_records_present_or_missing_without_creating_metadata(), approval_is_bound_to_exact_vault_and_key(), approved_orphan_cleanup_is_audited_and_clears_required_status(), committed_provision(), committed_rotation_moves_previous_key_to_retiring_atomically(), CommittedOperationRepair (+39 more)

### Community 9 - "Community 9"
Cohesion: 0.07
Nodes (61): classify_existing_target(), concurrent_same_object_id_allows_exactly_one_publish(), concurrent_updates_with_one_base_hash_allow_one_success(), create_manifest_temporary(), create_verifies_blob_then_atomically_publishes_manifest(), duplicate_object_id_is_a_conflict_and_never_replaces_manifest(), enforce_base_hash(), enforce_manifest_size() (+53 more)

### Community 10 - "Community 10"
Cohesion: 0.06
Nodes (55): corrupted_schema_is_replaced_and_concurrent_upserts_are_serialized(), CREATE_SCHEMA_SQL, DATABASE_FILE_NAME, database_paths(), delete_and_rebuild_are_projection_only_operations(), entry(), entry_from_row(), identity_conflict_never_reassigns_evidence() (+47 more)

### Community 11 - "Community 11"
Cohesion: 0.05
Nodes (50): Response, normalize_new_directory_path(), toggle_task_line_in_draft(), error_message(), Pending, AiDraft, Create, Load (+42 more)

### Community 12 - "Community 12"
Cohesion: 0.07
Nodes (38): approval(), approval_action_mismatch_is_rejected_before_key_generation_or_storage(), FakeSecureStore, FakeSecureStoreError, AlreadyExists, InjectedReadFailure, Missing, FaultRepository (+30 more)

### Community 13 - "Community 13"
Cohesion: 0.07
Nodes (69): DocumentMetadata, Heading, LinkStatus, Ambiguous, Resolved, Unresolved, ResolvedLink, anchor_matches() (+61 more)

### Community 14 - "Community 14"
Cohesion: 0.04
Nodes (43): AdminPanel(), approveUser(), revokeInvite(), saveUserPermissions(), submitInvite(), toggleUserStatus(), AdminPanelProps, AdminSection (+35 more)

### Community 15 - "Community 15"
Cohesion: 0.05
Nodes (42): AttachmentData, Directory, Entry, Kind, Directory, File, LinkTargetKind, Attachment (+34 more)

### Community 16 - "Community 16"
Cohesion: 0.06
Nodes (37): classifies_ready_uninitialized_and_review_required_purposes(), cross_checks_interrupted_operations_without_reading_secure_storage(), SUPPORTED_KEY_PURPOSES, timestamp(), active_pointer_rejects_unpublished_key_and_zero_generation(), ActiveKeyPointer, ActiveKeyPointerDto, invalid_state_transitions_and_timestamp_regression_are_rejected() (+29 more)

### Community 17 - "Community 17"
Cohesion: 0.06
Nodes (34): validate_device_name(), AuthenticatedDevice, ChangesPage, DEVICE_TOKEN_DOMAIN, ensure_local_journal_path_column(), ensure_vault_meta(), hash_device_token(), load_meta_tx() (+26 more)

### Community 18 - "Community 18"
Cohesion: 0.07
Nodes (54): action_name(), ActiveKeyStatusResponse, DEFAULT_AUDIT_PAGE_SIZE, execute_challenge(), ExecuteProvisioningChallengeRequest, ExecuteProvisioningChallengeResponse, exposes_only_observation_appropriate_reconciliation_actions(), InterruptedOperationResponse (+46 more)

### Community 19 - "Community 19"
Cohesion: 0.08
Nodes (46): SearchQuery, count_term(), create_schema(), create_schema_in_transaction(), CREATE_SCHEMA_SQL, DATABASE_FILE_NAME, database_paths(), delete_in_transaction() (+38 more)

### Community 20 - "Community 20"
Cohesion: 0.06
Nodes (42): MoveResponse, UpdatedLinkResponse, ensure_parent_directories_safe(), is_descendant_of(), is_under_trash(), map_create_dir_error(), MovedKind, Directory (+34 more)

### Community 21 - "Community 21"
Cohesion: 0.05
Nodes (33): Account, AccountConfig, hosted_passwords_and_mcp_tokens_are_separate(), InvalidWebAccounts, PasswordAccount, validate_account(), WebAccounts, DEFAULT_INVITE_TTL_HOURS (+25 more)

### Community 22 - "Community 22"
Cohesion: 0.09
Nodes (42): normalize_new_note_path(), AttachmentViewerAction, render_attachment_preview(), EditorFindState, ACCENT, BANNER_BG, BORDER, CANVAS (+34 more)

### Community 23 - "Community 23"
Cohesion: 0.08
Nodes (23): access_from_fields(), HostedAuthError, AccountAlreadyExists, InvalidInvite, InvalidPassword, InvalidSession, InviteNotFound, LastAdminProtected (+15 more)

### Community 24 - "Community 24"
Cohesion: 0.07
Nodes (11): ApiError, ErrorBody, ErrorEnvelope, parse_json_body(), map_challenge_consumption_error(), map_challenge_error(), map_exchange_error(), map_session_authentication_error() (+3 more)

### Community 25 - "Community 25"
Cohesion: 0.07
Nodes (32): OfflineSyncPanel(), handleResolve(), handleSaveOfflineEdit(), handleSync(), OfflineSyncPanelProps, LocalSearchHit, OfflineConflictRecord, OfflineDocumentRecord (+24 more)

### Community 26 - "Community 26"
Cohesion: 0.05
Nodes (49): Backlink, LinkKind, Markdown, MarkdownImage, Wiki, WikiEmbed, RestoreResult, TrashEntry (+41 more)

### Community 27 - "Community 27"
Cohesion: 0.06
Nodes (27): KeyLifecycleService, KeyMaterialGenerator, KeyOperationReconciliationService, BoundedBlockingExecutorConfigurationError, ZeroLimit, generates_nonzero_distinct_zeroizing_keys(), OsRandomKeyGenerator, approval() (+19 more)

### Community 28 - "Community 28"
Cohesion: 0.07
Nodes (43): BrowserDraft, DocumentLoadError, DocumentLoadStatus, DocumentSaveError, DocumentSaveStatus, DraftBackupStatus, DraftRecoveryStatus, MarkdownDocument (+35 more)

### Community 29 - "Community 29"
Cohesion: 0.05
Nodes (49): AcceptDraftRequest, ACCOUNT_HEADER, classify_http_error(), conflict_and_duplicate_errors_decode_structured_backend_codes(), CreateDirectoryRequest, CreateDirectoryResponse, CreateFile, Credentials (+41 more)

### Community 30 - "Community 30"
Cohesion: 0.07
Nodes (46): BacklinkResponse, LinkResponse, Backlink, DocumentHeading, DocumentMetadata, LinkKind, Markdown, MarkdownImage (+38 more)

### Community 31 - "Community 31"
Cohesion: 0.06
Nodes (36): aead_codec(), AeadCodecConfigError, InvalidWriteKeyId, WriteKeyIdTooLong, AeadCodecError, AuthenticationFailed, Candidate, Deserialize (+28 more)

### Community 32 - "Community 32"
Cohesion: 0.08
Nodes (44): assemble_context(), candidate_rejects_unattached_finding_and_nul_mask(), confidential(), credential(), credential_remote_context_is_denied_and_scope_is_rechecked(), evidence(), GovernedRetrievalService, GovernedRetrievalService<S> (+36 more)

### Community 33 - "Community 33"
Cohesion: 0.08
Nodes (39): BlobId, BlobStore, BlobStoreError, BlobTooLarge, InputRead, IntegrityMismatch, Io, LockPoisoned (+31 more)

### Community 34 - "Community 34"
Cohesion: 0.09
Nodes (35): ACCOUNT_HEADER, ApiTokenListResponse, auth_config(), AuthConfigResponse, check_optional_origin(), client_rate_limit_key(), cookie_name(), create_my_token() (+27 more)

### Community 35 - "Community 35"
Cohesion: 0.07
Nodes (10): InkAuthoringHost, ActiveStrokeSession, CommittedInkCanvasView, InkCoordinateMapper, InkBrush, InkSample, InkStroke, InkTool (+2 more)

### Community 36 - "Community 36"
Cohesion: 0.08
Nodes (42): FrontmatterStatus, Absent, Malformed, Parsed, MarkdownProjection, ProjectionLink, ProjectionLinkKind, Markdown (+34 more)

### Community 37 - "Community 37"
Cohesion: 0.08
Nodes (37): ActiveVaultIdentity, BINDING_PREFIX, concurrent_stores_converge_on_one_identity(), creates_private_identity_once_and_reloads_stable_ids(), FILE_NAME, invalid_schema_and_unknown_fields_fail_closed(), LOCK_FILE_NAME, MAX_RECORD_BYTES (+29 more)

### Community 39 - "Community 39"
Cohesion: 0.11
Nodes (20): Api, decode(), Document, document_endpoint(), endpoint(), Error, Address, AlreadyExists (+12 more)

### Community 40 - "Community 40"
Cohesion: 0.06
Nodes (34): TrustedLocalProvisioningBootstrap, LocalSessionHandoffConfigurationError, InvalidHandoffTimeToLive, InvalidSessionTimeToLive, ZeroHandoffCapacity, ZeroSessionCapacity, is_native_keyring_supported(), OsNativeKeyLifecycleRuntime (+26 more)

### Community 41 - "Community 41"
Cohesion: 0.08
Nodes (25): acquire_writer_lock(), BACKEND_BIN_ENV, ensure_private_dir(), generate_ephemeral_hex_key(), generates_distinct_64_char_lowercase_hex_keys(), LOCAL_OWNER_ACCOUNT, LocalCore, LocalCoreError (+17 more)

### Community 42 - "Community 42"
Cohesion: 0.08
Nodes (29): router(), router(), read_attachment(), router(), SHA256_HEADER, router(), evaluate_readiness(), health() (+21 more)

### Community 43 - "Community 43"
Cohesion: 0.08
Nodes (21): readiness_name(), review_reason_name(), InterruptedKeyOperation, InterruptedOperationObservation, CommittedNeedsJournalRepair, PublishIncomplete, SecureStateUnknown, KeyLifecycleReviewItem (+13 more)

### Community 44 - "Community 44"
Cohesion: 0.12
Nodes (36): accepts_nested_unicode_and_spaces(), accepts_underscore_system_directories(), canonical_path_can_represent_a_directory(), scan_notes_recursive(), CallToolResult, call_tool(), CreateDirectoryArgs, CreateNoteArgs (+28 more)

### Community 45 - "Community 45"
Cohesion: 0.08
Nodes (29): attachment_path_accepts_images_and_pdf_and_rejects_other_extensions(), AttachmentKind, Gif, Jpeg, Pdf, Png, Webp, AttachmentPath (+21 more)

### Community 46 - "Community 46"
Cohesion: 0.06
Nodes (10): browserOfflineStores, buildSnippet(), extractMarkdownTitle(), IndexedDbOfflineSyncStore, InMemoryOfflineSyncStore, isQuotaExceededError(), OfflineOutboxRecord, OfflineStorageQuotaError (+2 more)

### Community 47 - "Community 47"
Cohesion: 0.06
Nodes (32): isRetryable(), resolveMarkdownLink(), AttachmentPreviewState, DisambiguationPrompt, DocumentPane(), activateResolvedLink(), handlePreviewClick(), openAttachmentPreview() (+24 more)

### Community 48 - "Community 48"
Cohesion: 0.10
Nodes (10): SharePdfExporter, PublishedInkReceipt, SyncEndpointConfig, decodeInkDocumentV1(), encode(), InkCanvas, InkDocumentV1, InkLayer (+2 more)

### Community 49 - "Community 49"
Cohesion: 0.08
Nodes (37): apply_markdown_tool(), apply_tool_with_editor_state(), byte_to_char(), char_to_byte(), expanded_line_range(), find_toggle_button(), insert_block_snippet(), insert_code_block() (+29 more)

### Community 50 - "Community 50"
Cohesion: 0.17
Nodes (12): GalaxyOutboxEntry, GalaxySyncConflict, LocalNoteSearchHit, LocalVaultRepository, VaultNoteKind, INK, MARKDOWN, VaultNoteRecord (+4 more)

### Community 51 - "Community 51"
Cohesion: 0.10
Nodes (27): list_tree(), RFC3339_MILLISECONDS, TreeEntryResponse, TreeEntryType, Directory, File, TreeQuery, TreeResponse (+19 more)

### Community 52 - "Community 52"
Cohesion: 0.07
Nodes (29): AiDraftPanelProps, ObjectsPanelProps, notifyOtherTabs(), useWebSession(), login(), logout(), WebSession, fetchAuthConfig() (+21 more)

### Community 53 - "Community 53"
Cohesion: 0.06
Nodes (14): BLOB_ID, blob_ids_require_canonical_sha256_and_round_trip(), IdentityError, InvalidBlobId, InvalidMediaType, InvalidUuid, UuidV7Required, uuid_v7_id! (+6 more)

### Community 54 - "Community 54"
Cohesion: 0.09
Nodes (19): LocalProvisioningTokenSource, GuardedOsSecretStoreError, creates_once_in_dedicated_service_and_loads_without_regeneration(), debug_does_not_expose_token_material_or_backend(), EntropyError, FailingGenerator, FakeBackend, FixedGenerator (+11 more)

### Community 55 - "Community 55"
Cohesion: 0.11
Nodes (28): MarkdownDocument, MarkdownPath, SearchResult, accepts_empty_and_exact_limit_but_rejects_larger_content(), allows_only_one_concurrent_create_for_the_same_path(), concurrent_updates_with_one_base_hash_allow_only_one_success(), content_hash(), creates_utf8_markdown_and_returns_metadata() (+20 more)

### Community 56 - "Community 56"
Cohesion: 0.08
Nodes (35): DirectoryLoadStatus, TreeDirectoryState, TreeLoadError, TreeLoadResult, TreeNode, TreeNodeKind, appendVisibleChildren(), buildVisibleTreeItems() (+27 more)

### Community 57 - "Community 57"
Cohesion: 0.13
Nodes (34): scan_inline_tags(), append_code_line_tokens(), append_inline_markdown_tokens(), append_plain(), callout_accent_color(), classify_code_identifier(), detect_frontmatter_end_line(), EDITOR_FONT_SIZE (+26 more)

### Community 58 - "Community 58"
Cohesion: 0.11
Nodes (9): PalmRejectionFilter, MainActivity, SamsungImportReport, SamsungNotesImporter, PdfAnnotationStore, PreservedPdfSource, LocalInkRepository, StoredMeta (+1 more)

### Community 59 - "Community 59"
Cohesion: 0.08
Nodes (26): fails_closed_for_missing_locked_and_wrong_length_keys(), FakeSecretReader, KEY_BYTES, map_keyring_error(), MAX_KEY_ID_CHARS, MAX_NAMESPACE_CHARS, NativeSecretReader, OsKeyringConfigError (+18 more)

### Community 60 - "Community 60"
Cohesion: 0.09
Nodes (25): lists_nested_directory_through_vault_policy(), TreeReader, distinguishes_missing_file_and_unavailable_roots(), distinguishes_missing_read_targets_and_create_parents(), map_root_error(), path(), reject_symlink(), rejects_an_existing_create_target_symlink() (+17 more)

### Community 61 - "Community 61"
Cohesion: 0.12
Nodes (21): AuthenticatedSyncDevice, BLOB_UPLOAD_BODY_LIMIT, BlobQuery, ChangesQuery, DEFAULT_PAGE_LIMIT, DEVICE_ID_HEADER, get_blob(), get_changes() (+13 more)

### Community 62 - "Community 62"
Cohesion: 0.10
Nodes (22): case_fold_path_key(), detects_case_folding_collisions_while_preserving_original_path(), CachedVaultFileStat, compute_operation_digest(), extract_change_row(), extract_entity_row(), find_receipt_tx(), insert_receipt_tx() (+14 more)

### Community 63 - "Community 63"
Cohesion: 0.05
Nodes (38): accounts-url, remoteRef, secretKey, SecretStore bw-knowledgeos-store, ExternalSecret knowledgeos-postgres, apiVersion, kind, metadata (+30 more)

### Community 64 - "Community 64"
Cohesion: 0.15
Nodes (30): ApplyChangesResponse, ChangesPage, classify_status(), fetch_local_status(), fetch_remote_blob_text(), get_local_status(), hydrate_from_snapshot(), hydrate_from_snapshot_with_chunk_limit() (+22 more)

### Community 65 - "Community 65"
Cohesion: 0.13
Nodes (21): AdminCreatedTokenResponse, AdminCreateTokenBody, AdminTokensResponse, AuditEventsResponse, AuditQuery, create_invite(), create_user_token(), CreateInviteBody (+13 more)

### Community 66 - "Community 66"
Cohesion: 0.09
Nodes (18): BootstrapError, LocalProvisioningBootstrapReceipt, LocalProvisioningTokenBootstrap, RecordingBootstrap, redacts_platform_failure_and_rejects_zero_limit(), returns_only_vault_bound_non_secret_receipt(), TrustedLocalProvisioningBootstrap<B>, TrustedLocalProvisioningBootstrapConfigurationError (+10 more)

### Community 67 - "Community 67"
Cohesion: 0.10
Nodes (27): api_token_digest(), API_TOKEN_DOMAIN, API_TOKEN_PREFIX, AuditEventRecord, CreatedInvite, CreateInviteRequest, ensure_token_within_owner_scope(), format_rfc3339() (+19 more)

### Community 68 - "Community 68"
Cohesion: 0.12
Nodes (26): accepts_empty_and_exact_limit_files_but_rejects_larger_files(), accepts_the_default_five_mib_boundary(), computes_the_standard_sha256_digest(), enforce_size(), map_io_error(), markdown_path(), MarkdownReader, MarkdownReadError (+18 more)

### Community 69 - "Community 69"
Cohesion: 0.23
Nodes (27): LinkedMarkdownUpdate, validate_content_hash(), validate_portable_sync_path(), now_rfc3339(), scope_allows_path(), apply_create(), apply_move(), apply_move_with_links() (+19 more)

### Community 70 - "Community 70"
Cohesion: 0.09
Nodes (14): App, LoginTab, LocalVault, Server, apply_theme(), App, LaunchOption, Demo (+6 more)

### Community 71 - "Community 71"
Cohesion: 0.12
Nodes (19): accept_draft(), AcceptDraftRequest, build_grounded_markdown(), CitationResponse, create_grounded_draft(), DEFAULT_CITATION_LIMIT, GroundedDraftRequest, GroundedDraftResponse (+11 more)

### Community 72 - "Community 72"
Cohesion: 0.09
Nodes (17): ensure_remaining_active_admin(), HostedUserRecord, RegisterPendingRequest, RegisterWithInviteRequest, resolve_invite_display_and_scope(), resolve_user_patch(), ResolvedUserPatch, UpdateUserOutcome (+9 more)

### Community 73 - "Community 73"
Cohesion: 0.14
Nodes (18): configuration_and_capacity_are_bounded(), exchanges_once_and_authenticates_vault_bound_session(), expiration(), expired_handoff_and_revoked_session_fail_closed(), HANDOFF_DOMAIN, IssuedLocalSession, IssuedLocalSessionHandoff, local_session_handoff_pair() (+10 more)

### Community 74 - "Community 74"
Cohesion: 0.12
Nodes (19): does_not_return_non_matching_or_out_of_scope_rows(), evidence(), FakeCodecError, MAX_SOURCE_SCAN, ObjectIndexRetrievalSource, ObjectIndexRetrievalSource<C>, rejects_ciphertext_swap_and_codec_failures(), request() (+11 more)

### Community 75 - "Community 75"
Cohesion: 0.10
Nodes (26): open_with_system_viewer(), app_data_dir(), default_attachment_dir(), default_draft_dir(), default_standalone_vault_dir(), DESKTOP_ATTACHMENT_DIR_ENV, DESKTOP_DRAFT_DIR_ENV, env_dir() (+18 more)

### Community 76 - "Community 76"
Cohesion: 0.18
Nodes (13): GalaxySyncMeta, GalaxySyncOutcome, PortableVaultSyncEngine, ChangesFetchResult, Page, ResnapshotRequired, OpSubmitResult, Accepted (+5 more)

### Community 77 - "Community 77"
Cohesion: 0.15
Nodes (15): get_object(), get_object_blob(), IDEMPOTENCY_KEY_HEADER, list_objects(), ObjectDetailResponse, ObjectListResponse, ObjectSummaryResponse, publish_ink() (+7 more)

### Community 78 - "Community 78"
Cohesion: 0.08
Nodes (32): InkBrushDto, InkDocumentError, CountOverflow, DuplicateLayerId, DuplicateStrokeId, EmptySource, EmptyStroke, InvalidBrushSize (+24 more)

### Community 79 - "Community 79"
Cohesion: 0.12
Nodes (13): ensure_private_dir(), materializes_exact_bytes_and_decodes_valid_png(), MAX_DECODED_IMAGE_PIXELS, TEMP_COUNTER, Draft, DRAFT_SCHEMA_VERSION, draft_store_round_trips_and_isolates_accounts_and_origins(), ensure_private_dir() (+5 more)

### Community 80 - "Community 80"
Cohesion: 0.20
Nodes (19): apply_changes(), apply_snapshot(), ApplyChangesBody, ApplyChangesResponse, ApplySnapshotBody, ensure_local_sync_enabled(), ensure_path_in_scope(), local_status() (+11 more)

### Community 81 - "Community 81"
Cohesion: 0.14
Nodes (17): IndexedMarkdownWriter, index_document(), IndexSyncError, Index, Path, Read, ScanIo, IndexSyncReport (+9 more)

### Community 82 - "Community 82"
Cohesion: 0.08
Nodes (11): ApiTokenRecord, CreateApiTokenRequest, CreatedApiToken, HostedAuthOutcome, Active, Disabled, InvalidCredentials, PendingApproval (+3 more)

### Community 83 - "Community 83"
Cohesion: 0.14
Nodes (17): ACCOUNT_FREE_FAILURE_BURST, account_only_bucket_blocks_distributed_ip_brute_force(), account_only_key(), BASE_LOCKOUT_SECS, bucket_key(), check_entry_blocked(), FAILURE_WINDOW, FailureState (+9 more)

### Community 84 - "Community 84"
Cohesion: 0.08
Nodes (20): has_windows_drive_prefix(), MAX_PATH_BYTES, MAX_SEGMENT_BYTES, PathError, AbsolutePath, AmbiguousPercentEncoding, ControlCharacter, CurrentDirectorySegment (+12 more)

### Community 85 - "Community 85"
Cohesion: 0.07
Nodes (29): APP_GID, APP_UID, build, cap_drop, environment, image, init, ports (+21 more)

### Community 86 - "Community 86"
Cohesion: 0.10
Nodes (17): account_role(), ACCOUNTS_POSTGRES_URL_ENV, bounded_pool_enforces_max_active_limit_and_releases_on_drop(), BoundedConnectionPool, BoundedConnectionPool<C>, configured_max_active_pg_connections(), connect(), DEFAULT_MAX_ACTIVE_PG_CONNECTIONS (+9 more)

### Community 87 - "Community 87"
Cohesion: 0.15
Nodes (23): build_initialize_result(), CallToolParams, handle_message(), handle_tools_call(), InitializeParams, DEFAULT_PROTOCOL_VERSION, ERR_INTERNAL_ERROR, ERR_INVALID_PARAMS (+15 more)

### Community 88 - "Community 88"
Cohesion: 0.11
Nodes (17): AiDraftPanel(), DocumentPaneProps, Navigation(), NavigationMode, NavigationProps, useNavigationSearch(), ObjectsPanel(), documentUrl() (+9 more)

### Community 89 - "Community 89"
Cohesion: 0.10
Nodes (13): AttachmentBlob, DocumentBacklink, DocumentHeading, extractErrorMessage(), Fetcher, HttpVaultOpsClient, MoveEntryResult, ResolvedDocumentLink (+5 more)

### Community 90 - "Community 90"
Cohesion: 0.14
Nodes (9): ActiveEditorTool, Eraser, Highlighter, Lasso, Pen, InkCanvasController, HistorySnapshot, InkPageState (+1 more)

### Community 91 - "Community 91"
Cohesion: 0.17
Nodes (16): create_directory(), CreateDirectoryRequest, CreateDirectoryResponse, list_trash(), move_entry(), MoveRequest, restore_trash(), RestoreTrashRequest (+8 more)

### Community 92 - "Community 92"
Cohesion: 0.16
Nodes (20): RFC-3339, TreeListing, Fetcher, HttpTreeClient, invalidResponse(), isDirectoryPath(), isRecord(), isTreeNodeKind() (+12 more)

### Community 93 - "Community 93"
Cohesion: 0.16
Nodes (18): SearchResponse, SearchResult, handleSearchKeyDown(), LoadStatus, SearchPanel(), SearchPanelProps, LoadStatus, Fetcher (+10 more)

### Community 94 - "Community 94"
Cohesion: 0.09
Nodes (20): enforces_portable_sync_paths_across_windows_and_macos(), is_windows_reserved_name(), define_sync_uuid!, SyncConflictDetails, SyncDomainError, InvalidContentHash, InvalidDeviceName, InvalidPath (+12 more)

### Community 95 - "Community 95"
Cohesion: 0.09
Nodes (19): AppError, InsecureTrustedOrigin, InvalidLogFilter, InvalidMaxAttachmentBytes, InvalidMaxMarkdownBytes, InvalidSocketAddress, InvalidTrustedOrigin, InvalidWebAccounts (+11 more)

### Community 96 - "Community 96"
Cohesion: 0.19
Nodes (13): get_configured_origin(), loopback_request(), main(), patch_origin(), pause_active_timers(), record_timers(), restart_backend(), restore_timers() (+5 more)

### Community 97 - "Community 97"
Cohesion: 0.11
Nodes (12): HANDOFF_FRAME_BYTES, HANDOFF_FRAME_VERSION, IPC_DIRECTORY_NAME, peer_policy_requires_exact_socket_owner_uid(), peer_uid_is_authorized(), PRIVATE_DIRECTORY_MODE, PRIVATE_SOCKET_MODE, same_uid_receives_one_binary_handoff_and_socket_is_private() (+4 more)

### Community 98 - "Community 98"
Cohesion: 0.14
Nodes (10): CATALOG_DB_FILE, extract_raw_summary_row(), INIT_SCHEMA_SQL, parse_summary_row(), RawSummaryRow, reject_symlink_database(), restrict_database_permissions(), SqliteObjectCatalog (+2 more)

### Community 99 - "Community 99"
Cohesion: 0.15
Nodes (4): AesGcmDeviceTokenProtector, AndroidKeyStoreTokenProtector, DeviceTokenCipher, DeviceTokenProtector

### Community 100 - "Community 100"
Cohesion: 0.13
Nodes (14): bootstrap_local_auth(), BOOTSTRAP_LOCAL_AUTH_COMMAND, init_tracing(), init_tracing_stderr(), main(), MCP_STDIO_COMMAND, MCP_STDIO_FLAG, preserves_explicit_trusted_origin_when_ephemeral_port_binds() (+6 more)

### Community 101 - "Community 101"
Cohesion: 0.16
Nodes (10): accepts_only_exact_lowercase_32_byte_hex(), AuthenticatedLocalSession, decode_secret(), enforce_trusted_origin(), exchange_handoff(), extracts_one_exact_session_cookie_and_rejects_duplicates(), HandoffExchangeRequest, MAX_EXCHANGE_BODY_BYTES (+2 more)

### Community 102 - "Community 102"
Cohesion: 0.16
Nodes (8): exact_confirmation_creates_matching_single_use_capability(), ExplicitKeyProvisioningApproval, KeyProvisioningAction, Provision, Rotate, KeyProvisioningRequest, normalization_typo_and_wrong_action_fail_closed(), operation_action_name()

### Community 103 - "Community 103"
Cohesion: 0.13
Nodes (9): accept_loop_stops_on_shutdown_and_removes_its_socket(), PendingSocketCleanup, rejects_existing_endpoint_and_unsafe_directory(), remove_socket_if_unchanged(), SocketIdentity, UnixLocalSessionHandoffRunError, Accept, ClockUnavailable (+1 more)

### Community 104 - "Community 104"
Cohesion: 0.16
Nodes (13): ALLOW_INSECURE_LOOPBACK_ENV, build_tls_connector(), connect_accounts_postgres(), connect_object_postgres(), CONNECT_TIMEOUT, connect_tls_required(), is_loopback_only_pg(), loopback_detection_accepts_only_local_hosts() (+5 more)

### Community 105 - "Community 105"
Cohesion: 0.23
Nodes (12): decode_png_rgba(), BackendServer, live_axum_end_to_end_reader_editor_create_save_conflict_and_restart_recovery(), live_axum_links_disambiguation_backlinks_and_attachments_preserve_bytes_and_scope(), live_axum_vault_organize_create_folder_move_with_link_update_and_trash_restore(), resolve_backend_bin(), SERVER_SEQ, standalone_desktop_hydrates_101_plus_paginated_snapshot_preserves_concurrent_changes_and_resumes_after_interruption() (+4 more)

### Community 106 - "Community 106"
Cohesion: 0.13
Nodes (14): ERR_PARSE_ERROR, BoundedLine, Eof, Line, TooLarge, max_stdio_line_bytes(), read_bounded_line_async(), read_bounded_line_sync() (+6 more)

### Community 107 - "Community 107"
Cohesion: 0.22
Nodes (20): contains_redaction_placeholder(), ContentTrustSummary, credential_frontmatter_masks_full_body_and_snippet(), extract_frontmatter_block(), FrontmatterFlags, govern_document_title(), govern_markdown_content(), govern_search_hit() (+12 more)

### Community 108 - "Community 108"
Cohesion: 0.17
Nodes (12): token_digest(), editor(), expired_sessions_are_neither_resolved_nor_counted_toward_capacity(), MAX_SESSIONS, replacing_current_session_at_capacity_does_not_revoke_other_sessions(), Session, SESSION_TTL, SessionError (+4 more)

### Community 109 - "Community 109"
Cohesion: 0.11
Nodes (20): apiVersion, data, kind, metadata, apiVersion, data, kind, metadata (+12 more)

### Community 110 - "Community 110"
Cohesion: 0.12
Nodes (20): PersistentVolumeClaim knowledgeos-rehearsal-vault, PersistentVolumeClaim knowledgeos-rehearsal-state, app.kubernetes.io/component, app.kubernetes.io/name, labels, name, namespace, apiVersion (+12 more)

### Community 111 - "Community 111"
Cohesion: 0.10
Nodes (20): compilerOptions, composite, isolatedModules, jsx, jsxImportSource, lib, module, moduleDetection (+12 more)

### Community 112 - "Community 112"
Cohesion: 0.12
Nodes (20): prepare_private_ipc_directory(), reject_existing_endpoint(), UnixLocalSessionHandoffBindError, Bind, CanonicalizeStateRoot, ConfigureNonblocking, ConfigureTokioListener, CreateIpcDirectory (+12 more)

### Community 113 - "Community 113"
Cohesion: 0.15
Nodes (7): NativeProvisioningRuntime<S, G>, NativeProvisioningRuntimeError, Authentication, Challenge, ChallengeConfiguration, SessionVaultMismatch, TokenLoad

### Community 114 - "Community 114"
Cohesion: 0.22
Nodes (12): KeyProvisioningChallengeRegistry, KeyProvisioningChallengeService, concurrent_requests_share_one_lazy_token_load(), FixedTokenSource, lazily_loads_once_and_completes_one_time_challenge_flow(), NativeProvisioningRuntime, runtime(), SequenceGenerator (+4 more)

### Community 115 - "Community 115"
Cohesion: 0.12
Nodes (10): KeyProvisioningApprovalError, ConfirmationMismatch, AUTH_DOMAIN, CHALLENGE_BYTES, ChallengeState, debug_output_redacts_authentication_material(), IssuedKeyProvisioningChallenge, MIN_AUTH_TOKEN_BYTES (+2 more)

### Community 116 - "Community 116"
Cohesion: 0.14
Nodes (15): AuthenticatedLocalProvisioningRequest, constant_time_eq(), KeyProvisioningAuthenticationError, InvalidCredentials, KeyProvisioningChallengeError, Authentication, CapacityReached, ChallengeExpired (+7 more)

### Community 117 - "Community 117"
Cohesion: 0.11
Nodes (19): devDependencies, jiti@^2.6.1, jsdom@^28.1.0, npm-run-all2@^8.0.4, oxlint@~1.47.0, @types/jsdom@^27.0.0, @types/react@^19.0.0, @types/react-dom@^19.0.0 (+11 more)

### Community 118 - "Community 118"
Cohesion: 0.18
Nodes (12): apply_wikilink_completion(), char_to_byte(), collect_wikilink_candidates(), detect_unclosed_wikilink(), find_matches_char_ranges(), render_find_replace_bar(), render_wikilink_autocomplete_bar(), replace_all_matches() (+4 more)

### Community 119 - "Community 119"
Cohesion: 0.14
Nodes (11): dummy_hosted_password_hash(), hash_hosted_password(), verify_hosted_password(), CURRENT_KDF_VERSION, dummy_hash(), hash_password(), is_valid_new_password(), MAX_PASSWORD_BYTES (+3 more)

### Community 120 - "Community 120"
Cohesion: 0.26
Nodes (9): authentication_is_required_for_issue_and_consume(), capacity_and_identifier_collisions_fail_closed(), expired_challenge_is_consumed_and_old_entries_release_capacity(), FakeGenerator, issues_bound_challenge_and_consumes_it_once(), request(), service(), timestamp() (+1 more)

### Community 121 - "Community 121"
Cohesion: 0.12
Nodes (16): INK_DOCUMENT_MEDIA_TYPE, INK_DOCUMENT_SCHEMA_VERSION, is_namespaced_extension(), MAX_BRUSH_SIZE_UM, MAX_CANVAS_DIMENSION_UM, MAX_CANVAS_OVERSCAN_UM, MAX_EXTENSION_FIELDS, MAX_INK_DOCUMENT_BYTES (+8 more)

### Community 123 - "Community 123"
Cohesion: 0.15
Nodes (16): MarkdownUpdateError, FileTooLarge, HashConflict, InvalidTarget, InvalidUtf8, Io, LockPoisoned, Metadata (+8 more)

### Community 124 - "Community 124"
Cohesion: 0.23
Nodes (8): DEFAULT_SEARCH_LIMIT, MAX_SEARCH_LIMIT, MAX_SEARCH_QUERY_BYTES, RawSearchQuery, search(), SearchResponse, SearchResultResponse, validate_query()

### Community 125 - "Community 125"
Cohesion: 0.12
Nodes (16): LocalSessionHandoffError, ExpirationOverflow, Generate, HandoffCapacityReached, HandoffExpired, HandoffUnavailable, IdentifierCollision, SessionCapacityReached (+8 more)

### Community 126 - "Community 126"
Cohesion: 0.17
Nodes (4): InkCanvas, InkCanvasDto, InkDocument, InkDocumentDto

### Community 127 - "Community 127"
Cohesion: 0.12
Nodes (15): prettier@3.8.1, @tsconfig/node20@^20.1.6, @types/markdown-it@^14.1.2, @types/node@^20.19.0, vitest@^4.1.12, engines, node, private (+7 more)

### Community 128 - "Community 128"
Cohesion: 0.12
Nodes (16): scripts, build, build-only, dev, format, format:check, generate:pwa-assets, lint (+8 more)

### Community 129 - "Community 129"
Cohesion: 0.13
Nodes (15): KeyLifecycleServiceError, ActiveKeyAlreadyExists, ActiveKeyMissing, ActiveMetadataMissing, ApprovalActionMismatch, Generate, JournalAdvance, JournalBegin (+7 more)

### Community 130 - "Community 130"
Cohesion: 0.25
Nodes (11): accepts_a_positive_custom_markdown_limit(), is_loopback_http_origin(), non_loopback_bind_requires_https_origin(), parse_max_attachment_bytes(), parse_max_markdown_bytes(), rejects_zero_and_non_numeric_markdown_limits(), trusted_origin_requires_exact_http_or_https_origin_without_path(), uses_five_mib_as_the_default_markdown_limit() (+3 more)

### Community 131 - "Community 131"
Cohesion: 0.30
Nodes (8): ACCOUNT_HEADER, authenticate_bearer(), forbidden_origin_response(), handle_delete(), handle_get(), handle_post(), unauthorized_response(), validate_optional_origin()

### Community 132 - "Community 132"
Cohesion: 0.14
Nodes (14): dependencies, codemirror@^6.0.2, @codemirror/lang-markdown@^6.5.1, dompurify@^3.5.1, markdown-it@^14.3.4, react@^19.0.0, react-dom@^19.0.0, react-router@^7.0.0 (+6 more)

### Community 133 - "Community 133"
Cohesion: 0.18
Nodes (11): InputDecision, AcceptDraw, AcceptErase, RejectPalmOrTouch, PointerSampleInfo, PointerToolKind, Finger, Mouse (+3 more)

### Community 134 - "Community 134"
Cohesion: 0.15
Nodes (6): authentication_digest(), KeyProvisioningChallengeConfigurationError, AuthenticationTokenTooShort, InvalidTimeToLive, ZeroCapacity, KeyProvisioningChallengeRegistry<G>

### Community 135 - "Community 135"
Cohesion: 0.19
Nodes (5): InkBrush, InkStroke, InkTool, Highlighter, Pen

### Community 137 - "Community 137"
Cohesion: 0.15
Nodes (13): env, envFrom, image, imagePullPolicy, livenessProbe, name, ports, readinessProbe (+5 more)

### Community 138 - "Community 138"
Cohesion: 0.17
Nodes (11): apiVersion, images, name, newTag, kind, patches, patch, target (+3 more)

### Community 140 - "Community 140"
Cohesion: 0.18
Nodes (11): kubernetes.io/hostname, automountServiceAccountToken, enableServiceLinks, nodeSelector, terminationGracePeriodSeconds, volumes, spec, emptyDir (+3 more)

### Community 141 - "Community 141"
Cohesion: 0.18
Nodes (10): Service knowledgeos-frontend, name, port, protocol, targetPort, apiVersion, kind, spec (+2 more)

### Community 142 - "Community 142"
Cohesion: 0.18
Nodes (11): image, imagePullPolicy, livenessProbe, name, ports, readinessProbe, resources, securityContext (+3 more)

### Community 143 - "Community 143"
Cohesion: 0.18
Nodes (10): eslint@^9.39.2, eslint-config-prettier@^10.1.8, eslint-plugin-oxlint@~1.46.0, typescript-eslint@^8.76.0, @vitest/eslint-plugin@^1.6.9, eslint, eslint-config-prettier, eslint-plugin-oxlint (+2 more)

### Community 144 - "Community 144"
Cohesion: 0.40
Nodes (3): HeadingResponse, MetadataResponse, read_metadata()

### Community 145 - "Community 145"
Cohesion: 0.24
Nodes (9): defaults_to_server_and_accepts_bootstrap_and_mcp_stdio_commands(), parse_mcp_stdio_args(), parse_role(), parse_run_mode(), RunMode, BootstrapLocalAuth, McpStdio, Serve (+1 more)

### Community 146 - "Community 146"
Cohesion: 0.20
Nodes (10): kubernetes.io/hostname, automountServiceAccountToken, enableServiceLinks, nodeSelector, terminationGracePeriodSeconds, volumes, spec, configMap (+2 more)

### Community 147 - "Community 147"
Cohesion: 0.20
Nodes (9): compilerOptions, module, moduleResolution, noEmit, tsBuildInfoFile, types, extends, include (+1 more)

### Community 148 - "Community 148"
Cohesion: 0.38
Nodes (9): archive_app_state(), ensure_target_layout(), main(), require_source(), migrate-obsidian-vault.sh script, sync_active_content(), sync_legacy_trash(), usage() (+1 more)

### Community 150 - "Community 150"
Cohesion: 0.28
Nodes (6): bootstrap-rehearsal-accounts.sh script, ORIG_ACTIVE, ORIG_ENABLED, pause_active_timers(), record_timers(), deploy-and-verify-rehearsal.sh script

### Community 152 - "Community 152"
Cohesion: 0.32
Nodes (3): ProvisioningChallengeGenerator, generates_nonzero_distinct_challenge_ids(), OsRandomChallengeGenerator

### Community 153 - "Community 153"
Cohesion: 0.32
Nodes (8): metadata, app.kubernetes.io/component, app.kubernetes.io/name, monitoring.pinkpg.hs/exclude, labels, name, namespace, metadata

### Community 154 - "Community 154"
Cohesion: 0.25
Nodes (8): type, fsGroup, fsGroupChangePolicy, runAsGroup, runAsNonRoot, runAsUser, seccompProfile, securityContext

### Community 155 - "Community 155"
Cohesion: 0.25
Nodes (8): apiVersion, kind, spec, Deployment knowledgeos-frontend, replicas, revisionHistoryLimit, template, metadata

### Community 156 - "Community 156"
Cohesion: 0.32
Nodes (8): metadata, app.kubernetes.io/component, app.kubernetes.io/name, monitoring.pinkpg.hs/exclude, labels, name, namespace, metadata

### Community 157 - "Community 157"
Cohesion: 0.25
Nodes (6): vite@^7.3.8, vite-plugin-pwa@^1.3.0, @vitejs/plugin-react@^5.0.0, vite, vite-plugin-pwa, @vitejs/plugin-react

### Community 158 - "Community 158"
Cohesion: 0.33
Nodes (4): InkClock, CaptureMonotonic, InkTimeline, InkTimelineDto

### Community 160 - "Community 160"
Cohesion: 0.29
Nodes (6): apiVersion, kind, Service knowledgeos-backend, Deployment knowledgeos-backend, apiVersion, kind

### Community 161 - "Community 161"
Cohesion: 0.29
Nodes (7): spec, replicas, revisionHistoryLimit, strategy, template, type, metadata

### Community 162 - "Community 162"
Cohesion: 0.29
Nodes (7): command, image, imagePullPolicy, name, securityContext, volumeMounts, initContainers

### Community 163 - "Community 163"
Cohesion: 0.29
Nodes (7): name, port, protocol, targetPort, spec, ports, type

### Community 164 - "Community 164"
Cohesion: 0.29
Nodes (6): categories, correctness, env, browser, plugins, $schema

### Community 165 - "Community 165"
Cohesion: 0.33
Nodes (6): app.kubernetes.io/component, app.kubernetes.io/name, app.kubernetes.io/component, app.kubernetes.io/name, matchLabels, selector

### Community 166 - "Community 166"
Cohesion: 0.33
Nodes (6): app.kubernetes.io/component, app.kubernetes.io/name, app.kubernetes.io/component, app.kubernetes.io/name, matchLabels, selector

### Community 167 - "Community 167"
Cohesion: 0.33
Nodes (6): type, runAsGroup, runAsNonRoot, runAsUser, seccompProfile, securityContext

### Community 168 - "Community 168"
Cohesion: 0.40
Nodes (4): apiVersion, kind, namespace, resources

### Community 169 - "Community 169"
Cohesion: 0.40
Nodes (4): printWidth, $schema, semi, singleQuote

### Community 170 - "Community 170"
Cohesion: 0.40
Nodes (3): iconSizes, manifest, requiredFiles

### Community 171 - "Community 171"
Cohesion: 0.50
Nodes (4): SampleTimeReversed, InkLayerDto, InkStrokeDto, validate_samples()

### Community 172 - "Community 172"
Cohesion: 0.50
Nodes (4): overrides, glob, minimatch, sharp

## Knowledge Gaps
- **750 isolated node(s):** `Reader`, `Editor`, `Directory`, `File`, `Markdown` (+745 more)
  These have ≤1 connection - possible missing edges. (Counts symbols only; 1791 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **40 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Error` connect `Community 39` to `Community 0`, `Community 1`, `Community 2`, `Community 3`, `Community 4`, `Community 6`, `Community 8`, `Community 9`, `Community 10`, `Community 11`, `Community 12`, `Community 15`, `Community 16`, `Community 17`, `Community 19`, `Community 20`, `Community 21`, `Community 22`, `Community 26`, `Community 27`, `Community 29`, `Community 31`, `Community 32`, `Community 33`, `Community 37`, `Community 40`, `Community 45`, `Community 51`, `Community 53`, `Community 54`, `Community 55`, `Community 59`, `Community 60`, `Community 64`, `Community 66`, `Community 67`, `Community 68`, `Community 73`, `Community 74`, `Community 81`, `Community 84`, `Community 94`, `Community 95`, `Community 97`, `Community 102`, `Community 104`, `Community 105`, `Community 108`, `Community 114`, `Community 115`, `Community 121`, `Community 152`?**
  _High betweenness centrality (0.181) - this node is a cross-community bridge._
- **What connects `Reader`, `Editor`, `Directory` to the rest of the system?**
  _750 weakly-connected nodes found - possible missing edges._
- **Should `Community 0` be split into smaller, more focused modules?**
  _Cohesion score 0.029401862866120527 - nodes in this community are weakly interconnected._
- **Why does `name` connect `Community 22` to `Community 127`?**
  _High betweenness centrality (0.161) - this node is a cross-community bridge._
- **Should `Community 1` be split into smaller, more focused modules?**
  _Cohesion score 0.03686396677050883 - nodes in this community are weakly interconnected._
- **Why does `react` connect `Community 93` to `Community 14`, `Community 25`, `Community 28`, `Community 47`, `Community 52`, `Community 56`, `Community 88`, `Community 127`, `Community 132`?**
  _High betweenness centrality (0.129) - this node is a cross-community bridge._
- **Should `Community 2` be split into smaller, more focused modules?**
  _Cohesion score 0.039892183288409704 - nodes in this community are weakly interconnected._