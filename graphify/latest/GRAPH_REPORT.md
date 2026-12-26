# Graph Report - KnowledgeOS  (2026-12-26)

## Corpus Check
- 202 files · ~177,069 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 3240 nodes · 5309 edges · 115 communities detected
- Extraction: 60% EXTRACTED · 40% INFERRED · 0% AMBIGUOUS · INFERRED: 2099 edges (avg confidence: 0.5)
- Token cost: 0 input · 0 output

## God Nodes (most connected - your core abstractions)
1. `ApiError` - 60 edges
2. `Workspace.tsx` - 26 edges
3. `Api` - 25 edges
4. `PgAuthStore` - 23 edges
5. `InkCanvasController` - 22 edges
6. `LocalVaultRepository` - 22 edges
7. `main.tsx` - 19 edges
8. `IndexedDbOfflineSyncStore` - 19 edges
9. `InMemoryOfflineSyncStore` - 19 edges
10. `SearchIndex` - 17 edges

## Surprising Connections (you probably didn't know these)
- `main()` --calls--> `parse_launch_option()`  [INFERRED]
  /data/Ai-Workspace/KnowledgeOS/backend/src/main.rs → /data/Ai-Workspace/KnowledgeOS/apps/desktop/src/main.rs

## Communities

### Community 0 - "Community 0"
Cohesion: 0.02
Nodes (72): account_role(), activate_pointer_in_transaction(), App, AuthenticatedDevice, bounded_pool_enforces_max_active_limit_and_releases_on_drop(), BoundedConnectionPool, BoundedConnectionPool<C>, CachedVaultFileStat (+64 more)

### Community 1 - "Community 1"
Cohesion: 0.02
Nodes (68): HttpAiDraftClient, AiDraftPanel.tsx, isCanonicalRelativePath(), isMarkdownPath(), FileTreePanel.tsx, Navigation.tsx, HttpObjectClient, ObjectsPanel.tsx (+60 more)

### Community 2 - "Community 2"
Cohesion: 0.02
Nodes (64): Account, AccountConfig, hosted_passwords_and_mcp_tokens_are_separate(), InvalidWebAccounts, PasswordAccount, validate_account(), WebAccounts, BoundedBlockingError (+56 more)

### Community 3 - "Community 3"
Cohesion: 0.04
Nodes (54): Api, AttachmentData, Backlink, classify_http_error(), CreateDirectoryRequest, CreateDirectoryResponse, CreateFile, Credentials (+46 more)

### Community 4 - "Community 4"
Cohesion: 0.03
Nodes (50): insert_outbox_tx(), LocalEntityRow, PendingJournalRow, replace_outbox_entry_tx(), ApplyChangesResponse, AuthenticatedSyncDevice, BlobQuery, ChangesPage (+42 more)

### Community 5 - "Community 5"
Cohesion: 0.03
Nodes (26): ByteSpan, ByteSpanDto, Confidence, default_policy_engine_blocks_credentials_and_requires_external_approval(), DefaultPolicyEngine, DetectionMethod, finding_round_trips_and_preserves_location(), FindingKind (+18 more)

### Community 6 - "Community 6"
Cohesion: 0.04
Nodes (29): KeyMetadataStore, load_incomplete_operations(), load_operations(), load_recent_terminal_operations(), required_incomplete_operation(), accepts_nested_unicode_and_spaces(), accepts_underscore_system_directories(), attachment_path_accepts_images_and_pdf_and_rejects_other_extensions() (+21 more)

### Community 7 - "Community 7"
Cohesion: 0.05
Nodes (30): accepted_ai_artifact_requires_derivation(), Artifact, ArtifactDto, ArtifactRole, ArtifactSourceKind, BlobDescriptor, duplicate_artifact_ids_and_tags_are_rejected(), empty_audio_invalid_text_and_time_regression_are_rejected() (+22 more)

### Community 8 - "Community 8"
Cohesion: 0.05
Nodes (31): MarkdownDocument, DocumentPane.tsx, getBrowserDraftRepository(), IndexedDbDraftRepository, isRecord(), isSha256Hash(), parseStoredDraft(), accepts_empty_and_exact_limit_files_but_rejects_larger_files() (+23 more)

