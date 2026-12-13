# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 disassembly

ROM classification: 8.53% (11184 / 131088 bytes classified; 119904 bytes unknown).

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

Vector discovery and corrected genuine gameplay expanded code to 7479 bytes. Clear FF patterns and room/message text added non-code evidence; exact region inventory in r01/data-evidence.json. No prior ready leads. R01-VECTOR verified; R01-L1 room-init selector and R01-L2 banked data formats handed to redirect with concrete recipes in leads.json.

Bounded title attempts with singular button/pressed arguments failed because NES requires buttons arrays, corrected autonomously. Initial 180-frame trace and several later trace requests hit timeout; completed state inspected, bounded contexts saved. No ROM patches or artificial execution. Natural gameplay reached only floor1/room1; later floors and ending explicitly deferred to selector investigation. Current source commentary not yet performed. Final validation and byte-identical checkpoint r01-disassembly passed. Toolkit finding NES-001 recorded, no blocker.

Final provenance metadata audit: matched accepted contextual fetches without optional uploaded:false equality issue; 5709 code bytes Observed, 1770 Static. Final map/source checkpoint r01-final verifies byte-identical and supersedes r01-disassembly, counts unchanged.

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


## User-directed batch fallback (no new research)

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

This count includes three explicit **Manual user-directed fallback** bytes, not newly proven structural roles. User authorization permits generic Data of unknown meaning only for the independently verified exact remaining complement when at most 10 bytes remain. [Before check](batch-fallback/before.json) established precisely 3 bytes: physical [101392,101393) ($018C10, bank12 CPU$8C00), [116305,116306) ($01C651, bank14 CPU$C641), and [120305,120306) ($01D5F1, bank14 CPU$D5E1). All were annotated Data/Manual through supported map.annotate; no invented semantic label or execution claim was added.

Prior ambiguity remains: EA may be a NOP prefix or allocation/padding; C641 may be an empty callback or separator (six callbacks plus metadata remains possible); D5E1 may be an empty routine or separator. [Prior rejection review](redirect/r03-20261212-a/rejection-review.md) and its primary evidence remain valid historical reasoning. The fallback overrides the classification decision by user direction; it does not resolve these alternatives or upgrade them to Static/Observed proof. No further research or gameplay was undertaken.

Counts: Code19417, Data110464, Text1207. All 9012 prior regions and their metadata compare exactly unchanged; three new Manual regions added (9015 total). [Counts and per-bank accounting](batch-fallback/counts.json), [API calls and validation](batch-fallback/rpc.json), [reproducible script](batch-fallback/apply.py). All banks now have zero unknown bytes; header Data16 lies outside the bank table. State and portable map SHA256: b8536a115c14cc4c097d5d3e969e61332a2e4e2f259fe627c37abf29908baedc.

Fresh checkpoint **batch-fallback-disassembly** passed map validation, generation and byte-identical rebuild: [verification](batch-fallback-disassembly-verification.json), [checkpoint map](../maps/batch-fallback-disassembly.json), [generated source](../generated/batch-fallback-disassembly/game.asm). Input ROM SHA256 unchanged at 5773ddbc101e14b8940bbf480a13c0dbdcc825d57bf720f526b3e1bb7f888604. Configured release binary used; no preexisting live server was found; the owned server was closed after save/export.

Disassembly phase complete under this explicit fallback authorization. Existing commentary source and final editorial audit were preserved untouched; commentary must now document the three Manual fallback classifications and retained uncertainty, refresh current-source metadata/reading copy as needed, and obtain fresh audit and byte-identical verification before final acceptance. Full hardware/game compatibility is not claimed. [Toolkit issues](toolkit-issues.md): NES-001 and EDITORIAL-002 remain nonblocking; no new toolkit issue or toolkit edit. No archive, publication, deletion or cleanup. Disk at handoff: about24GiB available; reusable analysis/scratch4KiB.
