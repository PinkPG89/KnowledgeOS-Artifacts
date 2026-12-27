<!-- source_repo: kos-snap-13e0ca5 | source_revision: 13e0ca5417c5e262e203ac21b3d8b56183ab812a -->
# Graph Report - kos-snap-13e0ca5  (2026-12-27)

## Corpus Check
- 232 files · ~208,723 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 6183 nodes · 16829 edges · 213 communities (172 shown, 41 thin omitted)
- Extraction: 97% EXTRACTED · 3% INFERRED · 0% AMBIGUOUS · INFERRED: 540 edges (avg confidence: 0.84)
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

## God Nodes (most connected - your core abstractions)
1. `AppState` - 157 edges
2. `ApiError` - 156 edges
3. `Timestamp` - 139 edges
4. `SyncStoreError` - 125 edges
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

## Communities (213 total, 41 thin omitted)

### Community 0 - "Community 0"
Cohesion: 0.06
Nodes (71): KeyMetadataStore, RECENT_TERMINAL_OPERATION_LIMIT, activate_pointer_in_transaction(), database_error(), DATABASE_FILE_NAME, ensure_revision(), ensure_vault(), immediate_transaction() (+63 more)

### Community 1 - "Community 1"
Cohesion: 0.05
Nodes (47): OBJECT_MANIFEST_SCHEMA_VERSION, INIT_SCHEMA_SQL, insert_published_object_tx(), object_summary_from_commit(), PgJob, PgObjectCatalog, PgObjectStorage, row_to_summary() (+39 more)

### Community 2 - "Community 2"
Cohesion: 0.04
Nodes (38): KeyOperationAuditEvent, KeyOperationAuditOrigin, MigrationSnapshot, Recorded, KeyOperationAuditPage, KeyOperationAuditRepository, KeyOperationJournal, KeyOperationJournalInvariantError (+30 more)

### Community 3 - "Community 3"
Cohesion: 0.08
Nodes (60): SyncChangeEvent, apply_single_remote_delete(), apply_single_remote_write(), check_moved_source_divergence(), cleanup_moved_source_after_publish(), cleanup_superseded_move_source(), ConflictResolution, AcceptServer (+52 more)

### Community 4 - "Community 4"
Cohesion: 0.04
Nodes (44): ByteSpan, ByteSpanDto, Confidence, default_policy_engine_blocks_credentials_and_requires_external_approval(), finding_round_trips_and_preserves_location(), FindingLocation, Artifact, ArtifactSpan (+36 more)

### Community 5 - "Community 5"
Cohesion: 0.06
Nodes (46): reconciliation_request(), abandon_records_present_or_missing_without_creating_metadata(), approval_is_bound_to_exact_vault_and_key(), approved_orphan_cleanup_is_audited_and_clears_required_status(), committed_provision(), committed_rotation_moves_previous_key_to_retiring_atomically(), CommittedOperationRepair, ExactSecureKeyDelete (+38 more)

### Community 6 - "Community 6"
Cohesion: 0.04
Nodes (54): accepts_nested_unicode_and_spaces(), accepts_underscore_system_directories(), attachment_path_accepts_images_and_pdf_and_rejects_other_extensions(), AttachmentKind, Gif, Jpeg, Pdf, Png (+46 more)

### Community 7 - "Community 7"
Cohesion: 0.06
Nodes (55): corrupted_schema_is_replaced_and_concurrent_upserts_are_serialized(), CREATE_SCHEMA_SQL, DATABASE_FILE_NAME, database_paths(), delete_and_rebuild_are_projection_only_operations(), entry(), entry_from_row(), identity_conflict_never_reassigns_evidence() (+47 more)

### Community 8 - "Community 8"
Cohesion: 0.06
Nodes (40): approval(), approval_action_mismatch_is_rejected_before_key_generation_or_storage(), FakeSecureStore, FakeSecureStoreError, AlreadyExists, InjectedReadFailure, Missing, FaultRepository (+32 more)

### Community 9 - "Community 9"
Cohesion: 0.06
Nodes (49): Response, normalize_new_directory_path(), error_message(), Pending, AiDraft, Create, Load, Login (+41 more)

### Community 10 - "Community 10"
Cohesion: 0.07
Nodes (19): ApiError, action_name(), execute_challenge(), issue_challenge(), key_operation_audit(), lifecycle_status(), map_challenge_consumption_error(), map_challenge_error() (+11 more)

### Community 11 - "Community 11"
Cohesion: 0.05
Nodes (43): context_requires_evidence_and_unique_ids(), ContextPack, ContextPackDto, evidence(), EvidenceKind, Metadata, Note, OriginalMedia (+35 more)

### Community 12 - "Community 12"
Cohesion: 0.06
Nodes (37): validate_device_name(), parse_conflict_row(), SyncStore, AuthenticatedDevice, ChangesPage, DEVICE_TOKEN_DOMAIN, ensure_local_journal_path_column(), ensure_vault_meta() (+29 more)

### Community 13 - "Community 13"
Cohesion: 0.06
Nodes (47): accepted_ai_artifact_requires_derivation(), ARTIFACT_ID, BLOB_ID, DERIVATION_ID, duplicate_artifact_ids_and_tags_are_rejected(), empty_audio_invalid_text_and_time_regression_are_rejected(), invalid_extension_keys_are_rejected(), is_namespaced_extension() (+39 more)

### Community 14 - "Community 14"
Cohesion: 0.05
Nodes (38): KeyLifecycleService, KeyLifecycleServiceError, ActiveKeyAlreadyExists, ActiveKeyMissing, ApprovalActionMismatch, Generate, JournalAdvance, JournalBegin (+30 more)

### Community 15 - "Community 15"
Cohesion: 0.08
Nodes (24): access_from_fields(), HostedAuthError, AccountAlreadyExists, InvalidInvite, InvalidPassword, InvalidSession, InviteNotFound, LastAdminProtected (+16 more)

### Community 16 - "Community 16"
Cohesion: 0.05
Nodes (41): AdminPanel(), approveUser(), revokeInvite(), saveUserPermissions(), submitInvite(), toggleUserStatus(), AdminPanelProps, AdminSection (+33 more)

### Community 17 - "Community 17"
Cohesion: 0.06
Nodes (42): MoveResponse, UpdatedLinkResponse, ensure_parent_directories_safe(), is_descendant_of(), is_under_trash(), map_create_dir_error(), MovedKind, Directory (+34 more)