### Community 9 - "Community 9"
Cohesion: 0.05
Nodes (48): action_name(), ActiveKeyStatusResponse, execute_challenge(), ExecuteProvisioningChallengeRequest, ExecuteProvisioningChallengeResponse, exposes_only_observation_appropriate_reconciliation_actions(), InterruptedOperationResponse, is_challenge_id() (+40 more)

### Community 10 - "Community 10"
Cohesion: 0.08
Nodes (1): ApiError

### Community 11 - "Community 11"
Cohesion: 0.09
Nodes (40): classify_existing_target(), concurrent_same_object_id_allows_exactly_one_publish(), concurrent_updates_with_one_base_hash_allow_one_success(), create_manifest_temporary(), create_verifies_blob_then_atomically_publishes_manifest(), duplicate_object_id_is_a_conflict_and_never_replaces_manifest(), enforce_base_hash(), enforce_manifest_size() (+32 more)

### Community 12 - "Community 12"
Cohesion: 0.05
Nodes (18): classifies_ready_uninitialized_and_review_required_purposes(), cross_checks_interrupted_operations_without_reading_secure_storage(), InterruptedKeyOperation, InterruptedOperationObservation, KeyLifecycleReviewItem, KeyLifecycleReviewReason, KeyLifecycleStatus, KeyLifecycleStatusRepository (+10 more)

### Community 13 - "Community 13"
Cohesion: 0.04
Nodes (25): InkBrush, InkBrushDto, InkCanvas, InkCanvasDto, InkClock, InkDocument, InkDocumentDto, InkDocumentError (+17 more)

### Community 14 - "Community 14"
Cohesion: 0.06
Nodes (27): blob_ids_require_canonical_sha256_and_round_trip(), BlobId, IdentityError, media_type_is_parsed_and_canonicalized(), MediaType, uuid_ids_serialize_as_canonical_strings(), ActiveVaultIdentity, concurrent_stores_converge_on_one_identity() (+19 more)

### Community 15 - "Community 15"
Cohesion: 0.08
Nodes (27): approval(), approval_action_mismatch_is_rejected_before_key_generation_or_storage(), FakeSecureStore, FakeSecureStoreError, FaultRepository, FaultRepositoryError, FixedGenerator, KeyLifecycleRepository (+19 more)

### Community 16 - "Community 16"
Cohesion: 0.07
Nodes (28): abandon_records_present_or_missing_without_creating_metadata(), approval_is_bound_to_exact_vault_and_key(), approved_orphan_cleanup_is_audited_and_clears_required_status(), committed_provision(), committed_rotation_moves_previous_key_to_retiring_atomically(), CommittedOperationRepair, ExactSecureKeyDelete, ExactSecureKeyProbe (+20 more)

### Community 17 - "Community 17"
Cohesion: 0.07
Nodes (24): creates_and_reads_vault_scoped_key_without_debug_secret(), CredentialBackend, exact_delete_is_verified_and_missing_retry_is_idempotent(), exact_probe_returns_only_presence_and_missing_state(), existing_key_is_never_passed_to_overwriting_backend(), FakeCredentialBackend, GuardedOsKeyringStore, GuardedOsKeyringStoreError (+16 more)

### Community 18 - "Community 18"
Cohesion: 0.05
Nodes (19): context_requires_evidence_and_unique_ids(), ContextPack, ContextPackDto, evidence(), EvidenceKind, EvidenceLocation, EvidenceLocationDto, EvidenceRef (+11 more)

### Community 19 - "Community 19"
Cohesion: 0.06
Nodes (32): authenticate_bearer(), forbidden_origin_response(), handle_post(), unauthorized_response(), validate_optional_origin(), AuthenticatedLocalSession, decode_secret(), enforce_trusted_origin() (+24 more)

### Community 20 - "Community 20"
Cohesion: 0.06
Nodes (26): ConflictResolution, JournalRecoveryReport, main.tsx, bootstrap_local_auth(), init_tracing(), init_tracing_stderr(), LaunchOption, main() (+18 more)

