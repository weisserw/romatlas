# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 · disassembly active

Input initialized workspace, no checkpoint or inherited leads. Baseline pending.

## Round 1 · pass-001 · incomplete

ROM classification: 100.00% (262151 / 262160 bytes classified; 9 bytes unknown).

23,882 Code, 238,269 other classified. All 1,050 entries have structural
evidence, 105 have labels. Commentary review pending. Of 6,288 distinct
physical ROM fetch starts, 5,680 occurred before any RAM or PC edits on their
respective routes. The union spans 13,054 opcode and operand bytes. 12,404
bytes carry Observed map provenance. Post-map spider captures add starts
inside already classified code and leave the static claims intact. Counts
use analysis/state.json and pass1/results.py. No inherited leads or failed
lead retries. No compatibility claim.

Baseline and pass-001 each validated, generated and rebuilt byte-identically.
See [baseline](baseline-verification.json), [pass-001](pass-001-verification.json),
[map](../maps/pass-001.json), [source](../generated/pass-001/game.asm).
ROM SHA-256 9557237573db52cf71aa871d39fc01b6144bac1e283f0c9f132dcf4da1eaf610.
Internal and exported map SHA-256 e858ecde40d836fac67b35b6fde8ec0b13bc091ac4396fc0d46005e87b4dae4d.
One missing feature, overlapping instruction views, [NES-01](toolkit-issues.md).

### Evidence and routes

- [Scenarios](scenarios.json), [gameplay](gameplay.md), pass1/frames,
  pass1/ready.snap, pass1/rpc.py and play.py retain the recipes and key scene
  evidence. Summary plus contextual fetch starts saved per scenario. No
  aggregate drops or budget stops in those samples. Zero detail capacity
  intentionally drops individual events. An earlier exploratory 160-frame
  traced request reached a 10 s timeout after 38 frames. Reset with shorter
  trace windows for all retained runs. The first neutral replay exposed a
  parameter mismatch, corrected with buttons arrays. Startup through pause,
  projectile and jump inputs and spider room were ordinary controller routes.
  Later environments and cheese room use $04A7 patches before $EEE0. Tom
  appears in the attic. The $C5A2 shortcut shows ending and design credits.
  Independently, changing coordinates in the final room took the real exit
  check at $C17B with computed tile ($1F,$0B) and reached the victory screen.
  Repeated web play added only 40 starts on last sample and none outside known
  code. No natural ending or unobserved mechanics claimed.
- Reset vector $E034 in [0,1,14,15] gave 18 initial static discovery candidates
  before mapper store $E059. RAM $07FA/$07FD are JMP slots set at $E0AE,
  not physical ROM. Fixed banks 14/15 remain in place under low-mode MMC3
  writes. $FF82 maps 0/1 for audio. $FC6A saves R7, reads an inline word,
  maps bank 2 via $FCBF and calls through $19. $E1EA also maps 2 for NMI.
  pass1/flow.py checks fetch address identity. pass1/build.py extends the
  accepted starts with branches, calls, vetted stack and pointer handlers.
  pass1/annotate.py records intervals, contexts and role evidence. These
  construction scripts are historical, not for reapplying to a loaded map.
- $F174 walks inline tile text until $80 and adjusts the continuation through
  $F252. $E4BA consumes one delay byte. $E659 takes a deferred handler word
  called via $04CD, and $A865/$AA8C/$AA8F take screen words. $C2DC and
  $DA16 bound stacked dispatch with $E1 and $D6 thresholds respectively.
  Bank 0 uses six pairs of 22-entry low/high tables whose valid destinations
  read stream cursors and return to the appropriate channel interpreter.
  Repeated $5006 placeholders do not establish targets. Other static slices
  include input waits preserving stack, paired dirty-bit setters beside
  matching scroll loops, and the $CB2C flag guard entering $CB40 or returning.