### Community 18 - "Community 18"
Cohesion: 0.09
Nodes (42): SearchQuery, count_term(), create_schema(), create_schema_in_transaction(), CREATE_SCHEMA_SQL, DATABASE_FILE_NAME, database_paths(), delete_in_transaction() (+34 more)

### Community 19 - "Community 19"
Cohesion: 0.06
Nodes (49): Backlink, LinkKind, Markdown, MarkdownImage, Wiki, WikiEmbed, RestoreResult, TrashEntry (+41 more)

### Community 20 - "Community 20"
Cohesion: 0.10
Nodes (40): normalize_new_note_path(), render_properties_card(), toggle_task_line_in_draft(), ACCENT, BANNER_BG, BORDER, CANVAS, CODE_BG (+32 more)

### Community 21 - "Community 21"
Cohesion: 0.07
Nodes (45): IndexedMarkdownWriter, MarkdownDocument, MarkdownPath, SearchResult, accepts_empty_and_exact_limit_but_rejects_larger_content(), allows_only_one_concurrent_create_for_the_same_path(), concurrent_updates_with_one_base_hash_allow_only_one_success(), content_hash() (+37 more)

### Community 22 - "Community 22"
Cohesion: 0.08
Nodes (44): classify_existing_target(), create_manifest_temporary(), enforce_base_hash(), enforce_manifest_size(), enforce_next_revision(), ensure_directory(), MANIFEST_FILE_NAME, manifest_hash_uses_canonical_sha256_tokens() (+36 more)

### Community 23 - "Community 23"
Cohesion: 0.05
Nodes (19): InkAuthoringHost, ActiveStrokeSession, CommittedInkCanvasView, InkCoordinateMapper, InputDecision, AcceptDraw, AcceptErase, RejectPalmOrTouch (+11 more)

### Community 24 - "Community 24"
Cohesion: 0.07
Nodes (45): BacklinkResponse, LinkResponse, Backlink, DocumentHeading, DocumentMetadata, LinkKind, Markdown, MarkdownImage (+37 more)

### Community 25 - "Community 25"
Cohesion: 0.07
Nodes (38): EntityKind, Attachment, Folder, KnowledgeObject, Markdown, SyncConflictDetails, SyncEntityRecord, SyncOperationPayload (+30 more)

### Community 26 - "Community 26"
Cohesion: 0.05
Nodes (46): AcceptDraftRequest, ACCOUNT_HEADER, classify_http_error(), conflict_and_duplicate_errors_decode_structured_backend_codes(), CreateDirectoryRequest, CreateDirectoryResponse, CreateFile, Credentials (+38 more)

### Community 27 - "Community 27"
Cohesion: 0.08
Nodes (44): assemble_context(), candidate_rejects_unattached_finding_and_nul_mask(), confidential(), credential(), credential_remote_context_is_denied_and_scope_is_rechecked(), evidence(), GovernedRetrievalService, GovernedRetrievalService<S> (+36 more)

### Community 28 - "Community 28"
Cohesion: 0.08
Nodes (39): BlobId, BlobStore, BlobStoreError, BlobTooLarge, InputRead, IntegrityMismatch, Io, LockPoisoned (+31 more)

### Community 29 - "Community 29"
Cohesion: 0.09
Nodes (35): ACCOUNT_HEADER, ApiTokenListResponse, auth_config(), AuthConfigResponse, check_optional_origin(), client_rate_limit_key(), cookie_name(), create_my_token() (+27 more)

### Community 30 - "Community 30"
Cohesion: 0.08
Nodes (30): AUTH_DOMAIN, AuthenticatedLocalProvisioningRequest, authentication_digest(), authentication_is_required_for_issue_and_consume(), capacity_and_identifier_collisions_fail_closed(), CHALLENGE_BYTES, ChallengeState, constant_time_eq() (+22 more)

### Community 31 - "Community 31"
Cohesion: 0.05
Nodes (29): ApiTokenRecord, HostedAuthOutcome, Active, Disabled, InvalidCredentials, PendingApproval, HostedAuthStore, intersect_token_access() (+21 more)

### Community 32 - "Community 32"
Cohesion: 0.09
Nodes (12): PreservedPdfSource, SharePdfExporter, decodeInkDocumentV1(), encode(), InkBrush, InkCanvas, InkDocumentV1, InkLayer (+4 more)

### Community 33 - "Community 33"
Cohesion: 0.08
Nodes (28): CredentialBackend, GuardedOsKeyringStore, GuardedOsKeyringStoreError, AmbiguousEntry, DeleteVerificationFailed, InvalidLocator, InvalidStoredKeyLength, InvalidStoredSecret (+20 more)

### Community 34 - "Community 34"
Cohesion: 0.07
Nodes (28): active_pointer_rejects_unpublished_key_and_zero_generation(), ActiveKeyPointer, ActiveKeyPointerDto, invalid_state_transitions_and_timestamp_regression_are_rejected(), KEY_ID, KeyLifecycleError, InvalidProvisioningMetadata, InvalidStateTransition (+20 more)

### Community 35 - "Community 35"
Cohesion: 0.10
Nodes (22): Api, decode(), Document, document_endpoint(), document_path_segments_remain_distinct_from_url_syntax(), endpoint(), Error, Address (+14 more)

### Community 36 - "Community 36"
Cohesion: 0.08
Nodes (34): Directory, Entry, Kind, Directory, File, LinkTargetKind, Attachment, Note (+26 more)

### Community 37 - "Community 37"
Cohesion: 0.07
Nodes (46): ActiveKeyStatusResponse, DEFAULT_AUDIT_PAGE_SIZE, ExecuteProvisioningChallengeRequest, ExecuteProvisioningChallengeResponse, exposes_only_observation_appropriate_reconciliation_actions(), InterruptedOperationResponse, is_challenge_id(), IssueProvisioningChallengeRequest (+38 more)

### Community 38 - "Community 38"
Cohesion: 0.06
Nodes (32): aead_codec(), AeadCodecConfigError, InvalidWriteKeyId, WriteKeyIdTooLong, AeadCodecError, AuthenticationFailed, Candidate, Deserialize (+24 more)

### Community 39 - "Community 39"
Cohesion: 0.08
Nodes (29): router(), router(), read_attachment(), router(), SHA256_HEADER, router(), evaluate_readiness(), health() (+21 more)