### Community 21 - "Community 21"
Cohesion: 0.09
Nodes (29): corrupted_schema_is_replaced_and_concurrent_upserts_are_serialized(), database_paths(), delete_and_rebuild_are_projection_only_operations(), entry(), entry_from_row(), identity_conflict_never_reassigns_evidence(), initialize_database(), ObjectIndex (+21 more)

### Community 22 - "Community 22"
Cohesion: 0.06
Nodes (9): buildOfflineNamespace(), buildSnippet(), extractMarkdownTitle(), getBrowserOfflineSyncStore(), IndexedDbOfflineSyncStore, InMemoryOfflineSyncStore, OfflineStorageQuotaError, purgeBrowserOfflineSyncStore() (+1 more)

### Community 23 - "Community 23"
Cohesion: 0.09
Nodes (30): count_term(), create_schema(), create_schema_in_transaction(), database_paths(), delete_in_transaction(), format_timestamp(), IndexDocument, indexed_documents() (+22 more)

### Community 24 - "Community 24"
Cohesion: 0.05
Nodes (23): parse_summary_row(), reject_symlink_database(), restrict_database_permissions(), SqliteObjectCatalog, SqliteObjectStorage, CatalogObjectStorage, CatalogObjectStorage<C>, compute_request_digest() (+15 more)

### Community 25 - "Community 25"
Cohesion: 0.07
Nodes (38): CallToolResult, JsonRpcError, JsonRpcRequest, JsonRpcResponse, TextContent, ToolAnnotations, ToolDefinition, call_tool() (+30 more)

### Community 26 - "Community 26"
Cohesion: 0.1
Nodes (24): AuthenticatedLocalProvisioningRequest, authentication_digest(), authentication_is_required_for_issue_and_consume(), capacity_and_identifier_collisions_fail_closed(), ChallengeState, constant_time_eq(), debug_output_redacts_authentication_material(), expired_challenge_is_consumed_and_old_entries_release_capacity() (+16 more)

### Community 27 - "Community 27"
Cohesion: 0.08
Nodes (20): AuthenticatedLocalSession, configuration_and_capacity_are_bounded(), exchanges_once_and_authenticates_vault_bound_session(), expiration(), expired_handoff_and_revoked_session_fail_closed(), IssuedLocalSession, IssuedLocalSessionHandoff, local_session_handoff_pair() (+12 more)

### Community 28 - "Community 28"
Cohesion: 0.08
Nodes (12): approval(), CompletedNativeKeyOperation, executes_single_use_provision_and_rotation_on_bounded_worker(), FixedGenerator, MemorySecureStore, NativeKeyLifecycleRuntime, NativeKeyLifecycleRuntime<R, S, G>, NativeKeyLifecycleRuntimeError (+4 more)

### Community 29 - "Community 29"
Cohesion: 0.11
Nodes (34): Backlink, DocumentHeading, DocumentMetadata, extract_headings(), extract_links(), extract_wiki_links(), ExtractedLink, file_name() (+26 more)

### Community 30 - "Community 30"
Cohesion: 0.08
Nodes (13): active_pointer_rejects_unpublished_key_and_zero_generation(), ActiveKeyPointer, ActiveKeyPointerDto, invalid_state_transitions_and_timestamp_regression_are_rejected(), KeyLifecycleError, KeyMetadata, KeyMetadataDto, KeyPurpose (+5 more)

### Community 31 - "Community 31"
Cohesion: 0.11
Nodes (24): AttachmentPayload, AttachmentReader, AttachmentReadError, enforce_size(), map_io_error(), metadata_changed(), ReadAttemptError, reads_exact_binary_bytes_and_sha256_for_png_and_pdf() (+16 more)

### Community 32 - "Community 32"
Cohesion: 0.11
Nodes (21): PwaNotice.tsx, Workspace.tsx, demo_png_bytes(), DemoAttachment, DemoNote, DemoToken, DemoVault, extract_demo_tokens() (+13 more)