- Stage bank pairs come from bank 2 $BD5B. $EF4C descriptors consume 58-byte
  headers, +50 supplies $48, +52 supplies $4A. The first points at 14-byte
  bounds and transfer records, FF terminated. $C1A1 reads predicate at +4,
  $FCA0 calls it, carry blocks transfer, $C59C reads the destination at +6.
  The $834D predicate in bank 12 was fetched on the stage 34 decimal test.
  Matched CLC/RTS and $048A carry tests and two extra checks in bank 12
  were isolated across the record domain. Inspected indexed references,
  data-like low-valued arrays, coordinate triples, palette groups, run
  repetitions, bank tails, possible RAM-access and RTS signatures, and
  accepted fetches. No remaining fetched code within data. Generic regions
  make no fine layout or exhaustive consumer claim. Revisit if contradicted.
- Exact residuals, file offset / CPU hex. PRG0 00A9A/8A8A and 00C20/8C10
  contain $2C after loads, immediately before observed three-byte LDA
  alternatives. Unlike BIT overlaps at $9144 and $927A these do not skip a
  whole load. Investigate channel $07D9/DA selection and the unaligned path
  including unofficial $07 before choosing a spanning view. $927A and
  $927B were fetched in pause and artificial art20 respectively. PRG2
  04BDB/ABCB and PRG15 1E913/E903, 1E9DD/E9CD, 1EA8C/EA7C, 1EB58/EB48,
  1F0BE/F0AE, 1FF1C/FF0C are isolated $60 bytes after transfers or returns.
  No direct call targets in decoded code. Check indirect handlers and
  parallel scroll epilogues for alternate entry contracts. An isolated
  opcode and adjacency alone are insufficient. These require further
  redirect investigation after commentary. This is not terminal exhaustion.

| 8 KiB bank | Code | Data incl. header/images | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| PRG 0 | 5121 | 3069 | 8190 | 2 |
| PRG 1 | 0 | 8192 | 8192 | 0 |
| PRG 2 | 4467 | 3724 | 8191 | 1 |
| PRG 3 | 0 | 8192 | 8192 | 0 |
| PRG 4 | 2 | 8190 | 8192 | 0 |
| PRG 5 | 0 | 8192 | 8192 | 0 |
| PRG 6 | 9 | 8183 | 8192 | 0 |
| PRG 7 | 0 | 8192 | 8192 | 0 |
| PRG 8 | 9 | 8183 | 8192 | 0 |
| PRG 9 | 0 | 8192 | 8192 | 0 |
| PRG 10 | 9 | 8183 | 8192 | 0 |
| PRG 11 | 0 | 8192 | 8192 | 0 |
| PRG 12 | 34 | 8158 | 8192 | 0 |
| PRG 13 | 0 | 8192 | 8192 | 0 |
| PRG 14 | 6685 | 1507 | 8192 | 0 |
| PRG 15 | 7546 | 640 | 8186 | 6 |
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

## Round 1 · commentary active

Input pass-001, nine singleton gaps. Coordinator confirmed unique counts and checkpoint. No inherited leads.

## Round 1 · commentary handoff

Input pass-001 and output [commentary](../commentary/progress.md). All
1,050 classified ranges and nine unknowns reviewed, 1,921 unit records.
[Fresh byte-identical rebuild](../commentary/verification.json) and
[reading copy](../commentary/reading-after.asm) complete. Phase-one map and
state unchanged. Representative checks and [redirect questions](../commentary/uncertainties.md)
cover the noise overlaps, seven isolated bytes and a biased bounds pointer.
No lead IDs consumed or produced. Final editorial audit pending.

## Round 1 · redirect active

Coordinator inspected ReadActionToken, DecodeSpawnPosition, StepRasterLine, envelope and unrolled transfer code. Verified StartCreditsMusic and ClipActorTop repairs in the refreshed reading copy. Input pass-001 with current commentary, no prior redirect leads. Nine bytes remain under investigation.

## Round 1 · redirect handoff · pass-001