### Community 40 - "Community 40"
Cohesion: 0.07
Nodes (35): Artifact, ArtifactDto, ArtifactRole, AcceptedSummary, AcceptedTranscript, OriginalAudio, OriginalInk, ArtifactSourceKind (+27 more)

### Community 41 - "Community 41"
Cohesion: 0.08
Nodes (42): FrontmatterStatus, Absent, Malformed, Parsed, MarkdownProjection, ProjectionLink, ProjectionLinkKind, Markdown (+34 more)

### Community 42 - "Community 42"
Cohesion: 0.08
Nodes (37): ActiveVaultIdentity, BINDING_PREFIX, concurrent_stores_converge_on_one_identity(), creates_private_identity_once_and_reloads_stable_ids(), FILE_NAME, invalid_schema_and_unknown_fields_fail_closed(), LOCK_FILE_NAME, MAX_RECORD_BYTES (+29 more)

### Community 43 - "Community 43"
Cohesion: 0.08
Nodes (45): anchor_matches(), append_prose_with_keywords(), append_rendered_inline_spans(), blend_colors(), build_inline_styled_job(), callout_korean_label(), ColumnAlign, Center (+37 more)

### Community 44 - "Community 44"
Cohesion: 0.08
Nodes (21): classifies_ready_uninitialized_and_review_required_purposes(), cross_checks_interrupted_operations_without_reading_secure_storage(), InterruptedKeyOperation, InterruptedOperationObservation, CommittedNeedsJournalRepair, PublishIncomplete, SecureStateUnknown, KeyLifecycleReviewItem (+13 more)

### Community 45 - "Community 45"
Cohesion: 0.13
Nodes (39): case_fold_path_key(), detects_case_folding_collisions_while_preserving_original_path(), enforces_portable_sync_paths_across_windows_and_macos(), is_windows_reserved_name(), LinkedMarkdownUpdate, define_sync_uuid!, SyncDomainError, InvalidContentHash (+31 more)

### Community 47 - "Community 47"
Cohesion: 0.17
Nodes (12): GalaxyOutboxEntry, GalaxySyncConflict, LocalNoteSearchHit, LocalVaultRepository, VaultNoteKind, INK, MARKDOWN, VaultNoteRecord (+4 more)

### Community 48 - "Community 48"
Cohesion: 0.08
Nodes (25): reader_parts(), reader_parts_with_offset(), DocumentSession, DRAFT_DEBOUNCE, DraftBackupState, Error, Idle, Pending (+17 more)

### Community 49 - "Community 49"
Cohesion: 0.08
Nodes (25): acquire_writer_lock(), BACKEND_BIN_ENV, ensure_private_dir(), generate_ephemeral_hex_key(), generates_distinct_64_char_lowercase_hex_keys(), LOCAL_OWNER_ACCOUNT, LocalCore, LocalCoreError (+17 more)

### Community 50 - "Community 50"
Cohesion: 0.07
Nodes (30): TrustedLocalProvisioningBootstrap, LocalSessionHandoffConfigurationError, InvalidHandoffTimeToLive, InvalidSessionTimeToLive, ZeroHandoffCapacity, ZeroSessionCapacity, OsNativeKeyLifecycleRuntime, DEFAULT_BLOCKING_LIMIT (+22 more)

### Community 51 - "Community 51"
Cohesion: 0.09
Nodes (28): configuration_and_capacity_are_bounded(), exchanges_once_and_authenticates_vault_bound_session(), expiration(), expired_handoff_and_revoked_session_fail_closed(), HANDOFF_DOMAIN, IssuedLocalSession, IssuedLocalSessionHandoff, local_session_handoff_pair() (+20 more)

### Community 52 - "Community 52"
Cohesion: 0.08
Nodes (37): apply_markdown_tool(), apply_tool_with_editor_state(), byte_to_char(), char_to_byte(), expanded_line_range(), find_toggle_button(), insert_block_snippet(), insert_code_block() (+29 more)

### Community 53 - "Community 53"
Cohesion: 0.08
Nodes (23): decode_png_rgba(), ensure_private_dir(), materializes_exact_bytes_and_decodes_valid_png(), MAX_DECODED_IMAGE_PIXELS, open_with_system_viewer(), TEMP_COUNTER, BackendServer, live_axum_end_to_end_reader_editor_create_save_conflict_and_restart_recovery() (+15 more)

### Community 54 - "Community 54"
Cohesion: 0.13
Nodes (35): request(), standalone_desktop_hydrates_101_plus_paginated_snapshot_preserves_concurrent_changes_and_resumes_after_interruption(), standalone_desktop_preserves_preexisting_local_note_on_first_connect_and_converges_after_restart(), standalone_desktop_two_way_sync_with_central_server_and_conflict_resolution(), ApplyChangesResponse, ChangesPage, classify_status(), connect_device() (+27 more)

### Community 55 - "Community 55"
Cohesion: 0.08
Nodes (22): LocalProvisioningTokenSource, BoundedBlockingError, Operation, TaskFailed, Unavailable, BoundedBlockingExecutor, limits_concurrent_blocking_operations(), maps_panics_without_exposing_payload() (+14 more)

### Community 56 - "Community 56"
Cohesion: 0.13
Nodes (39): contains_redaction_placeholder(), REDACTED_CREDENTIAL_PLACEHOLDER, CallToolResult, ToolAnnotations, ToolDefinition, call_tool(), CreateDirectoryArgs, CreateNoteArgs (+31 more)

### Community 57 - "Community 57"
Cohesion: 0.09
Nodes (23): does_not_return_non_matching_or_out_of_scope_rows(), evidence(), FakeCodec, FakeCodecError, MAX_SOURCE_SCAN, ObjectIndexRetrievalSource, ObjectIndexRetrievalSource<C>, rejects_ciphertext_swap_and_codec_failures() (+15 more)

### Community 58 - "Community 58"
Cohesion: 0.08
Nodes (31): LaunchOption, Demo, LocalVault, Picker, main(), parse_cli_args(), app_data_dir(), default_attachment_dir() (+23 more)

### Community 59 - "Community 59"
Cohesion: 0.06
Nodes (14): BLOB_ID, blob_ids_require_canonical_sha256_and_round_trip(), IdentityError, InvalidBlobId, InvalidMediaType, InvalidUuid, UuidV7Required, uuid_v7_id! (+6 more)

