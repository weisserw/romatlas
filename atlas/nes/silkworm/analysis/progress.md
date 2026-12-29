# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 · disassembly active

Input is initialized workspace, no prior checkpoint or leads. Baseline pending.

## R1 · Disassembly, incomplete

ROM classification: 99.99% (262121 / 262160 bytes classified; 39 bytes unknown).

39828 code and 222293 non-code bytes. 937 regions with evidence. 86 labels before commentary.

| Storage | Code | Data incl. images and header | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| PRG 0 | 0 | 8192 | 8192 | 0 |
| PRG 1 | 24 | 8168 | 8192 | 0 |
| PRG 2 | 0 | 8192 | 8192 | 0 |
| PRG 3 | 24 | 8168 | 8192 | 0 |
| PRG 4 | 0 | 8192 | 8192 | 0 |
| PRG 5 | 1206 | 6978 | 8184 | 8 |
| PRG 6 | 5178 | 3013 | 8191 | 1 |
| PRG 7 | 1174 | 7018 | 8192 | 0 |
| PRG 8 | 1495 | 6697 | 8192 | 0 |
| PRG 9 | 1519 | 6664 | 8183 | 9 |
| PRG 10 | 3307 | 4885 | 8192 | 0 |
| PRG 11 | 326 | 7851 | 8177 | 15 |
| PRG 12 | 4331 | 3861 | 8192 | 0 |
| PRG 13 | 7466 | 725 | 8191 | 1 |
| PRG 14 | 7335 | 854 | 8189 | 3 |
| PRG 15 | 6443 | 1747 | 8190 | 2 |
| CHR 0 | 0 | 8192 | 8192 | 0 |
| CHR 1 | 0 | 8192 | 8192 | 0 |
| CHR 2 | 0 | 8192 | 8192 | 0 |
| CHR 3 | 0 | 8192 | 8192 | 0 |
| CHR 4 | 0 | 8192 | 8192 | 0 |
| CHR 5 | 0 | 8192 | 8192 | 0 |
| CHR 6 | 0 | 8192 | 8192 | 0 |
| CHR 7 | 0 | 8192 | 8192 | 0 |
| CHR 8 | 0 | 8192 | 8192 | 0 |
| CHR 9 | 0 | 8192 | 8192 | 0 |
| CHR 10 | 0 | 8192 | 8192 | 0 |
| CHR 11 | 0 | 8192 | 8192 | 0 |
| CHR 12 | 0 | 8192 | 8192 | 0 |
| CHR 13 | 0 | 8192 | 8192 | 0 |
| CHR 14 | 0 | 8192 | 8192 | 0 |
| CHR 15 | 0 | 8192 | 8192 | 0 |

Unclassified physical ranges, hex and inclusive

- `0BB95–0BB95`
- `0BC90–0BC96`
- `0D526–0D526`
- `13D97–13D9F`
- `160E9–160F1`
- `161AF–161B4`
- `1ADF3–1ADF3`
- `1C7EB–1C7EB`
- `1C7F4–1C7F4`
- `1C82A–1C82A`
- `1F31C–1F31D`

[Raw baseline](baseline-verification.json) verified once. [pass-001](pass-001-verification.json) verified after map.validate, map.save, map.export and stock validation. Generated [ca65 source](../generated/pass-001/game.asm) rebuilt byte-identically. Internal and exported maps matched exactly at handoff. SHA-256 26b1d7c21ad57fd561fe7bef1c99640476ec7f23d1fffd1d8941eeb6aa27e197 for the [checkpoint map](../maps/pass-001.json). Unchanged input 298a16c212d951fddedbf7f57eab5cf96edc645120800f81d414809cbf328d5d.

