# Current coordinator status: complete under explicit Manual fallback

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

Checkpoint batch-fallback-disassembly is byte-identical and map-valid. Three bytes are explicit Manual user-directed generic Data fallback; their structural roles remain unproven. [Current disassembly conclusions](fallback-final.md) and [counts](batch-fallback/counts.json) are authoritative for the map. Full current-source commentary and fresh supported editorial audit passed: 9015 regions, 8977 units, zero pending; fresh byte-identical rebuild and reading copy complete. See [batch final handoff](batch-final-handoff.md), [commentary handoff](handoff-fallback-commentary.md) and [batch acceptance](batch-completion-check.json). Archive selection prepared; no archive/deletion/publication/toolkit edit. The terminal incomplete banner below is preserved historical status.

---

# Current coordinator status: terminal incomplete handoff

Orchestration workflow finished through final editorial acceptance; ROM classification remains incomplete. Final checkpoint r03-disassembly; final commentary audit passed. No archive, publishing, toolkit edit or cleanup executed. All earlier progress/history preserved below.

ROM classification: 100.00% (131085 / 131088 bytes classified; 3 bytes unknown).

Current authoritative summary: [final-handoff.md](final-handoff.md). Exact residual rejection review and coordinator primary-evidence acceptance are linked there. Final source/verification/readability complete; archive document selection and final-completion-check.json accompany this handoff. Resume only with a concrete justified revised inference/test or new evidence; do not treat rounding or orchestration completion as ROM completion.

---

# Disassembly progress

Round 3, phase: disassembly complete; input r02-disassembly, new checkpoint r03-disassembly. Incomplete ROM; full current-source commentary next.

ROM classification: 100.00% (131085 / 131088 bytes classified; 3 bytes unknown).

ROM classification: 95.36% (125006 / 131088 bytes classified; 6082 bytes unknown).

Historical round1 counts and records follow; current round2 counts will be appended after saved-map validation.

ROM classification: 8.53% (11184 / 131088 bytes classified; 119904 bytes unknown).

Counts from internal analysis/state.json; no overlapping regions, raw export fallback excluded. Code 7479, data 2498 (includes 16-byte iNES header), text 1207. Header outside bank table. Per-bank accounting: [counts](r01/counts.json).

| Physical 8 KiB bank | Code | Data/text | Unknown |
|---:|---:|---:|---:|
| 0 | 0 | 0 | 8192 |
| 1 | 0 | 0 | 8192 |
| 2 | 572 | 75 | 7545 |
| 3 | 0 | 0 | 8192 |
| 4 | 0 | 0 | 8192 |
| 5 | 0 | 0 | 8192 |
| 6 | 0 | 0 | 8192 |
| 7 | 0 | 0 | 8192 |
| 8 | 0 | 0 | 8192 |
| 9 | 0 | 0 | 8192 |
| 10 | 0 | 0 | 8192 |
| 11 | 0 | 0 | 8192 |
| 12 | 591 | 1495 | 6106 |
| 13 | 2139 | 1262 | 4791 |
| 14 | 2249 | 440 | 5503 |
| 15 | 1928 | 417 | 5847 |

Verified baseline: [baseline-verification.json](baseline-verification.json). Latest checkpoint: [r01-final-verification.json](r01-final-verification.json), maps/r01-final.json, generated/r01-final; map validation and whole-file byte-identical rebuild passed. Input SHA256 unchanged. Intermediate r01-startup preserved.

Evidence: validated vectors NMI C436/reset C3D4/IRQ C54B; bank-aware decoded static paths and accepted runtime opcode fetches. [r01/reviewed-instructions.json](r01/reviewed-instructions.json), [r01/game-added.json](r01/game-added.json), [r01/data-evidence.json](r01/data-evidence.json). Generic data includes four exact uniform FF runs; original fill purpose unresolved. Text regions limited to readable English intervals, not enclosing unresolved table layout.

Game confirmed Fun House from local title; [gameplay.md](gameplay.md), [scenarios.json](scenarios.json). Natural startup/title and actual floor1/room1 movement/turn/shoot exercised. Prior singular-input scripts did not deliver buttons; their fetches prove startup/attract only. Successful full-array input route and gameplay.snapshot retained. Trace request timeouts left completed state; trace summaries record no aggregate drops for startup. Execution coverage separate from classification; startup 391 unique instruction addresses; gameplay contextual roots recorded in bounded pages, not a whole-game coverage claim.

Later gameplay and ending remain deferred pending supported room-init RAM contract (R01-L1). No unsupported artificial RAM/register changes performed. Other concrete avenue R01-L2: data consumers/formats. No pre-existing leads; vector lead verified. This is a single easy-gain pass, not terminal exhaustion or full editorial review. Source labels/comments need commentary phase.