### Community 60 - "Community 60"
Cohesion: 0.08
Nodes (35): DirectoryLoadStatus, TreeDirectoryState, TreeLoadError, TreeLoadResult, TreeNode, TreeNodeKind, appendVisibleChildren(), buildVisibleTreeItems() (+27 more)

### Community 61 - "Community 61"
Cohesion: 0.13
Nodes (34): scan_inline_tags(), append_code_line_tokens(), append_inline_markdown_tokens(), append_plain(), callout_accent_color(), classify_code_identifier(), detect_frontmatter_end_line(), EDITOR_FONT_SIZE (+26 more)

### Community 62 - "Community 62"
Cohesion: 0.08
Nodes (26): fails_closed_for_missing_locked_and_wrong_length_keys(), FakeSecretReader, KEY_BYTES, map_keyring_error(), MAX_KEY_ID_CHARS, MAX_NAMESPACE_CHARS, NativeSecretReader, OsKeyringConfigError (+18 more)

### Community 63 - "Community 63"
Cohesion: 0.06
Nodes (23): accept_loop_stops_on_shutdown_and_removes_its_socket(), HANDOFF_FRAME_BYTES, HANDOFF_FRAME_VERSION, IPC_DIRECTORY_NAME, peer_policy_requires_exact_socket_owner_uid(), peer_uid_is_authorized(), PRIVATE_DIRECTORY_MODE, PRIVATE_SOCKET_MODE (+15 more)

### Community 64 - "Community 64"
Cohesion: 0.10
Nodes (18): GuardedOsSecretStoreError, creates_once_in_dedicated_service_and_loads_without_regeneration(), debug_does_not_expose_token_material_or_backend(), EntropyError, FailingGenerator, FakeBackend, FixedGenerator, generation_failure_does_not_write() (+10 more)

### Community 65 - "Community 65"
Cohesion: 0.09
Nodes (27): BrowserDraft, DocumentLoadError, DocumentLoadStatus, DocumentSaveError, DocumentSaveStatus, DraftBackupStatus, DraftRecoveryStatus, describeError() (+19 more)

### Community 66 - "Community 66"
Cohesion: 0.13
Nodes (21): AdminCreatedTokenResponse, AdminCreateTokenBody, AdminTokensResponse, AuditEventsResponse, AuditQuery, create_invite(), create_user_token(), CreateInviteBody (+13 more)

### Community 67 - "Community 67"
Cohesion: 0.11
Nodes (20): AuthenticatedSyncDevice, BLOB_UPLOAD_BODY_LIMIT, BlobQuery, ChangesQuery, DEFAULT_PAGE_LIMIT, DEVICE_ID_HEADER, get_blob(), get_changes() (+12 more)

### Community 68 - "Community 68"
Cohesion: 0.05
Nodes (38): accounts-url, remoteRef, secretKey, SecretStore bw-knowledgeos-store, ExternalSecret knowledgeos-postgres, apiVersion, kind, metadata (+30 more)

### Community 69 - "Community 69"
Cohesion: 0.12
Nodes (7): MainActivity, SamsungImportReport, SamsungNotesImporter, PdfAnnotationStore, LocalInkRepository, StoredMeta, LocalNoteState

### Community 70 - "Community 70"
Cohesion: 0.11
Nodes (25): TreeEntryResponse, TreeEntryType, Directory, File, CanonicalPath, DirectoryListing, TreeEntry, TreeEntryKind (+17 more)

### Community 71 - "Community 71"
Cohesion: 0.10
Nodes (27): api_token_digest(), API_TOKEN_DOMAIN, API_TOKEN_PREFIX, AuditEventRecord, CreatedInvite, CreateInviteRequest, ensure_remaining_active_admin(), ensure_token_within_owner_scope() (+19 more)

### Community 72 - "Community 72"
Cohesion: 0.12
Nodes (26): accepts_empty_and_exact_limit_files_but_rejects_larger_files(), accepts_the_default_five_mib_boundary(), computes_the_standard_sha256_digest(), enforce_size(), map_io_error(), markdown_path(), MarkdownReader, MarkdownReadError (+18 more)

### Community 73 - "Community 73"
Cohesion: 0.16
Nodes (15): GalaxySyncMeta, GalaxySyncOutcome, PortableVaultSyncEngine, ChangesFetchResult, Page, ResnapshotRequired, ChangesLoopResult, OpSubmitResult (+7 more)

### Community 74 - "Community 74"
Cohesion: 0.18
Nodes (21): apply_changes(), apply_snapshot(), ApplyChangesBody, ApplyChangesResponse, ApplySnapshotBody, ensure_local_sync_enabled(), ensure_path_in_scope(), local_status() (+13 more)

### Community 75 - "Community 75"
Cohesion: 0.11
Nodes (21): index_document(), IndexSyncError, Index, Path, Read, ScanIo, IndexSyncReport, is_searchable() (+13 more)

### Community 76 - "Community 76"
Cohesion: 0.08
Nodes (34): devDependencies, jiti@^2.6.1, jsdom@^28.1.0, npm-run-all2@^8.0.4, oxlint@~1.47.0, prettier@3.8.1, @tsconfig/node20@^20.1.6, @types/jsdom@^27.0.0 (+26 more)

### Community 77 - "Community 77"
Cohesion: 0.09
Nodes (15): creates_and_reads_vault_scoped_key_without_debug_secret(), exact_delete_is_verified_and_missing_retry_is_idempotent(), exact_probe_returns_only_presence_and_missing_state(), existing_key_is_never_passed_to_overwriting_backend(), FakeCredentialBackend, InMemoryCredentialBackend, is_native_keyring_supported(), KEY_BYTES (+7 more)

### Community 78 - "Community 78"
Cohesion: 0.13
Nodes (20): accept_draft(), AcceptDraftRequest, build_grounded_markdown(), CitationResponse, create_grounded_draft(), DEFAULT_CITATION_LIMIT, GroundedDraftRequest, GroundedDraftResponse (+12 more)

### Community 79 - "Community 79"
Cohesion: 0.08
Nodes (32): InkBrushDto, InkDocumentError, CountOverflow, DuplicateLayerId, DuplicateStrokeId, EmptySource, EmptyStroke, InvalidBrushSize (+24 more)

### Community 80 - "Community 80"
Cohesion: 0.11
Nodes (19): distinguishes_missing_file_and_unavailable_roots(), distinguishes_missing_read_targets_and_create_parents(), map_root_error(), path(), reject_symlink(), rejects_an_existing_create_target_symlink(), rejects_descendant_symlinks_to_inside_and_outside_the_vault(), rejects_intermediate_and_create_parent_symlinks() (+11 more)