New from zero baseline. Header, CHR pattern pages, MMC1 stage records, static 6502 paths with inline movement barriers, observed coverage, repeated sprite/sound/screen resources and displaced instruction copies. [Investigation and residuals](investigation.md). No incoming leads. [Scenarios](scenarios.json) include natural helicopter and jeep play, patched waves 4/8/9, bosses, intermission, game over, continue and end screen. 4499 observed physical opcode starts covering 8977 instruction bytes, of which 3146 starts and 6165 bytes also observed naturally. No claim of natural completion. Split by provenance. The forced boss flag entered a wait, direct mode selection and scene 8 exposed the ending. Additional play did not resolve clipped copies or stray returns. Full source commentary and redirect remain pending. [Toolkit issues](toolkit-issues.md) records one nonblocking input validation gap, no confirmed or suspected bugs.

## Round 1 · commentary active

Disassembly output pass-001 verified and counts cross-checked. No lead IDs consumed or produced. Commentary input pass-001, full review pending.

## R1 · Commentary handoff

Pass-001 commentary complete across all classified source. [Scope](../commentary/progress.md), [review](../commentary/review.json), [source](../commentary/source/game.asm), [reading copy](../commentary/reading-after.asm), [fresh byte-identical verification](../commentary/verification.json). Reviewed all 948 entries including boundary notes for the 39 unknown bytes. Maps and state unchanged. [Questions for redirect](../commentary/uncertainties.md). No incoming or new lead IDs. No deferred classified ranges. Final editorial audit pending.

## Round 1 · redirect active

Input pass-001 with verified Round 1 commentary. No prior lead IDs. Investigate 39 residual bytes.

## Round 1 • redirect handoff

Input pass-001, internal state verified equal to checkpoint. [r1-remnants](redirect/r1-remnants/review.md), [complement and comparisons](redirect/r1-remnants/proof.txt), [jeep trace](redirect/r1-remnants/trace.json), [scenarios](scenarios.json) and [ready leads R1-01 through R1-06](leads.json). Zero accepted this phase. Unchanged 39 unknown, 35 proposed by independent overlay and shifted-copy checks. 0D526, 1ADF3 and 1F31C–1D remain ambiguous after comparing known adjacent returns. Artificial jeep clear confirmed alternate CB99 and ending, already classified storage. Preserve linear listing. No other productive avenue pending. Return batch to disassembly for independent validation. [Toolkit issues](toolkit-issues.md) unchanged, one nonblocking missing feature NES-01, zero suspected or confirmed bugs.

## Round 2 · disassembly active

Input pass-001 and R1-01 through R1-06 for independent review.

## R2 · Disassembly handoff at pass-002, incomplete

ROM classification: 100.00% (262156 / 262160 bytes classified; 4 bytes unknown).

39850 code and 222306 non-code bytes. 947 regions with evidence. 91 labels before commentary.

| Storage | Code | Data incl. images and header | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| PRG 0 | 0 | 8192 | 8192 | 0 |
| PRG 1 | 24 | 8168 | 8192 | 0 |
| PRG 2 | 0 | 8192 | 8192 | 0 |
| PRG 3 | 24 | 8168 | 8192 | 0 |
| PRG 4 | 0 | 8192 | 8192 | 0 |
| PRG 5 | 1206 | 6986 | 8192 | 0 |
| PRG 6 | 5178 | 3013 | 8191 | 1 |
| PRG 7 | 1174 | 7018 | 8192 | 0 |
| PRG 8 | 1495 | 6697 | 8192 | 0 |
| PRG 9 | 1528 | 6664 | 8192 | 0 |
| PRG 10 | 3307 | 4885 | 8192 | 0 |
| PRG 11 | 339 | 7853 | 8192 | 0 |
| PRG 12 | 4331 | 3861 | 8192 | 0 |
| PRG 13 | 7466 | 725 | 8191 | 1 |
| PRG 14 | 7335 | 857 | 8192 | 0 |
| PRG 15 | 6443 | 1747 | 8190 | 2 |
| CHR 0 | 0 | 8192 | 8192 | 0 |
| CHR 1 | 0 | 8192 | 8192 | 0 |
| CHR 2 | 0 | 8192 | 8192 | 0 |
| CHR 3 | 0 | 8192 | 8192 | 0 |
| CHR 4 | 0 | 8192 | 8192 | 0 |
| CHR 5 | 0 | 8192 | 8192 | 0 |
| CHR 6 | 0 | 8192 | 8192 | 0 |
| CHR 7 | 0 | 8192 | 8192 | 0 |
| CHR 8 | 0 | 8192 | 8192 | 0 |
| CHR 9 | 0 | 8192 | 8192 | 0 |
| CHR 10 | 0 | 8192 | 8192 | 0 |
| CHR 11 | 0 | 8192 | 8192 | 0 |
| CHR 12 | 0 | 8192 | 8192 | 0 |
| CHR 13 | 0 | 8192 | 8192 | 0 |
| CHR 14 | 0 | 8192 | 8192 | 0 |
| CHR 15 | 0 | 8192 | 8192 | 0 |