[Rejection review and exact residual ledger](redirect/r1-overlaps/review.md).
Checked full displaced noise decoding, five music and eleven effect routes,
exact and biased pointers, dispatch tables, direct edges, fetches and
parallel exits. No ready IDs, zero proposed or accepted bytes. Nine
unknowns remain. Group1Entry3's 17 bounds rows fit classified data.
Existing NES-01 applies. No new issue or runtime patches. Coordinator
review pending. Source and state unchanged.

## Round 1 · coordinator rejection review and final acceptance

Accepted [r1-overlaps review](redirect/r1-overlaps/review.md) on pass-001 after inspecting check.py, check.txt, crosscheck.txt, dispatch.txt and the surrounding source. No lead IDs issued. The two intro fallthroughs have a plausible static contract even without command $91 in the sampled repertoire. The displaced $07 continuations break the expected APU effects or stack balance. This leaves a malformed skip and an abandoned fragment competing, with no faithful whole-instruction encoding alongside the observed loads. For all four repeated scroll tails, the alternate dirty-bit setters already return before the extra byte. Copying explains repetition equally for a separator or redundant epilogue. The pickup and health tail jumps and rebound return also end their contracts independently. Checked the direct and biased word hits against their enclosing payloads and actual dispatch targets. No analogous independent entry evidence as for accepted adjacent returns. Neither absence of play nor missing callers alone decided these cases. No concrete discriminating test remains. Terminal incomplete warranted with nine bytes unknown. Editorial acceptance in progress for the bounds refinement and residual notes.

## Round 1 · final editorial handoff · terminal incomplete

Pass-001 retained. [Final commentary audit](../commentary/audit.json) passed
all 1,059 regions and 1,940 units, with byte-identical verification and
a refreshed [reading copy](../commentary/reading-after.asm).
[Editorial findings](../commentary/progress.md) integrate the seventeen
signed bounds and image rows and the redirect rejection evidence. No new
lead IDs, map changes or pending editorial work. Nine unknowns remain.

### Coordinator terminal handoff · round 1 · pass-001

ROM classification: 100.00% (262151 / 262160 bytes classified; 9 bytes unknown).

Terminal incomplete. Physical offsets $00A9A, $00C20, $04BDB, $1E913, $1E9DD, $1EA8C, $1EB58, $1F0BE, $1FF1C. [Lead registry](leads.json) has no ready entries. Reopen on material evidence or a corrected inference against the [rejection review](redirect/r1-overlaps/review.md). Its line numbers refer to the pre-acceptance listing. Use the symbol names and [current commentary](../commentary/progress.md) after final edits.

Both configured store and map validations returned ok. Frozen state and map hashes match pass-001. Final source digest matches audit and verification, reading copy equals current source expansion. All 18 scenarios have local evidence, including 11 assisted routes. One missing feature [NES-01](toolkit-issues.md) limits overlapping instruction views. [Archive options](../archive-options.json) account for all extra Markdown with three retained documents and no disposable Markdown. Game profile checked against gameplay references and toolkit format. No archive or publication performed.

## Round 2 · disassembly handoff · pass-002

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Complete under the user's explicit exception to structural proof for these nine bytes only. A physical coverage scan of the [original state](pass-001-state.json), identical to pass-001, found exactly the authorized [offset,length] pairs including the iNES header in the offset calculation. No overlaps or explicit Unknown regions. Each new map.annotate entry is unlabeled generic Data of unknown meaning, Manual provenance, confidence 0, no execution view. All 1,050 prior regions compare unchanged.

| IDs | Physical pairs in decimal | PRG bank and CPU aliases in hex | Prior ambiguity |
|---|---|---|---|
| 1051–1052 | [2714,1] [3104,1] | 0 · $8A8A $8C10 | Possible malformed BIT overlapping fetched loads or abandoned fragment |
| 1053 | [19419,1] | 2 · $ABCB | Pickup tail jump followed by possible orphan RTS or separator |
| 1054–1057 | [125203,1] [125405,1] [125580,1] [125784,1] | 15 · $E903 $E9CD $EA7C $EB48 | Scroll builders already return. Redundant RTS and copied padding remain plausible |
| 1058–1059 | [127166,1] [130844,1] | 15 · $F0AE $FF0C | Fatal health jump and rebound return leave possible isolated RTS or separators |