### Community 81 - "Community 81"
Cohesion: 0.10
Nodes (15): HostedUserRecord, RegisterPendingRequest, RegisterWithInviteRequest, resolve_invite_display_and_scope(), resolve_user_patch(), ResolvedUserPatch, UpdateUserOutcome, UpdateUserRequest (+7 more)

### Community 82 - "Community 82"
Cohesion: 0.09
Nodes (24): PendingSocketCleanup, prepare_private_ipc_directory(), reject_existing_endpoint(), rejects_existing_endpoint_and_unsafe_directory(), remove_socket_if_unchanged(), SocketIdentity, UnixLocalSessionHandoffBindError, Bind (+16 more)

### Community 83 - "Community 83"
Cohesion: 0.08
Nodes (18): isRetryable(), resolveMarkdownLink(), AttachmentPreviewState, DisambiguationPrompt, DocumentPane(), activateResolvedLink(), handlePreviewClick(), openAttachmentPreview() (+10 more)

### Community 84 - "Community 84"
Cohesion: 0.10
Nodes (13): Account, AccountConfig, hosted_passwords_and_mcp_tokens_are_separate(), InvalidWebAccounts, PasswordAccount, validate_account(), WebAccounts, DEFAULT_INVITE_TTL_HOURS (+5 more)

### Community 85 - "Community 85"
Cohesion: 0.14
Nodes (17): ACCOUNT_FREE_FAILURE_BURST, account_only_bucket_blocks_distributed_ip_brute_force(), account_only_key(), BASE_LOCKOUT_SECS, bucket_key(), check_entry_blocked(), FAILURE_WINDOW, FailureState (+9 more)

### Community 86 - "Community 86"
Cohesion: 0.07
Nodes (29): APP_GID, APP_UID, build, cap_drop, environment, image, init, ports (+21 more)

### Community 87 - "Community 87"
Cohesion: 0.16
Nodes (14): get_object(), get_object_blob(), IDEMPOTENCY_KEY_HEADER, list_objects(), ObjectDetailResponse, ObjectListResponse, ObjectSummaryResponse, publish_ink() (+6 more)

### Community 88 - "Community 88"
Cohesion: 0.13
Nodes (12): SUPPORTED_KEY_PURPOSES, exact_confirmation_creates_matching_single_use_capability(), ExplicitKeyProvisioningApproval, KeyProvisioningAction, Provision, Rotate, KeyProvisioningRequest, normalization_typo_and_wrong_action_fail_closed() (+4 more)

### Community 89 - "Community 89"
Cohesion: 0.10
Nodes (17): account_role(), ACCOUNTS_POSTGRES_URL_ENV, bounded_pool_enforces_max_active_limit_and_releases_on_drop(), BoundedConnectionPool, BoundedConnectionPool<C>, configured_max_active_pg_connections(), connect(), DEFAULT_MAX_ACTIVE_PG_CONNECTIONS (+9 more)

### Community 90 - "Community 90"
Cohesion: 0.11
Nodes (17): AiDraftPanel(), DocumentPaneProps, Navigation(), NavigationMode, NavigationProps, useNavigationSearch(), ObjectsPanel(), documentUrl() (+9 more)

### Community 91 - "Community 91"
Cohesion: 0.10
Nodes (13): AttachmentBlob, DocumentBacklink, DocumentHeading, DocumentMetadata, extractErrorMessage(), Fetcher, HttpVaultOpsClient, MoveEntryResult (+5 more)

### Community 92 - "Community 92"
Cohesion: 0.13
Nodes (10): ActiveEditorTool, Eraser, Highlighter, Lasso, Pen, InkCanvasController, HistorySnapshot, InkPageState (+2 more)

### Community 93 - "Community 93"
Cohesion: 0.10
Nodes (19): DetectionMethod, ImportedMetadata, LocalClassifier, Rule, UserReported, FindingKind, ConfidentialContent, Credential (+11 more)

### Community 94 - "Community 94"
Cohesion: 0.12
Nodes (17): AiDraftPanelProps, notifyOtherTabs(), useWebSession(), login(), logout(), WebSession, fetchAuthConfig(), PlatformRole (+9 more)

### Community 95 - "Community 95"
Cohesion: 0.17
Nodes (16): create_directory(), CreateDirectoryRequest, CreateDirectoryResponse, list_trash(), move_entry(), MoveRequest, restore_trash(), RestoreTrashRequest (+8 more)

### Community 96 - "Community 96"
Cohesion: 0.16
Nodes (20): RFC-3339, TreeListing, Fetcher, HttpTreeClient, invalidResponse(), isDirectoryPath(), isRecord(), isTreeNodeKind() (+12 more)

### Community 97 - "Community 97"
Cohesion: 0.16
Nodes (18): SearchResponse, SearchResult, handleSearchKeyDown(), LoadStatus, SearchPanel(), SearchPanelProps, LoadStatus, Fetcher (+10 more)

### Community 98 - "Community 98"
Cohesion: 0.17
Nodes (9): OfflineSyncStore, applyChangesPage(), applySnapshot(), ensureRegisteredDevice(), flushPendingOutbox(), nowIso(), pullAllChanges(), reconcileRemoteMarkdown() (+1 more)

### Community 99 - "Community 99"
Cohesion: 0.11
Nodes (16): RetrievalCaller, Human, LocalAgent, RemoteAgent, ScheduledJob, InvalidEvidenceLimit, RetrievalRequest, RetrievalRequestDto (+8 more)

### Community 100 - "Community 100"
Cohesion: 0.17
Nodes (19): build_initialize_result(), CallToolParams, handle_message(), handle_tools_call(), InitializeParams, DEFAULT_PROTOCOL_VERSION, ERR_INTERNAL_ERROR, ERR_INVALID_PARAMS (+11 more)

### Community 101 - "Community 101"
Cohesion: 0.19
Nodes (16): MarkdownDocument, Fetcher, HttpMarkdownClient, httpMarkdownClient, invalidResponse(), isRecord(), isSha256Hash(), MarkdownClient (+8 more)

### Community 102 - "Community 102"
Cohesion: 0.09
Nodes (19): AppError, InsecureTrustedOrigin, InvalidLogFilter, InvalidMaxAttachmentBytes, InvalidMaxMarkdownBytes, InvalidSocketAddress, InvalidTrustedOrigin, InvalidWebAccounts (+11 more)