Unclassified physical ranges, hex and inclusive

- `0D526–0D526`
- `1ADF3–1ADF3`
- `1F31C–1F31D`

The percentage rounds up. Added 22 code and 13 non-code bytes at Static confidence 0.97. No new claim of reachability for these ten regions. Effective MMC1 slots and CPU aliases are in [leads](leads.json). [Independent checks](r2/verify.py) compare the original ROM, [prior comparisons](redirect/r1-remnants/proof.txt), the saved [trace](redirect/r1-remnants/trace.json) and [RAM results](redirect/r1-remnants/results.log). Run python3 -B analysis/r2/verify.py for read-only checks. All six leads verified.

- R1-01. 7 Static Data bytes at 0BC90–96 recur at two $200 intervals and exactly replace the Y conversion between aligned renderer spans.
- R1-02. 3 Static Data bytes at 0BB95, 1C7F4 and 1C82A. The renderer matches leave two high operands and a lone opcode at independently bounded cuts.
- R1-03. 1 Static Data byte at 1C7EB. Applying the four mode vector deltas of +9 to $D0FF predicts the surviving $D1. No extra mode inferred.
- R1-04. 9 Static Code bytes at 13D97–9F match two fade suffixes. The displaced branch now points into another instruction, so no intact loop is inferred.
- R1-05. 13 Static Code and 2 Static Data bytes at 160E9–F1 and 161AF–B4. Pose readers stop at $FF. The shifted jeep jump and matching fade sequence support the intact instructions and two clipped endpoints.
- R1-06. 0 new bytes. Artificial jeep clear fetched the $CB99 overlap, BRK via $C106 and $C227, RTI to $CBA2 and ending $9D00. Updated evidence on regions 788, 553 and 452 while preserving linear views and existing provenance.

The R1-06 result supersedes the previous uncertainty over alternate execution. Accepted starts and edges cover the branch through scene reset in [6,7,14,15], with the ending entry in [8,9,14,15]. Preserve ordinary STA and JSR in commentary and explain the overlap. All connected continuations already have regions. [Scenarios](scenarios.json) and [gameplay](gameplay.md) retained, including both vehicles, later waves, encounters, continue, intermission and terminal scenes. Reused saved gameplay without redundant replay or additional RAM edits. Remaining permutations reuse the same dispatchers.

[Residual review](redirect/r1-remnants/review.md) still applies. The writer table end at $9515, four-way arena selector ending at $ADE2 and palette loop exit at $F30B leave $9516, $ADE3 and $F30C–0D outside established flow. Adjacent independently selected RTS examples make a fill inference unsafe, and the opcode alone cannot establish an extra stub. No new discriminator emerged from the shifted copies or alternate clear. Next review the changed boundaries and overlap in commentary. Redirect should revisit the four positions only with a discriminating layout or caller argument.

