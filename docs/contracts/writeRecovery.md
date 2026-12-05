# Writes, recovery and concurrency

Current source contracts 2026-10-10. [Learning](learningConsistency.md) · [Schema/rollout](schemaReadiness.md) · [Android verification checklist](../../../Android/README.md#verification).

## Shared rules

Backend capabilities and locked current ownership are authoritative. A visible item is not authorization to mutate it. Preserve drafts/readable data and confirmed success on later read/storage failure. Unknown writes require current-state/receipt reconciliation and explicit decisions; never automatically replay ordinary/admin writes. Account/session generations reject late callbacks; master flows additionally scope responses to exam/session/store/progress ownership.

For an existing, verifiable Django login session whose owner has been disabled, the API clears the session and returns 401 `ACCOUNT_INACTIVE`. Android locks the server profile's encrypted downloads until a matching sign-in. Ordinary session expiry still permits local-only practice. Raised serializer validation errors keep the existing envelope and return readable messages under the top-level fields, with index and child-field context for nested entries.

## Receipts and bookmarks

| Operation | Contract |
| --- | --- |
| Question create/duplicate | Optional `operation_id`; `QuestionWriteReceipt` binds caller/UUID/body digest/result atomically. Identical request returns its existing visible result; changed body conflicts. Read via `GET questions/?operation_id=...` or `GET questions/<source>/duplicate/?operation_id=...`. |
| Category/knowledge create | Optional `operation_id`; `ContentWriteReceipt` binds caller/UUID/action/canonical SHA-256/target. `GET /api/v1/recovery/operations/<uuid>/` returns caller-owned action/target metadata and `target_exists`; target reads enforce independent visibility. |
| Deleted committed target | Do not recreate under its old identity. Native acknowledgement retires UUID but keeps draft; only explicit new Save creates another identity. Missing receipt, denied read and transient failure are distinct. |
| Bookmark | GET/PUT explicit state; legacy POST toggle remains compatible. Explicit state retry cannot reverse committed intent. |
| Offline completion | Caller-bound signed packs, frozen UUID/body and durable receipt prevent repeated grading/learning. Explicit sync/retry only; altered/cross-user bodies reject. |

Android uses profile/account-bound encrypted recovery for applicable editor and pending-write state, including detail copies/bookmarks and standalone editors. Restore/discard is explicit; required failed checkpoints block dispatch. Web persists operation identities only, scoped to account UUID/API origin, with text/images memory-only. An orphan/restored create is check/open-only and cannot attach a new form/image; missing-receipt acknowledgement permits new creation. Late confirmations cannot navigate an unmounted form or consume another form's files.

## Revisions and locks

Question/knowledge updates and DELETE require `expected_version` (DELETE query). Question mutations recheck current `owned_by`/override under lock. Category/case update/delete/stem require versions; group metadata requires version. Tag-tree and runtime-settings reads return shared revisions required for writes. Compare after locks; stale writes return 409. Clients keep the baseline shown with the draft; a fresh read alone does not authorize silently replacing it.

Assessed parent saves lock linked questions before their case/knowledge row; API/model/import/learning writers coordinate dependencies. Existing state-import questions/knowledge advance the locked local revision, never adopt a lower/equal exported token. Imports take broad user/question locks. The [PostgreSQL concurrency matrix](../verification/concurrencyLimits.md) verifies bounded duplicate imports, parent-edit/learning ordering, revisions, quotas and lock-timeout rollback/recovery. Large mixed imports, other interleavings and ORM paths bypassing save hooks remain pending.

## Master attempts

Draft reads expose shared Question `version`; PUT requires body `expected_version`, DELETE its query value. Direct saves track editable-state revisions; SQL CAS/bulk writers increment explicitly. Web retains uncertain/conflicted intent in account-scoped memory for read-only comparison and explicit decisions; native retains encrypted recovery/preflight and sends its baseline. No automatic replay. Legacy clients reject safely without revisions; matching rollout required.

Draft deletion locks actor, discovered exams by PK, structural gate, question and memberships; unknown new links conflict before writes. App creation/publication and admin attachments coordinate the gate. Frozen master pages render independently of live rows; missing legacy snapshots remain a limit. Bank publication requires published/completed stored state and closure. Runtime verification/arbitrary ORM writers remain outside these source claims.

- Start locks fresh learner/exam/access relations and rechecks new-start/preview policy. Resolve existing attempts first: resume active normal/makeup without extending time; force-finish expired work. Completed attempts do not receive another attempt through makeup classification. Existing owned work remains accessible under its participation policy.
- Answers require `session_id` and full `expected_slot`, including explicit null for no saved slot. Compare under attempt lock. Already-saved identical answer/confidence/error intent is idempotent; different baseline returns `ATTEMPT_PROGRESS_CHANGED` (409), preserving timestamp/state.
- Goto requires `session_id` and nullable `expected_current_question_id`; fresh locked membership/completion/deadline checks and position comparison serialize navigation. Current-question GET does not persist fallback position. Expiry finish failures propagate rather than claiming completion.
- Web/native retain uncertain answer intent, reconcile full saved slots and require explicit rebase/retry/discard. Legacy native drafts without a session/baseline require review. Polling cancellation/disposal generations and route/attempt ownership prevent stale responses or orphan timers; controls guard simultaneous writes.
- Master deletion archives completed weighted/frozen results in caller-owned History before cascade without replaying learning. Learner-first locks protect finish ordering; participant-set changes reject with 409. Independent learning survives explicit History deletion.

## Account activation

`POST auth/admin/users/<id>/active/` requires boolean `is_active` and sets that state (including an already-correct no-op) and returns `id`, `is_active`, `changed`. The old `/toggle/` route retains legacy toggling when is_active is omitted, and also accepts explicit state for compatibility. Existing admin.users/password reauth, canonical admin locks and self/stub/last-active-admin protections apply. Audit distinguishes set-state and legacy toggle. No new schema. Reload the matching backend to expose the dedicated route; old backends reject it without mutation. Clients verify returned id/state and retain uncertain responses for review.

Native/web batch actions capture selected IDs and desired state, retain rejected/unattempted selections and stop on unknown/auth/rate-limit outcomes. Unknown requests freeze further activation until caller-scoped account reads and explicit review; none are automatically resent. Secrets and rehearsal answers stay memory-only; native recent authoring/last-question metadata is stored in the existing encrypted account/server profile.

## Offline preparation and operation diagnostics — 2026-10-13

Offline pack issuance freezes locked question/assessed-relation snapshots in a short transaction, performs bounded image reads/base64/signing outside it, then locks and rechecks fresh account/start/full-bank authority, visible IDs, unfinished-exam restrictions, the complete snapshot and cumulative selected-download grants before granting issuance. Revalidation failure returns an error and creates no grants; it does not replace downloaded or active material. Snapshot comparison includes image names; overwriting storage bytes at an unchanged name is not a database snapshot guarantee. Existing model lock-order limits still apply to concurrently edited taxonomy metadata.

Offline completion catches an integrity failure after rollback and returns a conflict only when an identity collision is observed. A same-owner/same-body committed receipt returns its original stored response. Other integrity failures propagate to normal server error handling. Signed token schema, grading/learning/history authority, receipt identity/body hashes, access rechecks and chronology rules remain. Shared JSON hashing explicitly retains each old ASCII/separator encoding, so persisted fingerprints are not rotated.

The `django.server.offline` logger inherits the existing server logging hierarchy. It emits INFO for success and WARNING for rejected/failed execution, with server-generated operation IDs, hashed completion references (after UUID validation), view name, HTTP status, fixed semantic reason, dispatch milliseconds and exception type names. `X-Offline-Operation-ID` is an additive response header. It logs no request body, token, question/answer/image content, user identity, network address or exception message. Response delivery, rendering and WSGI socket failures occur outside this dispatch measurement; existing transport logging remains separate. Header visibility through proxies/browser CORS and deployed logging capture require runtime verification.