### Community 103 - "Community 103"
Cohesion: 0.19
Nodes (13): get_configured_origin(), loopback_request(), main(), patch_origin(), pause_active_timers(), record_timers(), restart_backend(), restore_timers() (+5 more)

### Community 104 - "Community 104"
Cohesion: 0.13
Nodes (11): BootstrapError, LocalProvisioningBootstrapReceipt, LocalProvisioningTokenBootstrap, RecordingBootstrap, redacts_platform_failure_and_rejects_zero_limit(), returns_only_vault_bound_non_secret_receipt(), TrustedLocalProvisioningBootstrap<B>, TrustedLocalProvisioningBootstrapConfigurationError (+3 more)

### Community 105 - "Community 105"
Cohesion: 0.15
Nodes (4): AesGcmDeviceTokenProtector, AndroidKeyStoreTokenProtector, DeviceTokenCipher, DeviceTokenProtector

### Community 106 - "Community 106"
Cohesion: 0.13
Nodes (14): bootstrap_local_auth(), BOOTSTRAP_LOCAL_AUTH_COMMAND, init_tracing(), init_tracing_stderr(), main(), MCP_STDIO_COMMAND, MCP_STDIO_FLAG, preserves_explicit_trusted_origin_when_ephemeral_port_binds() (+6 more)

### Community 107 - "Community 107"
Cohesion: 0.16
Nodes (13): ALLOW_INSECURE_LOOPBACK_ENV, build_tls_connector(), connect_accounts_postgres(), connect_object_postgres(), CONNECT_TIMEOUT, connect_tls_required(), is_loopback_only_pg(), loopback_detection_accepts_only_local_hosts() (+5 more)

### Community 108 - "Community 108"
Cohesion: 0.16
Nodes (3): IndexedDbOfflineSyncStore, isQuotaExceededError(), OfflineStorageQuotaError

### Community 109 - "Community 109"
Cohesion: 0.17
Nodes (10): accepts_only_exact_lowercase_32_byte_hex(), AuthenticatedLocalSession, decode_secret(), enforce_trusted_origin(), exchange_handoff(), extracts_one_exact_session_cookie_and_rejects_duplicates(), HandoffExchangeRequest, MAX_EXCHANGE_BODY_BYTES (+2 more)

### Community 110 - "Community 110"
Cohesion: 0.14
Nodes (13): PolicyAction, Allow, Deny, Mask, RequireApproval, PolicyDecision, PolicyDecisionDto, PolicyDestination (+5 more)

### Community 111 - "Community 111"
Cohesion: 0.15
Nodes (9): CATALOG_DB_FILE, extract_raw_summary_row(), INIT_SCHEMA_SQL, parse_summary_row(), RawSummaryRow, reject_symlink_database(), restrict_database_permissions(), SqliteObjectCatalog (+1 more)

### Community 112 - "Community 112"
Cohesion: 0.11
Nodes (7): AttachmentData, AttachmentPreview, AttachmentViewerAction, render_attachment_preview(), Workspace, Workspace, AttachmentCache

### Community 113 - "Community 113"
Cohesion: 0.13
Nodes (13): BoundedLine, Eof, Line, TooLarge, max_stdio_line_bytes(), read_bounded_line_async(), read_bounded_line_sync(), run_stdio() (+5 more)

### Community 114 - "Community 114"
Cohesion: 0.17
Nodes (12): token_digest(), editor(), expired_sessions_are_neither_resolved_nor_counted_toward_capacity(), MAX_SESSIONS, replacing_current_session_at_capacity_does_not_revoke_other_sessions(), Session, SESSION_TTL, SessionError (+4 more)

### Community 115 - "Community 115"
Cohesion: 0.11
Nodes (20): apiVersion, data, kind, metadata, apiVersion, data, kind, metadata (+12 more)

### Community 116 - "Community 116"
Cohesion: 0.12
Nodes (20): PersistentVolumeClaim knowledgeos-rehearsal-vault, PersistentVolumeClaim knowledgeos-rehearsal-state, app.kubernetes.io/component, app.kubernetes.io/name, labels, name, namespace, apiVersion (+12 more)

### Community 118 - "Community 118"
Cohesion: 0.10
Nodes (20): compilerOptions, composite, isolatedModules, jsx, jsxImportSource, lib, module, moduleDetection (+12 more)

### Community 119 - "Community 119"
Cohesion: 0.18
Nodes (6): App, LoginTab, LocalVault, Server, App, Worker

### Community 120 - "Community 120"
Cohesion: 0.26
Nodes (18): ContentTrustSummary, credential_frontmatter_masks_full_body_and_snippet(), extract_frontmatter_block(), FrontmatterFlags, govern_document_title(), govern_markdown_content(), govern_search_hit(), govern_search_snippet() (+10 more)

### Community 121 - "Community 121"
Cohesion: 0.13
Nodes (12): ObjectsPanelProps, HttpObjectClient, InkBrushV1, InkCanvasV1, InkDocumentView, InkLayerV1, InkSampleV1, InkStrokeV1 (+4 more)

### Community 122 - "Community 122"
Cohesion: 0.16
Nodes (18): DocumentMetadata, Heading, LinkStatus, Ambiguous, Resolved, Unresolved, ResolvedLink, has_attachment_ext() (+10 more)

### Community 123 - "Community 123"
Cohesion: 0.14
Nodes (11): dummy_hosted_password_hash(), hash_hosted_password(), verify_hosted_password(), CURRENT_KDF_VERSION, dummy_hash(), hash_password(), is_valid_new_password(), MAX_PASSWORD_BYTES (+3 more)

### Community 124 - "Community 124"
Cohesion: 0.18
Nodes (5): ErrorBody, ErrorEnvelope, HeadingResponse, MetadataResponse, read_metadata()

### Community 125 - "Community 125"
Cohesion: 0.12
Nodes (16): INK_DOCUMENT_MEDIA_TYPE, INK_DOCUMENT_SCHEMA_VERSION, is_namespaced_extension(), MAX_BRUSH_SIZE_UM, MAX_CANVAS_DIMENSION_UM, MAX_CANVAS_OVERSCAN_UM, MAX_EXTENSION_FIELDS, MAX_INK_DOCUMENT_BYTES (+8 more)