Restored pass-001. map.validate, map.save and map.export succeeded. [Checkpoint verification](pass-002-verification.json) confirms byte-identical [generated source](../generated/pass-002/game.asm) against unchanged input 298a16c212d951fddedbf7f57eab5cf96edc645120800f81d414809cbf328d5d. Internal state, current export and [pass-002 map](../maps/pass-002.json) match SHA-256 fa73f4224d5507bdd888f806b07ffa944d351fe1b9c9b356b9e6da3ba854d8a0. [Toolkit issues](toolkit-issues.md) unchanged, one nonblocking controller validation gap NES-01, no suspected or confirmed bugs. 21 GiB free before and after, no scratch output.

## Round 2 · commentary active

Input pass-002 and existing Round 1 commentary. Carry forward review, update changed evidence and source.

## Round 2 · redirect active

Input verified pass-002 with reviewed commentary. No pending ready leads from R1. Check remaining four bytes against current evidence.

## Round 2 · redirect handoff, incomplete

[Rejection review](redirect/r2-slots/review.md) and [internal complement](redirect/r2-slots/ledger.txt) for pass-002 fa73f422… confirm 262156/262160 classified. Six prior leads verified, 35 accepted bytes retained. Zero new proposals, accepted bytes or ready leads this pass. Checked alternate MMC1 windows, queue producers, new instruction starts and local ±9 displacement against prior comparisons. No independent entry or distinguishing layout at 0D526 ($9516), 1ADF3 ($ADE3) or 1F31C–1D ($F30C–0D). Stub and residue both fit. Existing gameplay includes the ending and artificial jeep clear. No actionable revised test remains. Current-source commentary and audit passed separately. Coordinator rejection review pending.

## Coordinator handoff · terminal incomplete at pass-002

Round 2 commentary retained pass-002 as input and output with no new leads. [Current commentary](../commentary/progress.md) covers all classified source and explains each unknown interval. [Audit](../commentary/audit.json) and [verification](../commentary/verification.json) passed, with 950 entries and 1387 units reviewed. Reading copy matched the source. R1-01 through R1-06 are verified in [lead history](leads.json). Round 2 redirect returned the same checkpoint without new proposals.

ROM classification: 100.00% (262156 / 262160 bytes classified; 4 bytes unknown).

This rounds up from 99.998474%. [Per-bank counts](r2/counts.md) total 39850 code and 222306 non-code bytes. Revalidated the store and portable map, checked the [verified checkpoint](pass-002-verification.json) and unchanged ROM hash. See [source](../commentary/source/game.asm), [reading copy](../commentary/reading-after.asm) and [remaining uncertainty](../commentary/uncertainties.md). [NES-01](toolkit-issues.md) is a nonblocking missing input validation feature. No suspected or confirmed bugs.

I accept the [rejection review](redirect/r2-slots/review.md). I reproduced the [physical ledger](redirect/r2-slots/ledger.txt), checked the [comparison inventory](redirect/r1-remnants/proof.txt) and inspected the source. Each residual byte is $60. The indirect arena call permits a return stub but the five queue producers select other addresses and an empty queue skips dispatch. The matching second writer has no separator. This leaves 0D526 ambiguous. The four masked reward outcomes each return before 1ADF3. The palette loop exits before 1F31C and 1F31D, and TickResults starts after both. Neither byte of that pair has a distinct role. Other paired returns have independent selection evidence, so repetition does not discriminate padding here. The displaced fragments accepted in Round 2 had matching surrounding instructions or records, absent at these cuts. Literal searches constrain direct and synthetic returns without ruling out computed entries. No changed selector, aligned copy or credible distinguishing experiment remains. Reopen on independent evidence of a slot contract or layout. No natural full-game completion claim. [Scenarios](scenarios.json) distinguish ordinary play from patches, including the artificial jeep ending.

The orchestration has reached its terminal incomplete handoff. No classification success is claimed. [Document choices](../archive-options.json) preserve both rounds' counts, findings and handoffs. Only redundant prior commentary instructions are omitted from additional documents. No archive, cleanup or publication performed.

## Round 3 · pass-003 disassembly handoff

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