### Community 33 - "Community 33"
Cohesion: 0.06
Nodes (14): AdminCreatedTokenResponse, AdminCreateTokenBody, AdminTokensResponse, apply_user_update_side_effects(), AuditEventsResponse, AuditQuery, CreateInviteBody, CreateInviteResponse (+6 more)

### Community 34 - "Community 34"
Cohesion: 0.14
Nodes (25): assemble_context(), candidate_rejects_unattached_finding_and_nul_mask(), confidential(), credential(), credential_remote_context_is_denied_and_scope_is_rechecked(), evidence(), GovernedRetrievalService, GovernedRetrievalService<S> (+17 more)

### Community 35 - "Community 35"
Cohesion: 0.13
Nodes (21): BlobStore, BlobStoreError, BlobWriteDisposition, concurrent_same_content_has_one_publish_and_valid_deduplication(), corrupted_existing_target_is_never_overwritten(), digest_reader(), duplicate_content_reuses_verified_immutable_blob(), ensure_directory() (+13 more)

### Community 36 - "Community 36"
Cohesion: 0.13
Nodes (31): accepts_empty_and_crlf_frontmatter(), append_unique(), deduplicates_links_and_ignores_code_block_references(), document(), extract_frontmatter_tags(), extract_inline_tags(), extract_source_metadata(), extract_wiki_links() (+23 more)

### Community 37 - "Community 37"
Cohesion: 0.12
Nodes (17): accept_loop_stops_on_shutdown_and_removes_its_socket(), peer_uid_is_authorized(), PendingSocketCleanup, prepare_private_ipc_directory(), reject_existing_endpoint(), rejects_existing_endpoint_and_unsafe_directory(), remove_socket_if_unchanged(), same_uid_receives_one_binary_handoff_and_socket_is_private() (+9 more)

### Community 38 - "Community 38"
Cohesion: 0.1
Nodes (13): AdminApiError, fetchInvitePreview(), HttpAdminClient, HttpApiTokenClient, parseError(), submitRegistration(), AdminPanel.tsx, approveUser() (+5 more)

### Community 39 - "Community 39"
Cohesion: 0.07
Nodes (9): LocalVaultRepository.kt, GalaxyOutboxEntry, GalaxySyncConflict, GalaxySyncMeta, LocalNoteSearchHit, LocalVaultRepository, VaultNoteKind, VaultNoteRecord (+1 more)

### Community 40 - "Community 40"
Cohesion: 0.15
Nodes (13): concurrent_requests_share_one_lazy_token_load(), FixedTokenSource, lazily_loads_once_and_completes_one_time_challenge_flow(), NativeProvisioningRuntime, NativeProvisioningRuntime<S, G>, NativeProvisioningRuntimeConfigurationError, NativeProvisioningRuntimeError, rejects_invalid_runtime_limits() (+5 more)

### Community 41 - "Community 41"
Cohesion: 0.11
Nodes (13): AppConfig, is_loopback_http_origin(), parse_max_attachment_bytes(), parse_max_markdown_bytes(), valid_optional_port(), validate_trusted_origin(), validate_trusted_origin_for_bind(), build_tls_connector() (+5 more)

### Community 42 - "Community 42"
Cohesion: 0.18
Nodes (18): accepts_empty_and_exact_limit_but_rejects_larger_content(), allows_only_one_concurrent_create_for_the_same_path(), concurrent_updates_with_one_base_hash_allow_only_one_success(), content_hash(), creates_utf8_markdown_and_returns_metadata(), enforce_base_hash(), map_create_error(), markdown_path() (+10 more)

### Community 43 - "Community 43"
Cohesion: 0.08
Nodes (5): InkCanvasController.kt, ActiveEditorTool, HistorySnapshot, InkCanvasController, InkPageState

### Community 44 - "Community 44"
Cohesion: 0.15
Nodes (18): aead_codec(), AeadCodecConfigError, AeadCodecError, AeadPayloadCodec, AeadPayloadCodec<K>, associated_data(), authenticates_ciphertext_and_row_metadata(), decoded_payload() (+10 more)