The [rejection review](redirect/r1-overlaps/review.md) retains effective bank contexts and the displaced decodes, dispatch, stack and pointer checks. Code versus data remains unresolved by evidence at all nine sites. [NES-01](toolkit-issues.md) still limits overlapping views. No new toolkit issues or [lead IDs](leads.json). Reused all 18 [scenarios](scenarios.json) without replay or new patches.

Annotation coverage totals 1,059 regions, 23,882 Code bytes and 238,278 other bytes including header and images. Provenance totals 249,747 Static, 12,404 Observed and 9 Manual. Execution coverage remains 6,288 physical fetch starts spanning 13,054 bytes including operands, with 5,680 starts on ordinary routes. No new reachability inference.

The header covers 16 classified bytes with zero unknown. Each PRG bank 0–15 and CHR bank 0–15 covers 8,192 classified bytes with zero unknown. Updated Code / other counts are 5,121 / 3,071 in PRG 0, 4,467 / 3,725 in PRG 2 and 7,546 / 646 in PRG 15. All other bank splits match the pass-001 table.

The reloaded state and exported map validated. State, current export and [pass-002 map](../maps/pass-002.json) match SHA-256 0cd891bab6b793336f46937dde59278225506f939367c38ba3aa934a63802188. [Checkpoint verification](pass-002-verification.json) confirmed a byte-identical rebuild of the unchanged input from [fresh source](../generated/pass-002/game.asm). Commentary handoff should preserve the ambiguity and update the nine former gaps against pass-002. Editorial verification remains separate.

## Round 2 · commentary handoff · pass-002

[Current-source review](../commentary/progress.md) complete for all 1,059
regions and 1,940 units. Preserved [round 1](round-1/commentary/progress.md).
The [refreshed listing](../commentary/reading-after.asm) marks nine Manual
Data bytes whose roles remain uncertain. See the pitch paths at 2473 and
2704, column dirty flags at 17966 and mirrored writes at 7412–7537.
[Fresh verification](../commentary/verification.json) passed byte-identically.
No deferred ranges or new leads. Final editorial audit pending.

## Round 2 · redirect handoff · pass-002

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Verified physical coverage against the input size and digest. Pass-002 and
the current map match, with no gaps, overlaps or Unknown entries. All 1,050
prior regions match pass-001. Only the [nine Manual Data exceptions](manual-fallback.md)
fill its complement. The [prior review](redirect/r1-overlaps/review.md)
still applies. Neither the two possible overlapping skips nor the seven
possible returns gained new structural or execution evidence. The
[commentary handoff](../commentary/progress.md) raises no new questions.
[No leads](leads.json) added, updated or ready. Redirect closed under the
authorized exception. Final editorial audit pending.

## Round 2 · coordinator terminal handoff · pass-002

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Complete under the authorized batch exception. Structural evidence covers
262,151 bytes. The [nine Manual Data entries](manual-fallback.md) have
unknown roles and zero confidence. The [round 1 review](redirect/r1-overlaps/review.md)
still applies. No further lead IDs were consumed or produced. One existing
missing feature [NES-01](toolkit-issues.md) limits overlapping views.
No blockers remain for this handoff.

The configured store and map validators passed. The frozen state and map
match [pass-002](../maps/pass-002.json). Confirmed byte identity for the
[checkpoint](pass-002-verification.json) and [final commented assembly](../commentary/verification.json).
The [strict audit](../commentary/audit.json) passed all 1,059 regions and
1,940 units. Independently checked inventory metadata against the current
map, source digest, reading copy expansion and representative algorithms
in the [editorial review](../commentary/progress.md). All 18 prior scenarios
retain their evidence.

[Archive options](../archive-options.json) retain the verified US game
profile, fallback record, original disassembly handoff, redirect plan and
review, and prior commentary conclusions. Only three superseded instruction
copies are omitted among additional Markdown files. No archive, publication,
toolkit modification or cleanup performed.