### Community 126 - "Community 126"
Cohesion: 0.12
Nodes (16): dependencies, codemirror@^6.0.2, @codemirror/lang-markdown@^6.5.1, dompurify@^3.5.1, markdown-it@^14.3.4, react@^19.0.0, react-dom@^19.0.0, react-router@^7.0.0 (+8 more)

### Community 127 - "Community 127"
Cohesion: 0.17
Nodes (7): NativeProvisioningRuntime<S, G>, NativeProvisioningRuntimeError, Authentication, Challenge, ChallengeConfiguration, SessionVaultMismatch, TokenLoad

### Community 128 - "Community 128"
Cohesion: 0.23
Nodes (8): DEFAULT_SEARCH_LIMIT, MAX_SEARCH_LIMIT, MAX_SEARCH_QUERY_BYTES, RawSearchQuery, search(), SearchResponse, SearchResultResponse, validate_query()

### Community 129 - "Community 129"
Cohesion: 0.17
Nodes (4): InkCanvas, InkCanvasDto, InkDocument, InkDocumentDto

### Community 130 - "Community 130"
Cohesion: 0.12
Nodes (16): scripts, build, build-only, dev, format, format:check, generate:pwa-assets, lint (+8 more)

### Community 131 - "Community 131"
Cohesion: 0.18
Nodes (14): BUILTIN_TYPES, calloutLabel(), classifyToken(), CODE_KEYWORDS, enhanceRenderedHtml(), extractFrontmatter(), highlightCodeLine(), LITERAL_ATOMS (+6 more)

### Community 132 - "Community 132"
Cohesion: 0.25
Nodes (11): accepts_a_positive_custom_markdown_limit(), is_loopback_http_origin(), non_loopback_bind_requires_https_origin(), parse_max_attachment_bytes(), parse_max_markdown_bytes(), rejects_zero_and_non_numeric_markdown_limits(), trusted_origin_requires_exact_http_or_https_origin_without_path(), uses_five_mib_as_the_default_markdown_limit() (+3 more)

### Community 133 - "Community 133"
Cohesion: 0.30
Nodes (8): ACCOUNT_HEADER, authenticate_bearer(), forbidden_origin_response(), handle_delete(), handle_get(), handle_post(), unauthorized_response(), validate_optional_origin()

### Community 134 - "Community 134"
Cohesion: 0.32
Nodes (13): archive_app_state(), detect_conflicts(), ensure_target_layout(), main(), preserve_conflicting_sources(), require_source(), run_dry_run(), run_execute() (+5 more)

### Community 135 - "Community 135"
Cohesion: 0.19
Nodes (5): InkBrush, InkStroke, InkTool, Highlighter, Pen

### Community 137 - "Community 137"
Cohesion: 0.15
Nodes (13): env, envFrom, image, imagePullPolicy, livenessProbe, name, ports, readinessProbe (+5 more)

### Community 138 - "Community 138"
Cohesion: 0.22
Nodes (10): browserOfflineStores, buildSnippet(), extractMarkdownTitle(), LocalSearchHit, OfflineConflictRecord, OfflineDocumentRecord, OfflineOutboxRecord, OfflineSyncMeta (+2 more)

### Community 139 - "Community 139"
Cohesion: 0.29
Nodes (4): list_tree(), RFC3339_MILLISECONDS, TreeQuery, TreeResponse

### Community 140 - "Community 140"
Cohesion: 0.17
Nodes (12): KeyProvisioningApprovalError, ConfirmationMismatch, KeyProvisioningChallengeError, Authentication, CapacityReached, ChallengeExpired, ChallengeUnavailable, Confirmation (+4 more)

### Community 141 - "Community 141"
Cohesion: 0.17
Nodes (11): apiVersion, images, name, newTag, kind, patches, patch, target (+3 more)

### Community 142 - "Community 142"
Cohesion: 0.30
Nodes (10): PwaSyncOutcome, ChangesPageDto, ChangesResult, OperationSubmitResult, RegisterDeviceDto, SnapshotPageDto, SyncChangeEventDto, SyncConflictErrorDetails (+2 more)

### Community 143 - "Community 143"
Cohesion: 0.18
Nodes (11): kubernetes.io/hostname, automountServiceAccountToken, enableServiceLinks, nodeSelector, terminationGracePeriodSeconds, volumes, spec, emptyDir (+3 more)

### Community 144 - "Community 144"
Cohesion: 0.18
Nodes (10): Service knowledgeos-frontend, name, port, protocol, targetPort, apiVersion, kind, spec (+2 more)

### Community 145 - "Community 145"
Cohesion: 0.18
Nodes (11): image, imagePullPolicy, livenessProbe, name, ports, readinessProbe, resources, securityContext (+3 more)

### Community 146 - "Community 146"
Cohesion: 0.18
Nodes (10): eslint@^9.39.2, eslint-config-prettier@^10.1.8, eslint-plugin-oxlint@~1.46.0, typescript-eslint@^8.76.0, @vitest/eslint-plugin@^1.6.9, eslint, eslint-config-prettier, eslint-plugin-oxlint (+2 more)

### Community 148 - "Community 148"
Cohesion: 0.24
Nodes (3): CreateApiTokenRequest, CreatedApiToken, API_TOKEN_SELECT_COLS

### Community 149 - "Community 149"
Cohesion: 0.38
Nodes (3): KnowledgeOsSyncClient, PublishedInkReceipt, SyncEndpointConfig

### Community 150 - "Community 150"
Cohesion: 0.24
Nodes (9): defaults_to_server_and_accepts_bootstrap_and_mcp_stdio_commands(), parse_mcp_stdio_args(), parse_role(), parse_run_mode(), RunMode, BootstrapLocalAuth, McpStdio, Serve (+1 more)

### Community 151 - "Community 151"
Cohesion: 0.20
Nodes (10): kubernetes.io/hostname, automountServiceAccountToken, enableServiceLinks, nodeSelector, terminationGracePeriodSeconds, volumes, spec, configMap (+2 more)

### Community 152 - "Community 152"
Cohesion: 0.20
Nodes (9): compilerOptions, module, moduleResolution, noEmit, tsBuildInfoFile, types, extends, include (+1 more)

### Community 153 - "Community 153"
Cohesion: 0.28
Nodes (4): ProvisioningChallengeGenerator, UnixLocalSessionHandoffServer, generates_nonzero_distinct_challenge_ids(), OsRandomChallengeGenerator