Toolkit: one confirmed documentation/validation mismatch, no blocker: [toolkit-issues.md](toolkit-issues.md), NES-001. No toolkit edits. All subprocess sessions finished. Free disk ~25 GiB; scratch 4 KiB. No deletion/cleanup. Only supported ROM-free map may be shared; all evidence/source/assets stay local.

Final provenance audit matched contextual fetches independent of optional uploaded:false field; 5709 code bytes Observed, remaining code Static. Final checkpoint r01-final supersedes r01-disassembly with identical classification counts.

## Round 1 commentary checkpoint

All 11,184 classified bytes covered: 7,479 code and 3,705 data/text; 3,548 scaffold entries reviewed for current-source readability, 200 functional blocks explained. Source symbols cover routines/control flow, hardware, shared RAM, object fields, ROM table access roles, OAM fields and tile/attribute buffers. Unknown complement 119,904 bytes retains exact boundary/uncertainty notes. No readability gaps remain; final editorial/archive acceptance remains pending.

Fresh byte-identical build and reading copy: commentary/verification.json and commentary/reading-after.asm. Structural state/current map exactly match frozen commentary/phase1-state.json and commentary/baseline.json (SHA256 c71b02a7d5708c5c8b8f5c2c2e29360629a1b0d66f8b58f3e8755aabf3d17120). Input SHA256 remains 5773ddbc101e14b8940bbf480a13c0dbdcc825d57bf720f526b3e1bb7f888604. See analysis/handoff-r01-commentary.md and commentary/uncertainties.md for remaining meanings and redirect questions. No new toolkit findings; NES-001 persists without blocker. No toolkit edits, archive, publication, deletion or cleanup.

## Redirect active checkpoint

Attempt `analysis/redirect/r01-20261212-a`, input r01-final. Plan: recover room-init writers/control flow and descriptor consumers, test supported later-stage transitions, then inspect sound dispatch holes and residual non-code patterns. No classification edits. Next: decode fixed-bank C8ED..CC8A connected room initialization and inspect room-selector writes. Preserve exact unknown complement and append combined leads.

## Round1 redirect complete

Attempt `analysis/redirect/r01-20261212-a` complete, no writers/live sessions. Accepted structural checkpoint r01-final unchanged:11184 classified,119904 unknown. Proposed113822 fresh bytes (9512 code,104310 data), not accepted; conditional residual6082. Combined nine ready leads in analysis/leads.json; authoritative exact manifest/ledger and primary evidence in result.md; compact handoff analysis/handoff-r01-redirect.md. Later representative rooms and full terminal/credits visited through supported artificial shortcuts; no natural progression claim. Generic CHR role kept separate from rejected precise endpoint model. All concrete active avenues closed or constrained; residual areas are not terminally exhausted. Next: independent disassembly review, then complete current-source commentary. ROM/map/source hashes unchanged;~25GiB free; no toolkit edits/archive/publishing/deletion.

## Round 2 disassembly active

Input r01-final restored; independently reviewing nine ready redirect leads against immutable ROM, consumer decodes, record boundaries and saved contextual fetches. No baseline rerun or unchanged gameplay replay. Review frontier: format/extent checks, code instruction/view/control contracts, conflict audit; then annotate supported slices, save/export/validate and fresh checkpoint. Existing11184 classifications preserved. Evidence in analysis/r02; input proposal manifest is analysis/redirect/r01-20261212-a/proposals.json.

## Round 2 disassembly completed

ROM classification: 95.36% (125006 / 131088 bytes classified; 6082 bytes unknown).

Accepted113822 fresh bytes (9512 code,104310 data), all nine ready leads verified with independently checked scope. Existing classifications/metadata preserved exactly. Total code16991, data106808, text1207; header16 outside bank table. Internal counts and exact unknown complement: [r02/counts.json](r02/counts.json).

| Physical 8 KiB bank | Code | Data/text | Unknown |
|---:|---:|---:|---:|
| 0 | 0 | 8191 | 1 |
| 1 | 0 | 8191 | 1 |
| 2 | 935 | 7256 | 1 |
| 3 | 0 | 8192 | 0 |
| 4 | 0 | 8191 | 1 |
| 5 | 0 | 8189 | 3 |
| 6 | 0 | 8191 | 1 |
| 7 | 0 | 8163 | 29 |
| 8 | 0 | 8191 | 1 |
| 9 | 0 | 8161 | 31 |
| 10 | 0 | 8191 | 1 |
| 11 | 0 | 8148 | 44 |
| 12 | 4470 | 3667 | 55 |
| 13 | 3101 | 4859 | 232 |
| 14 | 4792 | 1785 | 1615 |
| 15 | 3693 | 433 | 4066 |