### Community 45 - "Community 45"
Cohesion: 0.08
Nodes (13): PortableVaultSyncEngine.kt, Accepted, ChangesFetchResult, Conflict, GalaxySyncOutcome, OpSubmitResult, Page, PortableVaultSyncEngine (+5 more)

### Community 46 - "Community 46"
Cohesion: 0.13
Nodes (12): acquire_writer_lock(), ensure_private_dir(), generate_ephemeral_hex_key(), generates_distinct_64_char_lowercase_hex_keys(), LocalCore, LocalCoreError, parse_started_address(), prepare_vault_dir() (+4 more)

### Community 47 - "Community 47"
Cohesion: 0.14
Nodes (11): creates_once_in_dedicated_service_and_loads_without_regeneration(), debug_does_not_expose_token_material_or_backend(), EntropyError, FailingGenerator, FakeBackend, FixedGenerator, generation_failure_does_not_write(), LocalProvisioningTokenStore (+3 more)

### Community 48 - "Community 48"
Cohesion: 0.17
Nodes (15): does_not_return_non_matching_or_out_of_scope_rows(), evidence(), FakeCodec, FakeCodecError, ObjectIndexRetrievalSource, ObjectIndexRetrievalSource<C>, rejects_ciphertext_swap_and_codec_failures(), request() (+7 more)

### Community 49 - "Community 49"
Cohesion: 0.17
Nodes (12): fails_closed_for_missing_locked_and_wrong_length_keys(), FakeSecretReader, map_keyring_error(), maps_native_errors_without_exposing_platform_details(), NativeSecretReader, OsKeyringConfigError, OsKeyringProvider, OsKeyringProviderError (+4 more)

### Community 50 - "Community 50"
Cohesion: 0.15
Nodes (18): app_data_dir(), default_attachment_dir(), default_draft_dir(), default_standalone_vault_dir(), env_dir(), format_shortcut(), install_korean_fallback_font(), is_windows_reserved_device_name() (+10 more)

### Community 51 - "Community 51"
Cohesion: 0.13
Nodes (9): AccessDenied, AccountStatus, DirectoryAccess, intersect_clamps_role_scope_and_strips_platform_admin(), PlatformRole, Role, scope_contains(), suffix_in() (+1 more)

### Community 52 - "Community 52"
Cohesion: 0.2
Nodes (11): account_only_bucket_blocks_distributed_ip_brute_force(), account_only_key(), bucket_key(), check_entry_blocked(), FailureState, LoginRateLimiter, prune_entries(), rate_limits_repeated_failures_per_account_without_blocking_others() (+3 more)

### Community 53 - "Community 53"
Cohesion: 0.11
Nodes (13): CreateDirectoryRequest, CreateDirectoryResponse, move_entry(), MoveRequest, MoveResponse, restore_trash(), RestoreTrashRequest, RestoreTrashResponse (+5 more)

### Community 54 - "Community 54"
Cohesion: 0.16
Nodes (11): activation_and_rotation_publish_metadata_and_pointer_atomically(), clean_draft_recovers_after_restart_and_preserves_yaml_and_links(), concurrent_rotation_allows_only_one_pointer_cas(), conflict_preserves_disk_draft_and_blocks_blind_overwrite_after_restart(), insert_and_state_cas_preserve_domain_invariants(), journal_requires_adjacent_cas_and_retains_interrupted_operation(), metadata(), migrates_v1_metadata_to_v5_without_replacing_existing_rows() (+3 more)

### Community 55 - "Community 55"
Cohesion: 0.17
Nodes (18): apply_changes(), apply_snapshot(), ApplyChangesBody, ApplyChangesResponse, ApplySnapshotBody, ensure_local_sync_enabled(), ensure_path_in_scope(), local_status() (+10 more)

### Community 56 - "Community 56"
Cohesion: 0.1
Nodes (4): InkAuthoringHost.kt, ActiveStrokeSession, CommittedInkCanvasView, InkAuthoringHost

### Community 57 - "Community 57"
Cohesion: 0.17
Nodes (5): DocumentSession, DraftBackupState, SaveState, ViewMode, Workspace

