# Source issue review instructions

Close the source-verification work before handing a manual checklist back to the user. Reassess each flag against current files; an inherited note is a hypothesis, not evidence.

## Locate and read the evidence

- Find the supplied source, retained raw text/OCR, current extracted record, translated output, and any previous repair. Check edition, document hash, and physical versus printed page mapping.
- Read both the original question and guide, not just the extracted explanation. Include all choices, table headers/footnotes, continuation pages, and the precise task being asked.
- Prefer source text when reliable; use available local OCR for scans and render high-impact or ambiguous details. An OCR recognizer can repeat the same error on multiple runs, so use the image for disputed symbols and names.
- State the method actually used. Distinguish embedded-text comparison, local OCR comparison, and direct page-image inspection. Normalization that removes punctuation or comparison symbols cannot prove their fidelity.
- With alternate copies, compare the full directive and option bank before transferring a key or declaring a duplicate. A missing negation, changed unit/distractor, cropped continuation or competing handwritten mark can leave a source variant unresolved despite clearer text elsewhere.
- When the user asks to see the source, show the relevant readable crop or page with its question ID and enough context to include the complete choices; label source images separately from proposed wording.

## Decide whether the flag survives context

- **OCR/extraction defect:** repair from the source, save a reproducible extraction patch, and remove target-language notes that falsely blame the printed book.
- **Translation defect:** correct meaning and grammar in the complete unit; preserve facts and the source key.
- **Guide mapping defect:** compare printed letter, answer caption, and actual options; document the evidence for any selected mapping.
- **False alarm/context clarified:** retire the flag and explain why. Wrong distractors are intentional; a question may restrict its domain to actual categories; a provisional/suggested diagnosis need not assert that every criterion is established. Scope the issue to the actual question, not a neighboring item about a different task.
- **Printed-source problem:** mark the source check complete, describe the actual contradiction or missing support, and distinguish that from an unresolved transcription task.
- **Historical/current-guidance issue:** preserve and label edition/jurisdiction/context; the supplied textbook alone cannot independently verify today's rules, statistics, or clinical recommendations.

Before declaring a classification error, read the table heading, adjacent rows and the dedicated discussion. Distinguish a drug’s naming/classification, mechanism, approved indication, off-label research and possible effects; one does not settle all the others. Check whether absolute wording (“cannot”, “never”) is actually supported rather than silently weakening it to “less typical”. Record a contextual clarification when it retires the original flag.

A missing fact is not permission to invent it. Different defensible interpretations are not automatically a transcription error. Use appropriate qualifications without turning every abbreviated teaching vignette into a defective question.

## Apply only the authorized disposition

For faithful extraction/translation, preserve source content and identifiers with precise qualifications. Do not silently rewrite keys, delete records, or update current clinical guidance outside scope.

When an edited edition is explicitly authorized, correct prompt/choices/key/explanation together in every supported language, retaining original provenance. Exclude an irreparably ambiguous graded item only when that disposition is authorized. Do not call a clinically invalid graded key resolved just because a visible warning was added.