Independent evidence: [decision](r02/decision.md), [raw format/context review](r02/review.json), [CFG review](r02/flow-review.json), [annotation audit](r02/applied.json), [map validation](r02/validation.json). Saved analysis/state.json; exported maps/current.json. Fresh r02-disassembly generation and byte-identical verification passed; report [r02-disassembly-verification.json](r02-disassembly-verification.json). Code provenance independently matched saved contextual accepted fetches, or Static supported control/stack/bank contracts. Structural classification remains separate from execution coverage. Artificial rooms9/25/49/72 and terminal/credits already exercised in retained scenarios; no unchanged replay or natural later-game claim.

No obvious supported continuation beyond combined batch: remaining6082 bytes include mixed fixed-bank message/screen/graphics helpers with unresolved inline/entry boundaries; exact gaps retained for redirect after full current-source commentary. This is easy-gain pass exhaustion, not terminal research exhaustion or ROM completion. Existing printable glyph Text interpretation requires commentary correction without changing historic structure.

Toolkit: NES-001 confirmed documentation/input validation mismatch persists, no blocker or new findings; [toolkit-issues.md](toolkit-issues.md). No toolkit edits, baseline rerun, archive, publication, deletion or cleanup. Input SHA256 unchanged.

## Round2 redirect running
Attempt analysis/redirect/r02-20261212-a. Input r02-disassembly/current commentary complete. Exact unknown complement saved; first frontier fixed-bank mixed F146..FB58 and independent small continuations. No classification changes.

## Round 2 redirect complete-ready
Attempt analysis/redirect/r02-20261212-a; input r02-disassembly/current commentary complete. Three ready leads propose6079bytes (2426Code/3653Data), allStatic, no map/source changes. Accepted unknown6082 unchanged; candidate acceptance would leave3isolated ambiguousbytes18C10/1C651/1D5F1. Exact proof/recipe/range batch and bank/stack contracts retained; see analysis/handoff-r02-redirect.md. No active processes. Next independent disassembly, then full commentary/redirect. No terminal/editorial acceptance.

## Round 3 disassembly active
Input r02-disassembly; independent validation of three ready leads. Frontier and durable batches: analysis/r03/checkpoint.json. Preserve 125006 classified bytes and current commentary. No unchanged gameplay replay; later rooms and ending evidence reused.

## Round 3 disassembly complete

ROM classification: 100.00% (131085 / 131088 bytes classified; 3 bytes unknown).

Accepted6079 new Static bytes (2426Code,3653Data), three ready leads verified. Prior classifications and metadata preserved exactly; current commentary/source untouched. Counts: Code19417,Data110461,Text1207. Exact complement/counts: [r03/counts.json](r03/counts.json).

| Physical 8 KiB bank | Code | Data/text | Unknown |
|---:|---:|---:|---:|
| 0 | 0 | 8192 | 0 |
| 1 | 0 | 8192 | 0 |
| 2 | 935 | 7257 | 0 |
| 3 | 0 | 8192 | 0 |
| 4 | 0 | 8192 | 0 |
| 5 | 0 | 8192 | 0 |
| 6 | 0 | 8192 | 0 |
| 7 | 0 | 8192 | 0 |
| 8 | 0 | 8192 | 0 |
| 9 | 0 | 8192 | 0 |
| 10 | 0 | 8192 | 0 |
| 11 | 0 | 8192 | 0 |
| 12 | 4509 | 3682 | 1 |
| 13 | 3238 | 4954 | 0 |
| 14 | 6228 | 1962 | 2 |
| 15 | 4507 | 3685 | 0 |

Evidence: [independent role/bank/stack decision](r03/decision.md), [raw parses and1190edge review](r03/review.json), [annotation audit](r03/applied.json), [validation](r03/validation.json). Saved state, exported current map; fresh r03-disassembly byte-identical generation/rebuild passed ([verification](r03-disassembly-verification.json)). No unchanged gameplay replay; representative artificial later-room/ending evidence reused from scenarios.json. Structural role and natural reachability remain separate.

Incomplete: isolated physical18C10 EA,1C651 RTS,1D5F1 RTS retain materially ambiguous roles. No completion inferred from rounded100.00%. No concrete additional supported batch in this pass; full current-source commentary then redirect reviews residuals. Toolkit NES-001 persists without new issue or blocker: [toolkit-issues.md](toolkit-issues.md). ROM unchanged. No toolkit edits, archive, publication, deletion or cleanup.