### Community 58 - "Community 58"
Cohesion: 0.11
Nodes (4): EntityMutation, load_all_entities_tx(), parse_entity_row(), ScannedVaultFile

### Community 59 - "Community 59"
Cohesion: 0.11
Nodes (4): KeyOperationAuditEvent, KeyOperationAuditOrigin, KeyOperationAuditPage, KeyOperationAuditRepository

### Community 60 - "Community 60"
Cohesion: 0.12
Nodes (9): get_object_blob(), ObjectDetailResponse, ObjectListResponse, ObjectSummaryResponse, PublishInkBody, PublishInkResponse, reconcile_objects(), ReconcileResponse (+1 more)

### Community 61 - "Community 61"
Cohesion: 0.14
Nodes (2): folders(), Workspace

### Community 62 - "Community 62"
Cohesion: 0.19
Nodes (15): apply_create(), apply_move(), apply_move_with_links(), apply_replace_attachment(), apply_replace_markdown(), apply_upsert_ink_object(), ApplyContext, dispatch_operation() (+7 more)

### Community 63 - "Community 63"
Cohesion: 0.14
Nodes (10): BootstrapError, LocalProvisioningBootstrapReceipt, LocalProvisioningTokenBootstrap, RecordingBootstrap, redacts_platform_failure_and_rejects_zero_limit(), returns_only_vault_bound_non_secret_receipt(), TrustedLocalProvisioningBootstrap, TrustedLocalProvisioningBootstrap<B> (+2 more)

### Community 64 - "Community 64"
Cohesion: 0.24
Nodes (10): index_document(), IndexSyncError, IndexSyncReport, is_searchable(), relative_child_display(), relative_display(), scan_directory(), scan_scope_drift() (+2 more)

### Community 65 - "Community 65"
Cohesion: 0.22
Nodes (7): Draft, draft_store_round_trips_and_isolates_accounts_and_origins(), DraftStore, ensure_private_dir(), sha256(), sha256_hex(), sha256_prefixed()

### Community 66 - "Community 66"
Cohesion: 0.23
Nodes (13): atomic_rewrite_file(), collect_moved_pairs(), compute_relative_path(), count_note_stems(), hex_value(), note_stem(), percent_decode_utf8(), resolve_relative_path() (+5 more)

### Community 67 - "Community 67"
Cohesion: 0.28
Nodes (14): ContentTrustSummary, credential_frontmatter_masks_full_body_and_snippet(), extract_frontmatter_block(), FrontmatterFlags, govern_markdown_content(), govern_search_snippet(), GovernedMarkdown, is_token_char() (+6 more)

### Community 68 - "Community 68"
Cohesion: 0.31
Nodes (8): BackendServer, live_axum_end_to_end_reader_editor_create_save_conflict_and_restart_recovery(), live_axum_links_disambiguation_backlinks_and_attachments_preserve_bytes_and_scope(), live_axum_vault_organize_create_folder_move_with_link_update_and_trash_restore(), resolve_backend_bin(), standalone_desktop_preserves_preexisting_local_note_on_first_connect_and_converges_after_restart(), standalone_desktop_two_way_sync_with_central_server_and_conflict_resolution(), standalone_local_core_lifecycle_create_search_restart_draft_recovery_and_single_writer()

### Community 69 - "Community 69"
Cohesion: 0.36
Nodes (13): get_configured_origin(), loopback_request(), main(), patch_origin(), pause_active_timers(), record_timers(), restart_backend(), restore_timers() (+5 more)

### Community 70 - "Community 70"
Cohesion: 0.14
Nodes (4): PdfAnnotationAndExport.kt, PdfAnnotationStore, PreservedPdfSource, SharePdfExporter

### Community 71 - "Community 71"
Cohesion: 0.22
Nodes (4): AppState, initialize_object_storage(), initialize_search_index(), initialize_sync_store()

### Community 72 - "Community 72"
Cohesion: 0.14
Nodes (5): DeviceTokenCipher.kt, AesGcmDeviceTokenProtector, AndroidKeyStoreTokenProtector, DeviceTokenCipher, DeviceTokenProtector