Use [Evidence and issue records](#evidence-and-issue-records) for persistent review states, evidence, and coverage. Keep PDF verification, editorial disposition, and delivery validation independent.

## Review independent evidence when in scope

Keep independent clinical verification distinct from checking what the book prints. Use relevant primary research, official criteria, product labels or guidelines when external verification is requested or required; respect the session's access restrictions. Permission to consult a public source does not imply permission to upload the book, use a translation service, or claim access to a named service that was not used.

Match evidence to the exact instrument, edition, diagnostic definition and task named in the question. A broader examination, modified scale, or prevalence of symptoms is not interchangeable with the specified test or diagnosed disorder. Separate confirming a test's contents from evidence about which findings emerge early; do not infer a universal ranking from unrelated study populations.

Put every substantive correction or qualification in the affected question's explanation in each delivered language, with a concise reference. A separate review ledger alone is insufficient. Explain whether the finding is a confirmed error, conditional answer, unsupported generalization or unresolved ambiguity. Do not turn an exception-dependent answer into a categorically wrong one. Read the evidence-record guidance for access limits and population/jurisdiction applicability. When a reference mixes conflicting or superseded recommendations, follow its internal-disagreement guidance rather than claiming uniform corroboration.

## Verify closure

Save corrections at the layer actually used by extraction/export. Preserve stable IDs, including existing case identities when corrected text would change a content hash. Regenerate affected outputs and check mappings, relationships, bilingual alignment, and unchanged records with permitted lightweight checks.

Finish all source checks available locally. Ask for a missing page or transcription only if that source cannot actually be accessed; identify the exact missing evidence. Once the printed source is confirmed, ask only for a genuinely necessary editorial decision, not another reading of the same PDF. Keep resolved recognition errors out of the remaining manual list.

## Evidence and issue records

Use separate states for source verification and content disposition. Avoid a single ambiguous status called reviewed.

| Concern | Useful states |
| --- | --- |
| Source access/check | pending, unavailable, verified by embedded text, verified by local OCR, verified by image |
| Finding | extraction defect, translation defect, mapping discrepancy, false alarm, printed contradiction, insufficient vignette support, historical claim |
| Editorial disposition | no content change, extraction patched, translation repaired, retained with qualification, edited within scope, excluded within scope, decision pending |
| Delivery | not regenerated, regenerated, artifact checks passed, live import/render verified |

A confirmed printed contradiction can have **source check complete** and **editorial decision pending** at the same time. A checked historical claim can remain unverified as current guidance. A source-correct letter can still name a medically questionable answer.

For repeated copies, distinguish recognition confidence, agreement between source versions, and answer authority. Record the canonical ID, each supplied key/annotation, option-order mapping and any changed directive or choice; clearer pixels alone do not supersede an approved answer. Missing/partial source material can be fully inventoried while its question remains deferred. Report processed collections, importable questions and unresolved source gaps separately so an empty extraction queue is not presented as complete grading or content review.

### Editorial choices and follow-up replies

Ask in the user's preferred language and manageable batches. Include the question, relevant choices, supplied key, specific problem and recommended disposition. Distinguish the original from the proposed replacement, especially when explaining why a newly proposed distractor is false. Offer meaningful alternatives such as an edited item, retention with a precise warning, or deferral when the source supports those choices.

Persist each decision by stable question ID. Reuse explicit choices instead of asking again without new evidence or a request to revisit them. A later reply can supersede an earlier deferral or retention; record that history and update the active queue. Treat photo requests, factual questions and option transcriptions as clarification, not approval of a rewrite or answer key. An “I don't know” response does not authorize a proposed edit: follow any established preservation policy and record the remaining clinical uncertainty.

For an approved rewrite, assess the prompt, every option and answer together. Preserve the intended distinction without creating another valid exception or changing an association into an exclusive claim. Keep the original and selected keys explicit in the learner's explanation; replace stale pending or deferred language after the decision changes.

Report editorial disposition separately from clinical validity. “All decisions recorded” may include an intentionally retained disputed key or deferred item; it does not certify every graded item. Distinguish those deliberate choices from questions still awaiting a decision, and offer follow-up on uncertain retained items when the user requests remaining issues.

A “wait” reply keeps the affected mutation on hold while independent work continues. A request to recheck is authorization to investigate, not acceptance of the proposed replacement. After rechecking, withdraw a disproven proposal; if the user chooses retention with a qualification, record that as a final disposition rather than leaving it pending. Keep optional new study conversions separate from the completed review of the existing bank.

Use the final selected wording to regenerate explanations and current status. Remove obsolete hold language, unsupported source-error claims and rejected alternatives from the active delivery; keep the decision history in provenance. Do not leave an earlier “not applied” proposal list or a pre-change validation report presented as the current result.

### Minimal evidence

Record source ID, edition/document hash, question and answer PDF pages, printed pages where available, disputed field, actual observation, verification method, result, and remaining limitation. Store the original extraction or enough evidence to reconstruct the change; a per-ID patch should not erase provenance.

Example of a small internal ledger entry:

```json
{
  "source_id": "chapter.item",
  "source_check": "complete",
  "method": "direct page-image inspection",
  "question_pdf_page": 12,
  "answer_pdf_page": 19,
  "finding": "extraction_defect",
  "observation": "The scan prints an inclusive comparator; OCR lost its horizontal bar.",
  "disposition": "extraction_patched",
  "editorial_decision_pending": false,
  "delivery_status": "artifact_checks_passed"
}
```

This is a sidecar example, not a runtime import schema. Adapt fields to existing records. Do not add review metadata to application records unless supported.

### Independent evidence records

For externally checked claims, record the exact claim, source URL/PMID, publication or guidance version, review date, finding, applicability and remaining editorial decision. State whether the evidence was read as full text, abstract or indexed passage; a blocked full text is not a completed full-text review. Distinguish primary findings from the reviewer's inference. A newer paper alone does not settle a question framed for another population, jurisdiction or purpose.

Separate confirmed errors from conditional recommendations, incomplete support and source-only contradictions. A treatment exception after failed alternatives may preserve a conditional answer; it does not establish universal safety. An outside paper cannot recover the author's intended age, chronology or medication history when the book contradicts itself. Do not invent those details or substitute a new key without support.

Keep each substantive correction/qualification visible in the delivered explanation, with the same meaning and applicable references in all delivered languages. Retain raw source wording separately; clearly label any superseded text retained for comparison. Update stale warnings, manifests and current review metadata to reflect the bounded evidence pass without rewriting historical provenance. Count external-evidence items separately from source-only checks; neither count certifies the entire book.

### Comparing requested references without manufacturing agreement

Attach evidence to the claim it actually addresses: diagnostic criteria, symptom terminology, pharmacologic classification, indication, adverse-effect possibility, comparative risk or historical theory are different tasks. Read the relevant context within a source and record genuine disagreements rather than treating any named book or website as infallible. An absence from approved indications is not proof that a drug never appears in a broader classification; a possible effect is not proof of a standard treatment indication.

PubMed indexes articles; it is not itself a primary clinical finding. Identify the article and whether it is a trial, case report, consensus, review or theoretical account. NCBI Bookshelf hosts multiple publishers: identify StatPearls by the actual chapter, and do not count its PubMed listing as independent corroboration. A page title or bibliography alone is a lead, not evidence for a detailed claim. An indexed passage can support its explicit content when direct access is blocked, but does not establish full-text review.

When the user requests several reference families, record per-item support, contradiction, context only, or no applicable support identified. A citation count is not a count of facts verified, and a topical paper cannot certify every distractor. Do not force unrelated citations onto a question to claim all sources agree. Historical models may be described accurately without being experimentally validated; case reports support possibility without establishing incidence or comparative safety.

On a follow-up pass, mark each cited passage as checked in the current pass or carried forward. For carried-forward evidence, link to the earlier record and preserve its access and applicability limits. Report question coverage and current-pass source checks separately.

For a cited study edition, end each explanation with the relevant textbook edition and explicitly labeled PDF or printed pages, or the website/chapter/article title and direct link (PMID when useful). Preserve the source-specific limits in the explanation when they affect grading. Keep internal file paths, approval bookkeeping and access logs in sidecars. Refresh coverage from the references actually mapped to each item, distinguishing direct support from contextual/descriptive pointers.

### Internal disagreements and edited learning objectives

A recent edition can retain older advice beside revised criteria, and two chapters can disagree. Locate both passages; inspect the page image when the discrepancy could be a recognition error. Record the competing claims, physical pages and the evidence chosen for the precise question. A correct quotation establishes what that passage says, not agreement across the textbook or priority over applicable product labeling/guidance.

Preserving a key or answer position does not preserve the learning objective. If a repair changes a diagnosis/prescribing exercise into a definition, mechanism or study-specific question, identify that change in the proposal and explain why it is needed. Prefer a supported repair that retains the intended skill when feasible; do not contort the question merely to keep its original key. Retain the original case separately if replaced. Conditional wording must not become an assertion that the missing fact was observed.

### Resuming and closing a long review

Reconcile aggregate coverage with per-question flags and chapter membership before reporting completion. Reading a truncated tool result does not count as reading its omitted units. Track original units read, evidence assessed, decisions pending and approved revisions delivered separately; a saved proposal is not an applied change. Reuse earlier approvals with a bounded inspection of their delivered wording and evidence limits instead of reopening settled decisions without new evidence.

Artifact validators report structural/preservation findings, not an editorial or clinical completion verdict. Keep completion status in the review ledger; avoid a hardcoded clinical-completion boolean in a validator. After the last approved change, check actual exports against the preceding delivery and allowed fields, including bilingual explanations/short sources, complete choice banks, keys and shared-case identities. Update current checkpoints and summaries together without rewriting historical logs. Retain durable evidence and decision records in the collection; a temporary script or report alone is not the handoff.

### What closes an issue

- A repair is closed only after the actual generated output contains it, and regeneration retains it.
- A false alarm is closed with its contextual reason; remove misleading visible warnings and stale manual-check requests.
- A printed defect has a completed source check but may still need an authorized grading/editorial decision.
- A guide letter/caption discrepancy needs evidence from both options and guide, not a rule that captions always win.
- A source scan cannot close an independent current-law or current-regulation check.

Report distinct question IDs, original exercise counts, converted-row counts, field review coverage, and remaining editorial decisions without mixing them. Never use the number of modified entries, successful parses, OCR pages, or absent error markers as a proxy for semantic review.