## Round3 redirect r03-20261212-a
Current-source handoff accepted; unchanged r03 map/state fe7dfe4a656f46b45168a360c099bbb9a21346ce83c6c9875b3fa42ac9467d37. Fresh exact complement3bytes. New split-immediate F147+64*F0 consumer resolves39 dynamic player-pattern records; bounded writer tables agree with FB07 boundary (see attempt findings/pattern-proof). Mode/tail and known indirect producers inspected. Six-callback+metadata possibility preserved; no role discriminator for EA/RTS residuals. No map/source/runtime replay or toolkit edits. Proposed0accepted0; incomplete pending coordinator inspection of analysis/redirect/r03-20261212-a/rejection-review.md. No actionable ready structural lead; semantic correction belongs to final editorial.

## Final editorial acceptance active
Current source retained; no regeneration. Final acceptance worker reuses valid r03 review, corrects dynamic player-pattern role from redirect primary evidence and checks concrete editorial gaps before audit. Structural map unchanged; terminal incomplete, not ROM complete. Artifacts under analysis/final-editorial.

## Final editorial acceptance complete

Supported audit passed: fresh byte-identical rebuild and reading-copy refresh; all 9015 scaffold entries and 8977 units reviewed, zero pending/code-unit gaps. Fixed inherited source-root paths and split spanning units into local records, including two final-store boundary omissions. Source SHA cf3c299fa804692c6c919b4356cd44ac3b72b893e83302ac4e988c6763912620. Map/state unchanged fe7dfe4a656f46b45168a360c099bbb9a21346ce83c6c9875b3fa42ac9467d37. Full current-source readability and final editorial gate current; structural result remains terminal incomplete (131085/131088, three unknown). No archive/publish/cleanup/toolkit edits. See analysis/final-editorial and commentary/editorial-audit.md.


## User-directed batch fallback disassembly complete

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

This count includes three explicit **Manual user-directed fallback** bytes, not newly proven structural roles. User authorization permits generic Data of unknown meaning only for the independently verified exact remaining complement when at most 10 bytes remain. [Before check](batch-fallback/before.json) established precisely 3 bytes: physical [101392,101393) ($018C10, bank12 CPU$8C00), [116305,116306) ($01C651, bank14 CPU$C641), and [120305,120306) ($01D5F1, bank14 CPU$D5E1). All were annotated Data/Manual through supported map.annotate; no invented semantic label or execution claim was added.

Prior ambiguity remains: EA may be a NOP prefix or allocation/padding; C641 may be an empty callback or separator (six callbacks plus metadata remains possible); D5E1 may be an empty routine or separator. [Prior rejection review](redirect/r03-20261212-a/rejection-review.md) and its primary evidence remain valid historical reasoning. The fallback overrides the classification decision by user direction; it does not resolve these alternatives or upgrade them to Static/Observed proof. No further research or gameplay was undertaken.

Counts: Code19417, Data110464, Text1207. All 9012 prior regions and their metadata compare exactly unchanged; three new Manual regions added (9015 total). [Counts and per-bank accounting](batch-fallback/counts.json), [API calls and validation](batch-fallback/rpc.json), [reproducible script](batch-fallback/apply.py). All banks now have zero unknown bytes; header Data16 lies outside the bank table. State and portable map SHA256: b8536a115c14cc4c097d5d3e969e61332a2e4e2f259fe627c37abf29908baedc.

Fresh checkpoint **batch-fallback-disassembly** passed map validation, generation and byte-identical rebuild: [verification](batch-fallback-disassembly-verification.json), [checkpoint map](../maps/batch-fallback-disassembly.json), [generated source](../generated/batch-fallback-disassembly/game.asm). Input ROM SHA256 unchanged at 5773ddbc101e14b8940bbf480a13c0dbdcc825d57bf720f526b3e1bb7f888604. Configured release binary used; no preexisting live server was found; the owned server was closed after save/export.

Disassembly phase complete under this explicit fallback authorization. Existing commentary source and final editorial audit were preserved untouched; commentary must now document the three Manual fallback classifications and retained uncertainty, refresh current-source metadata/reading copy as needed, and obtain fresh audit and byte-identical verification before final acceptance. Full hardware/game compatibility is not claimed. [Toolkit issues](toolkit-issues.md): NES-001 and EDITORIAL-002 remain nonblocking; no new toolkit issue or toolkit edit. No archive, publication, deletion or cleanup. Disk at handoff: about24GiB available; reusable analysis/scratch4KiB.