### Community 73 - "Community 73"
Cohesion: 0.15
Nodes (9): InkV1.kt, InkBrush, InkCanvas, InkDocumentV1, InkLayer, InkSample, InkStroke, InkTool (+1 more)

### Community 74 - "Community 74"
Cohesion: 0.17
Nodes (4): LocalInkRepository.kt, LocalInkRepository, LocalNoteState, StoredMeta

### Community 75 - "Community 75"
Cohesion: 0.17
Nodes (1): SyncStore

### Community 76 - "Community 76"
Cohesion: 0.31
Nodes (8): create_file(), CreateFileRequest, FileResponse, is_valid_sha256_hash(), parse_json_body(), read_file(), update_file(), UpdateFileRequest

### Community 77 - "Community 77"
Cohesion: 0.25
Nodes (4): AttachmentCache, decode_png_rgba(), ensure_private_dir(), materializes_exact_bytes_and_decodes_valid_png()

### Community 78 - "Community 78"
Cohesion: 0.18
Nodes (2): VaultPersistenceCodec.kt, VaultPersistenceCodec

### Community 79 - "Community 79"
Cohesion: 0.2
Nodes (5): BacklinkResponse, HeadingResponse, LinkResponse, MetadataResponse, read_metadata()

### Community 80 - "Community 80"
Cohesion: 0.36
Nodes (9): BoundedLine, max_stdio_line_bytes(), process_raw_line(), read_bounded_line_async(), read_bounded_line_sync(), run_stdio(), run_stdio_io(), StdioFrame (+1 more)

### Community 81 - "Community 81"
Cohesion: 0.2
Nodes (1): PgAuthStore

### Community 82 - "Community 82"
Cohesion: 0.22
Nodes (6): AcceptDraftRequest, build_grounded_markdown(), CitationResponse, create_grounded_draft(), GroundedDraftRequest, GroundedDraftResponse

### Community 83 - "Community 83"
Cohesion: 0.2
Nodes (4): KnowledgeOsSyncClient.kt, KnowledgeOsSyncClient, PublishedInkReceipt, SyncEndpointConfig

### Community 84 - "Community 84"
Cohesion: 0.39
Nodes (8): insert_audit_tx(), map_pg_err(), parse_platform_role(), parse_role(), parse_status(), row_to_api_token(), row_to_invite(), row_to_user()

### Community 85 - "Community 85"
Cohesion: 0.22
Nodes (3): SamsungNotesImporter.kt, SamsungImportReport, SamsungNotesImporter

### Community 86 - "Community 86"
Cohesion: 0.25
Nodes (4): prepare_single_remote_event(), read_local_disk_text(), RemoteEventOutcome, RemoteWritePlan

### Community 87 - "Community 87"
Cohesion: 0.22
Nodes (3): DecodedRetrievalPayload, ProtectedKeyProvider, ProtectedPayloadCodec

### Community 88 - "Community 88"
Cohesion: 0.22
Nodes (1): SyncStore

### Community 89 - "Community 89"
Cohesion: 0.43
Nodes (1): Workspace

### Community 90 - "Community 90"
Cohesion: 0.36
Nodes (3): parse_trash_components(), scan_trash_directory(), VaultOrganizer

### Community 91 - "Community 91"
Cohesion: 0.29
Nodes (5): PalmRejectionFilter.kt, InputDecision, PalmRejectionFilter, PointerSampleInfo, PointerToolKind

### Community 92 - "Community 92"
Cohesion: 0.33
Nodes (2): InkCoordinateMapper.kt, InkCoordinateMapper

### Community 93 - "Community 93"
Cohesion: 0.33
Nodes (1): SyncStore

### Community 94 - "Community 94"
Cohesion: 0.33
Nodes (2): VaultLocalSearch.kt, VaultLocalSearch

### Community 95 - "Community 95"
Cohesion: 0.47
Nodes (5): build_initialize_result(), CallToolParams, handle_message(), handle_tools_call(), InitializeParams

