# Django documentation

Start with [current status](workDone.md), [remaining work](workPlan.md), and [agent policies](../Agents.md).

| Topic | Canonical location |
| --- | --- |
| Question text, choices and import ceilings | [Shared content limits](contracts/questionContentLimits.md) |
| Whole project navigation and maintenance rules | [Project documentation map](../../Android/README.md) |
| This repository's functional guides | [Startup](guides/START_HERE.md) · [PostgreSQL setup](guides/POSTGRESQL_SETUP.md) · [Deployment](guides/DEPLOYMENT.md) |
| Learning, selection and planner chronology | [Learning contracts](contracts/learningConsistency.md) |
| Revisions, receipts, master writes and recovery | [Write/recovery contracts](contracts/writeRecovery.md) |
| Schema/setup and coordinated deployment | [Schema readiness](contracts/schemaReadiness.md) |
| Shared HTTP/device/concurrency scenarios | [Android verification checklist](../../Android/README.md#verification) |
| Python suite results, reruns and coverage limits | [Python verification](verification/pythonTests.md) |
| PostgreSQL concurrency scenarios, measurements and capacity limits | [Concurrency verification](verification/concurrencyLimits.md) |
| Previous reviews/change details | [Dated archive](archive/README.md) |
| Source collection organization | [Extraction/review status and current locations](../import_data/organization.json) |
| Book/exam agent instructions | [Content workflow and review boundaries](../import_data/AGENTS.md) |
| Additional exam sources and repeats | [Extraction report and source gaps](../import_data/README.md) · [Exact recommended CSV/JSON files](../import_data/import_manifest.json) |
| Selected book evidence | [DSM/Kaplan limits](verification/bookLimitReview.md) · [Remaining-question evidence review](verification/bookEvidenceReview.md) · [Source-checked editorial list](verification/bookManualReview.md) · [PreTest Psychiatry 14 extraction](verification/pretestPsychiatry14Extraction.md) |
| Reusable book workflows | [Data extraction instructions](reusable-skills/data-extraction-instructions.md) · [Translation review instructions](reusable-skills/translation-review-instructions.md) · [Source issue review instructions](reusable-skills/source-issue-review-instructions.md) |

Guides/contracts are maintained by function; archived reviews are dated evidence, not the current queue. Links are document-relative; commands/source paths use repository root unless stated otherwise. Record actual runtime results with revision/environment; source completion is separate.

## Shared references on this workstation

The shared guide root is `/mnt/Common/General Pograming and IDE Related Guides`. Paths below start there.

- Coordinated schema and API rollout at `Operations/client-server-rollout.md`.
- Durable writes at `Verification and Recovery/durable-writes-and-offline-recovery.md`.
- Assessment extraction, source review and translation at `Clinical Study/README.md`.