The user authorized generic Data of unknown meaning for the exact remaining complement only, capped at ten bytes. Two independent checks of pass-002 confirmed physical offset/length pairs `[[54566,1],[110067,1],[127772,2]]` (hex inclusive 0D526, 1ADF3, 1F31C–1F31D). The [prior review](redirect/r2-slots/review.md) could not distinguish return stubs from residue after the writer table, after reward returns or between palette exit and results entry. Used map.annotate for regions 948–950 with Manual provenance and confidence 0.0. Evidence still supports 262156 bytes (39850 code, 222306 non-code). Four bytes count solely by user exception. No new execution or meaning inferred.

All 947 earlier regions unchanged, six leads remain verified, no new research or play. Loaded, validated, saved and exported. [Per-bank counts and conclusions](r3/conclusions.md) record 8192 classified and zero unknown in every PRG and CHR bank, plus all 16 header bytes. PRG 6, 13 and 15 include 1, 1 and 2 fallback bytes respectively. [Pass-003](../maps/pass-003.json) matches state and current export. [Rebuild verification](pass-003-verification.json) passed byte-for-byte. [NES-01](toolkit-issues.md) unchanged. Commentary should preserve the ambiguity in each new region.

## Round 3 · pass-003 commentary handoff

[Final editorial review](../commentary/progress.md) covers 950 entries and 1387 units. Preserved [Round 2](round-2/commentary/), retained 947 unchanged entries and revised the three [source](../commentary/source/game.asm) notes at lines 3440, 14307 and 24007. Four Manual Data bytes count by exception alone. Their roles remain [unresolved](../commentary/uncertainties.md). No new leads or deferred work. [Verification](../commentary/verification.json) and [audit](../commentary/audit.json) passed byte-identically. Refreshed and checked the [reading copy](../commentary/reading-after.asm).

## Round 3 · terminal redirect handoff

Input and output [pass-003](../maps/pass-003.json) unchanged. Sorted physical intervals cover 262160/262160 bytes with zero gaps or overlaps. All 947 prior regions match pass-002. Evidence supports 262156 bytes. Only the user exception counts the four [Manual Data bytes](r3/conclusions.md) at 0D526, 1ADF3 and 1F31C–1F31D.

The [prior rejection](redirect/r2-slots/review.md) still applies. The writer pointers, reward exits and palette return bound the gaps in established flow without distinguishing spare return stubs from residue. The [updated source](../commentary/source/game.asm) preserves that uncertainty. All six [leads](leads.json) remain verified. No pending leads, new proposals, experiments or map changes in redirect.

## Round 3 · coordinator terminal handoff under the batch exception

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

[Pass-003](../maps/pass-003.json) is ready for archive under the authorized exception. Evidence covers 262156 bytes. Only the four bytes at decimal offset/length pairs `[[54566,1],[110067,1],[127772,2]]` count as Manual Data by user authorization. The [retained conclusions](r3/conclusions.md) explain why return stubs and residue remain possible. No new proof, changed gameplay claim or pending [lead](leads.json). The pass-002 rejection review stands.

Verified the unchanged input digest, all 947 prior regions, exact additional coverage, store and portable map validation, [checkpoint rebuild](pass-003-verification.json), frozen baseline equality and [source](../commentary/source/game.asm) changes. Repeated the [strict audit](../commentary/audit.json) with [byte-identical verification](../commentary/verification.json) and checked the refreshed [reading copy](../commentary/reading-after.asm). All 950 regions and 1387 units reviewed. [NES-01](toolkit-issues.md) remains a nonblocking missing feature. No confirmed or suspected bugs. 21 GiB free and no scratch directory.

Checked scripts/archive.py document selection and [archive options](../archive-options.json). Preserved prior handoffs, conclusions, fallback record and the Silkworm profile. Confirmed the US release year with [NesCartDB](https://nescartdb.com/profile/view/1257/silkworm) and two-player roles with the [NES manual](https://www.digitpress.com/library/manuals/nes/Silkworm.pdf#page=5). Only redundant historical instruction copies are marked for omission. No archive, cleanup, toolkit change or publication performed.