### Community 96 - "Community 96"
Cohesion: 0.53
Nodes (5): dummy_hash(), hash_password(), is_valid_new_password(), parse_password_hash(), verify_password()

### Community 97 - "Community 97"
Cohesion: 0.47
Nodes (1): IndexedMarkdownWriter

### Community 98 - "Community 98"
Cohesion: 0.4
Nodes (4): FrontmatterStatus, MarkdownProjection, ProjectionLink, ProjectionLinkKind

### Community 99 - "Community 99"
Cohesion: 0.5
Nodes (2): AttachmentPreview, AttachmentViewerAction

### Community 100 - "Community 100"
Cohesion: 0.83
Nodes (1): Workspace

### Community 101 - "Community 101"
Cohesion: 0.5
Nodes (2): MainActivity.kt, MainActivity

### Community 102 - "Community 102"
Cohesion: 0.5
Nodes (1): NoteScreen.kt

### Community 103 - "Community 103"
Cohesion: 0.5
Nodes (1): HealthResponse

### Community 104 - "Community 104"
Cohesion: 1.0
Nodes (1): Workspace

### Community 105 - "Community 105"
Cohesion: 1.0
Nodes (2): kubectl_json(), set_account()

### Community 106 - "Community 106"
Cohesion: 1.0
Nodes (2): build_router(), build_router_from_state()

### Community 107 - "Community 107"
Cohesion: 0.67
Nodes (1): InkV1Fixture.kt

### Community 108 - "Community 108"
Cohesion: 1.0
Nodes (1): KeyProvisioningAction

### Community 109 - "Community 109"
Cohesion: 1.0
Nodes (1): KeyMetadataStore

### Community 110 - "Community 110"
Cohesion: 1.0
Nodes (1): Workspace

### Community 111 - "Community 111"
Cohesion: 1.0
Nodes (1): VaultLibraryPanel.kt

### Community 112 - "Community 112"
Cohesion: 1.0
Nodes (1): LocalProvisioningTokenSource

### Community 113 - "Community 113"
Cohesion: 1.0
Nodes (1): Workspace

### Community 114 - "Community 114"
Cohesion: 1.0
Nodes (1): App

## Knowledge Gaps
- **467 isolated node(s):** `ContentTrustSummary`, `GovernedMarkdown`, `FrontmatterFlags`, `PoolState`, `BoundedConnectionPool` (+462 more)
  These have ≤1 connection - possible missing edges or undocumented components.
- **Thin community `Community 108`** (2 nodes): `KeyProvisioningAction`, `.from()`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 109`** (2 nodes): `KeyMetadataStore`, `.terminal_audit_page()`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 110`** (2 nodes): `Workspace`, `.sync_panel()`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 111`** (2 nodes): `VaultLibraryPanel.kt`, `VaultLibraryPanel()`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 112`** (2 nodes): `local_provisioning_token.rs`, `LocalProvisioningTokenSource`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 113`** (2 nodes): `Workspace`, `.document_pane()`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 114`** (2 nodes): `App`, `.login()`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ApiError` connect `Community 10` to `Community 2`?**
  _High betweenness centrality (0.026) - this node is a cross-community bridge._
- **Why does `Workspace.tsx` connect `Community 32` to `Community 1`, `Community 20`, `Community 38`?**
  _High betweenness centrality (0.017) - this node is a cross-community bridge._
- **What connects `ContentTrustSummary`, `GovernedMarkdown`, `FrontmatterFlags` to the rest of the system?**
  _467 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Community 0` be split into smaller, more focused modules?**
  _Cohesion score 0.02 - nodes in this community are weakly interconnected._
- **Should `Community 1` be split into smaller, more focused modules?**
  _Cohesion score 0.02 - nodes in this community are weakly interconnected._
- **Should `Community 2` be split into smaller, more focused modules?**
  _Cohesion score 0.02 - nodes in this community are weakly interconnected._
- **Should `Community 3` be split into smaller, more focused modules?**
  _Cohesion score 0.04 - nodes in this community are weakly interconnected._