### Community 155 - "Community 155"
Cohesion: 0.28
Nodes (6): bootstrap-rehearsal-accounts.sh script, ORIG_ACTIVE, ORIG_ENABLED, pause_active_timers(), record_timers(), deploy-and-verify-rehearsal.sh script

### Community 156 - "Community 156"
Cohesion: 0.31
Nodes (7): OfflineSyncPanel(), handleResolve(), handleSaveOfflineEdit(), handleSync(), generateOperationId(), runPwaSyncCycle(), saveOfflineDocumentEdit()

### Community 157 - "Community 157"
Cohesion: 0.36
Nodes (3): KeyMaterialGenerator, generates_nonzero_distinct_zeroizing_keys(), OsRandomKeyGenerator

### Community 158 - "Community 158"
Cohesion: 0.32
Nodes (8): metadata, app.kubernetes.io/component, app.kubernetes.io/name, monitoring.pinkpg.hs/exclude, labels, name, namespace, metadata

### Community 159 - "Community 159"
Cohesion: 0.25
Nodes (8): type, fsGroup, fsGroupChangePolicy, runAsGroup, runAsNonRoot, runAsUser, seccompProfile, securityContext

### Community 160 - "Community 160"
Cohesion: 0.25
Nodes (8): apiVersion, kind, spec, Deployment knowledgeos-frontend, replicas, revisionHistoryLimit, template, metadata

### Community 161 - "Community 161"
Cohesion: 0.32
Nodes (8): metadata, app.kubernetes.io/component, app.kubernetes.io/name, monitoring.pinkpg.hs/exclude, labels, name, namespace, metadata

### Community 162 - "Community 162"
Cohesion: 0.25
Nodes (6): vite@^7.3.8, vite-plugin-pwa@^1.3.0, @vitejs/plugin-react@^5.0.0, vite, vite-plugin-pwa, @vitejs/plugin-react

### Community 164 - "Community 164"
Cohesion: 0.33
Nodes (4): InkClock, CaptureMonotonic, InkTimeline, InkTimelineDto

### Community 166 - "Community 166"
Cohesion: 0.29
Nodes (6): apiVersion, kind, Service knowledgeos-backend, Deployment knowledgeos-backend, apiVersion, kind

### Community 167 - "Community 167"
Cohesion: 0.29
Nodes (7): spec, replicas, revisionHistoryLimit, strategy, template, type, metadata

### Community 168 - "Community 168"
Cohesion: 0.29
Nodes (7): command, image, imagePullPolicy, name, securityContext, volumeMounts, initContainers

### Community 169 - "Community 169"
Cohesion: 0.29
Nodes (7): name, port, protocol, targetPort, spec, ports, type

### Community 170 - "Community 170"
Cohesion: 0.29
Nodes (6): categories, correctness, env, browser, plugins, $schema

### Community 172 - "Community 172"
Cohesion: 0.33
Nodes (6): app.kubernetes.io/component, app.kubernetes.io/name, app.kubernetes.io/component, app.kubernetes.io/name, matchLabels, selector

### Community 173 - "Community 173"
Cohesion: 0.33
Nodes (6): app.kubernetes.io/component, app.kubernetes.io/name, app.kubernetes.io/component, app.kubernetes.io/name, matchLabels, selector

### Community 174 - "Community 174"
Cohesion: 0.33
Nodes (6): type, runAsGroup, runAsNonRoot, runAsUser, seccompProfile, securityContext

### Community 175 - "Community 175"
Cohesion: 0.40
Nodes (4): apiVersion, kind, namespace, resources

### Community 176 - "Community 176"
Cohesion: 0.40
Nodes (4): printWidth, $schema, semi, singleQuote

### Community 177 - "Community 177"
Cohesion: 0.40
Nodes (3): iconSizes, manifest, requiredFiles

### Community 178 - "Community 178"
Cohesion: 0.50
Nodes (4): SampleTimeReversed, InkLayerDto, InkStrokeDto, validate_samples()

### Community 179 - "Community 179"
Cohesion: 0.50
Nodes (4): overrides, glob, minimatch, sharp

## Knowledge Gaps
- **750 isolated node(s):** `Reader`, `Editor`, `Directory`, `File`, `Markdown` (+745 more)
  These have ≤1 connection - possible missing edges. (Counts symbols only; 1792 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **41 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Error` connect `Community 35` to `Community 0`, `Community 1`, `Community 4`, `Community 5`, `Community 6`, `Community 7`, `Community 8`, `Community 9`, `Community 11`, `Community 12`, `Community 13`, `Community 14`, `Community 17`, `Community 18`, `Community 19`, `Community 20`, `Community 21`, `Community 22`, `Community 26`, `Community 27`, `Community 28`, `Community 30`, `Community 34`, `Community 36`, `Community 38`, `Community 42`, `Community 45`, `Community 48`, `Community 50`, `Community 51`, `Community 53`, `Community 54`, `Community 55`, `Community 57`, `Community 59`, `Community 62`, `Community 63`, `Community 64`, `Community 70`, `Community 71`, `Community 72`, `Community 75`, `Community 77`, `Community 80`, `Community 84`, `Community 88`, `Community 102`, `Community 104`, `Community 107`, `Community 114`, `Community 125`, `Community 153`, `Community 157`?**
  _High betweenness centrality (0.181) - this node is a cross-community bridge._
- **What connects `Reader`, `Editor`, `Directory` to the rest of the system?**
  _750 weakly-connected nodes found - possible missing edges._
- **Should `Community 0` be split into smaller, more focused modules?**
  _Cohesion score 0.057547956630525435 - nodes in this community are weakly interconnected._
- **Why does `name` connect `Community 20` to `Community 36`, `Community 76`?**
  _High betweenness centrality (0.162) - this node is a cross-community bridge._
- **Should `Community 1` be split into smaller, more focused modules?**
  _Cohesion score 0.05006662859318484 - nodes in this community are weakly interconnected._
- **Why does `react` connect `Community 97` to `Community 16`, `Community 60`, `Community 65`, `Community 76`, `Community 83`, `Community 90`, `Community 94`, `Community 121`, `Community 126`, `Community 138`?**
  _High betweenness centrality (0.133) - this node is a cross-community bridge._
- **Should `Community 2` be split into smaller, more focused modules?**
  _Cohesion score 0.044956140350877194 - nodes in this community are weakly interconnected._