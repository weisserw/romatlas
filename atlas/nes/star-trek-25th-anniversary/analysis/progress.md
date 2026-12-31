# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly active
Input initialized state, no prior checkpoint or leads.

Baseline verified by run.py inspect and baseline, same SHA-256 as workspace, maps/baseline.json and analysis/baseline-verification.json. Mapper 4, 32 physical 8 KiB PRG banks plus CHR. Header at 0..15, vectors 0x4000a..f map to $c00f/$ff72/$c367 with reset slots [0,1,30,31]. Static discovery analysis/vectors.json stops at RAM-indirect jumps and mapper IRQ write. Tracing selected frame windows with zero detail capacity and inspecting execution roots. Exploratory 10s trace timeout at 25 frames discarded and reset for recorded routes.

### Round 1 disassembly handoff — incomplete
ROM classification: 84.65% (443821 / 524304 bytes classified; 80483 bytes unknown).

R1-V/F/D verified structural slices, R1-G partial gameplay (see investigation.md). No submitted leads. 50,743 code bytes, 393,078 non-code incl. header and CHR, 169 unresolved intervals in r1-unknown.json. All 1,336 regions have evidence and all code has execution views. 67 labels, commentary and editorial review outstanding. Static structure beyond sampled fetches does not prove use. Observed map subset 18,498 bytes in 811 regions. Execution samples include 3,185,913 instruction events and 9,028 distinct physical PRG opcode offsets (2,160 normal, 8,463 artificial, 6,868 artificial-only). Detail intentionally discarded (capacity zero), zero aggregate drops, no retained run timed out. Alternate entry overlaps recorded separately. scenarios.json and gameplay.md cover natural title, keyboard, new-game log, patched Iotia continuation, four away landscapes, crew interaction, navigation, warp and ending to reset. No hostile encounter verified. See investigation.md for redirect priorities on mixed script banks, sound, far calls and battle setup.

Verified map.validate, map.save analysis/state.json and map.export maps/current.json, equal to maps/pass-001.json. python3 run.py checkpoint pass-001 validated and rebuilt generated/pass-001/game.asm byte-identically. See analysis/pass-001-verification.json, map SHA-256 91b8ef45849ef595419217215195472cd808390453b8d9623d47f1a2ce57cc41. [Toolkit report](toolkit-issues.md) — no toolkit issues found. No blockers for commentary or redirect.

| PRG bank | Code | Data | Unknown |
|---|---:|---:|---:|
| 0 | 2 | 2925 | 5265 |
| 1 | 0 | 1982 | 6210 |
| 2 | 1 | 70 | 8121 |
| 3 | 0 | 8192 | 0 |
| 4 | 209 | 0 | 7983 |
| 5 | 0 | 8192 | 0 |
| 6 | 0 | 8192 | 0 |
| 7 | 2 | 954 | 7236 |
| 8 | 64 | 132 | 7996 |
| 9 | 6991 | 80 | 1121 |
| 10 | 612 | 63 | 7517 |
| 11 | 0 | 8192 | 0 |
| 12 | 0 | 8192 | 0 |
| 13 | 4401 | 128 | 3663 |
| 14 | 0 | 8192 | 0 |
| 15 | 0 | 8192 | 0 |
| 16 | 1362 | 0 | 6830 |
| 17 | 0 | 8192 | 0 |
| 18 | 0 | 8192 | 0 |
| 19 | 0 | 8192 | 0 |
| 20 | 0 | 8192 | 0 |
| 21 | 0 | 8192 | 0 |
| 22 | 0 | 8192 | 0 |
| 23 | 0 | 8192 | 0 |
| 24 | 0 | 8192 | 0 |
| 25 | 5097 | 492 | 2603 |
| 26 | 1006 | 132 | 7054 |
| 27 | 6811 | 155 | 1226 |
| 28 | 6890 | 480 | 822 |
| 29 | 6438 | 287 | 1467 |
| 30 | 7303 | 19 | 870 |
| 31 | 3554 | 139 | 4499 |
| Header | 0 | 16 | 0 |
| CHR banks 0–31 each | 0 | 8192 | 0 |

## Round 1 — commentary active
Input pass-001 verified, R1-V/F/D/G reported. Coordinator confirmed unique counts and current map digest.

### Round 1 commentary handoff

Reviewed all current-source entries from pass-001. Named and documented 50,743 code bytes, covered 393,078 classified non-code bytes and added local uncertainty notes to the 169 remaining gaps. The 1,505 scaffold entries remain unchanged in extent and have 1,507 unit records. [Commentary progress and reading checks](../commentary/progress.md), [redirect questions](../commentary/uncertainties.md), [fresh verification](../commentary/verification.json). Rebuild byte-identical, reading-after.asm refreshed. Examples include the two text formats at game.asm lines 2830 and 7886, the script and animation dispatch at 29055 and 31141 and the fixed-bank boundary at 30082–30103. Banked lookups describe established access roles, with some actor fields and script meanings still uncertain. No known pending readability ranges. Final editorial acceptance remains pending. No map changes or new gameplay claims. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 1 — redirect active
Input pass-001 with verified commentary d59d2449. Coordinator checked packed dialogue, actor dispatch, sprite commands and exit bounds in reading copy, including corrected SkipMissedExit. No pending lead IDs from commentary.

### Round 1 redirect r1a handoff to disassembly

Unchanged pass-001 map 91b8ef45, commentary gate met. ROM classification: 84.65% (443821 / 524304 bytes classified; 80483 bytes unknown). [169 exact gaps](redirect/r1a/ledger.json), [research](redirect/r1a/report.md), [ready leads](leads.json) R1-S/F/B/A. Extended direct traversal with dispatch contracts, argument setup, inline script calls, packed text and audio checks. Proposed 19,529 native bytes, 11 BIT prefixes needing an alternate entry representation, and 60,935 non-code bytes. Eight isolated RTS remain ambiguous. No bytes accepted in redirect. Artificial contact and firing route adds samples of 747 candidate opcode starts. [Gameplay](gameplay.md#redirect-r1a-artificial-encounter-and-combat). No terminal decision or map, source or toolkit change. [Toolkit report](toolkit-issues.md) — no new issues found.

## Round 2 — disassembly active
Input pass-001 and r1a R1-S/F/B/A. R1-F here refers to redirect fixed handlers, distinct from the older pass-001 flow record.

### Round 2 disassembly handoff — incomplete
ROM classification: 100.00% (524296 / 524304 bytes classified; 8 bytes unknown).

R1-S +53,988, R1-F +5,364, R1-B +14,293, R1-A +6,830 verified. 70,283 code and 454,013 non-code bytes. All 1,788 regions have evidence, all code has CPU views, 228 labels. [Review and residual tests](investigation.md#round-2-disassembly--pass-002), [eight isolated returns](r2-unknown.json), [alternate entries](r2-overlap.json). Commentary and editorial review of updated source pending.

Reused [routes](scenarios.json) through four away scenes, warp, patched ending to reset and artificial encounter through firing. Unique physical opcode samples 10,446 combined, 2,160 normal and 9,881 artificial including overlap, 747 new code starts corroborated by combat. No replay or new patches. All gains Static. Canonical Observed subset 18,484 bytes after moving seven alternate two-byte fetches into BIT operands. Previous observations retained by reference. Boss identity and victory unresolved.

Loaded state from pass-001, annotated via map.annotate, map.validate, map.save and map.export succeeded. Internal state and current.json equal [pass-002](../maps/pass-002.json), SHA-256 80571c808cd35fd8d847393e99f8b165544dd6e35151d9e5b9dcc4f975535e61. python3 run.py checkpoint pass-002 generated and rebuilt byte-identically, [verification](pass-002-verification.json). [Toolkit report](toolkit-issues.md) — no toolkit issues found.

| PRG bank | Code | Non-code | Unknown |
|---|---:|---:|---:|
| 0 | 851 | 7341 | 0 |
| 1 | 962 | 7230 | 0 |
| 2 | 163 | 8029 | 0 |
| 3 | 0 | 8192 | 0 |
| 4 | 883 | 7309 | 0 |
| 5 | 0 | 8192 | 0 |
| 6 | 0 | 8192 | 0 |
| 7 | 126 | 8066 | 0 |
| 8 | 276 | 7916 | 0 |
| 9 | 7309 | 883 | 0 |
| 10 | 2052 | 6140 | 0 |
| 11 | 0 | 8192 | 0 |
| 12 | 0 | 8192 | 0 |
| 13 | 6482 | 1707 | 3 |
| 14 | 0 | 8192 | 0 |
| 15 | 0 | 8192 | 0 |
| 16 | 1408 | 6784 | 0 |
| 17 | 0 | 8192 | 0 |
| 18 | 0 | 8192 | 0 |
| 19 | 0 | 8192 | 0 |
| 20 | 0 | 8192 | 0 |
| 21 | 0 | 8192 | 0 |
| 22 | 0 | 8192 | 0 |
| 23 | 0 | 8192 | 0 |
| 24 | 0 | 8192 | 0 |
| 25 | 6880 | 1312 | 0 |
| 26 | 7090 | 1102 | 0 |
| 27 | 6957 | 1235 | 0 |
| 28 | 7067 | 1125 | 0 |
| 29 | 7244 | 948 | 0 |
| 30 | 7698 | 492 | 2 |
| 31 | 6835 | 1354 | 3 |
| Header | 0 | 16 | 0 |
| CHR 0–31 each | 0 | 8192 | 0 |

## Round 2 — commentary active
Input pass-002 verified, 8 unknown. Coordinator confirmed counts and map digest.

## Round 2 commentary handoff

Pass-002, 524,296 classified and eight unknown. Preserved the full prior commentary in analysis/round-1/commentary. All 1,796 current regions and 2,305 units reviewed, covering 70,283 code and 454,013 non-code bytes plus notes for eight ambiguous returns. No pending readability ranges. [Reading checks and examples](../commentary/progress.md), [limitations and redirect question](../commentary/uncertainties.md), [byte-identical verification](../commentary/verification.json). Updated reading copy. Representative game.asm lines 1040 and 1181 cover steering and point scoring, 19576–19727 projectile interpolation, 20594 and 21010 battle initialization and action dispatch, 45777 the overlapping panel service entries. Some internal resource boundaries, script uses and shield effects remain uncertain. Map and state unchanged. Final editorial acceptance pending. [Toolkit report](toolkit-issues.md) — no new issues found.

## Round 2 — redirect active
Input pass-002 and verified commentary 6887f218. Coordinator inspected combat, rear shield and service dispatch. No pending readability ranges.

## Round 2 redirect r2a — incomplete

[Pass-002](../maps/pass-002.json) 80571c808cd35fd8d847393e99f8b165544dd6e35151d9e5b9dcc4f975535e61. [Exact complement and comparison evidence](redirect/r2a/ledger.json), [rejection review](redirect/r2a/report.md). Extended direct checks to split and biased vectors, synthetic stack returns, inline transfers and comparative epilogues. Eight isolated bytes remain structurally ambiguous. No ready leads, 0 proposed and 0 accepted. Coordinator review pending.

## Coordinator rejection review and final acceptance in progress

Accepted [r2a review](redirect/r2a/report.md) after comparing [primary windows and targets](redirect/r2a/ledger.json), test.py and current assembly. Panel 13:$804E lies outside the last complete word and before the first handler. That bounds one byte without determining its role. In the three return clusters the adjacent RTS cannot fall through. The independent branch or vector evidence for its neighbors does not extend to the extra byte. Comparative returns at 0:$8202 and 7:$82C6 have observed fetches and 8:$8283 has a scene hook. No such constraint, structural slot or one-byte data convention covers these three. For the four post-jump cases the destinations return directly and other jumps to the same services usually precede different instructions (only 2/31 for SkipActorWord have this suffix). This rules out a required epilogue while leaving optional stubs plausible. No bounded non-code run crosses the gaps. Split tables, inline transfers and synthetic return addresses in the ledger supply no discriminating entry. This judgement concerns structural ambiguity, with no requirement for live play. No corrected inference or actionable lead remains. Terminal incomplete on pass-002 subject to editorial and verification checks.

## Terminal handoff — round 2, incomplete

ROM classification: 100.00% (524296 / 524304 bytes classified; 8 bytes unknown).

Rounded only. Physical offsets $1A05E, $1B8F9, $1BC58, $3C4B2, $3D2F0, $3F3B3, $3FAB8, $3FCC2 remain unknown. See [rejection review](redirect/r2a/report.md) and [lead history](leads.json). R1-S/F/B/A verified in pass-002, none pending. The 10,446 sampled opcode starts include artificial runs. Separate boss identity and victory remain unverified.

Validated the internal store and portable map with the configured binary. Both match frozen commentary inputs and [pass-002](pass-002-verification.json). Independent checkpoint rebuild and [final commentary verification](../commentary/verification.json) were byte-identical. [Editorial acceptance](../commentary/editorial-audit.md) and [audit](../commentary/audit.json) cover 1,796 regions and 2,305 units. [Reading copy](../commentary/reading-after.asm) refreshed. No toolkit issues found, see [report](toolkit-issues.md). [Archive options](../archive-options.json) preserve final and historical conclusions. Only superseded copies of instructions are excluded from additional documents. No archive or publication performed.

## Round 3 disassembly handoff — pass-003

ROM classification: 100.00% (524304 / 524304 bytes classified; 0 bytes unknown).

This count includes the user's batch exception. Evidence supports 524,296 bytes (70,283 code and 454,013 non-code). Eight bytes are generic Manual Data of unknown meaning, bringing mapped non-code to 454,021. The exact incoming physical [offset, length] complement was `[[106590,1],[112889,1],[113752,1],[246962,1],[250608,1],[258995,1],[260792,1],[261314,1]]`. It matched the authorized list and was below the ten-byte cap. No other changes to regions.

The panel boundary, three adjacent return clusters and four tail jumps leave an optional RTS versus spacer unresolved. The user explicitly authorized fallback without structural proof only for these eight bytes. [Fallback record](fallback.md) links the prior review, state backup and exact contexts. All four [leads](leads.json) remain verified, r2a supplied none. No new research, gameplay or reachability claims. The historical 10,446 sampled opcode starts include artificial scenarios.

Each PRG bank 0–31 and CHR bank 0–31 has 8,192 classified and zero unknown. PRG 13, 30 and 31 include 3, 2 and 3 manual fallback bytes respectively. Header 16 classified and zero unknown. Internal validation and portable map validation passed. [Pass-003](../maps/pass-003.json), current map and state share SHA-256 `92c54e23d009290bc10f44ab01d80e4501bc1bfc8ac0154b4546038cefdc80e6`. [Rebuild](pass-003-verification.json) byte-identical to unchanged input. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Commentary should retain the eight uncertainties in the current reading copy.

## Round 3 commentary handoff

All pass-003 source reviewed, including the eight user-authorized Manual Data bytes of unknown meaning. 524,304 mapped bytes, 524,296 evidence-backed, 1,796 reviewed regions and 2,305 reviewed units. No deferred readability ranges or new structural leads. Preserved [round 2](round-2/commentary/). [Reading checks and examples](../commentary/progress.md) trace chart bounds, portrait displacements, transport beam parity, palette patches and grid clipping. [Uncertainties](../commentary/uncertainties.md) retain the fallback distinction. [Byte-identical rebuild](../commentary/verification.json) passed and [reading copy](../commentary/reading-after.asm) refreshed. No new toolkit issues. Final editorial acceptance pending.

## Round 3 redirect handoff — terminal review

[Pass-003](../maps/pass-003.json) (`92c54e23`) maps 524,304 bytes. Evidence supports 524,296. The eight [Manual Data exceptions](fallback.md) retain unknown meaning. The [commentary review](../commentary/uncertainties.md) leaves the [r2a conclusion](redirect/r2a/report.md) intact. Neither neighboring entries nor tail jumps distinguish returns from spacers. An independent entry or layout rule, or a fetch in matching bank context, could change that conclusion.

All four [leads](leads.json) remain verified. None ready, added or updated. [Scenarios](scenarios.json) include ending credits and artificial hostile contact through firing. Separate boss identity and victory remain unverified, with no supported link to the eight bytes. No new investigation or gameplay attempt. Proceed to final audit.

## Round 3 terminal handoff — complete under the authorized exception

ROM classification: 100.00% (524304 / 524304 bytes classified; 0 bytes unknown).

Pass-003 is fully mapped under the user exception. Structural evidence covers 524,296 bytes. The [eight Manual Data entries](fallback.md) have unknown meaning and zero confidence. Their code-versus-data distinction remains unresolved. All 1,788 earlier annotations match pass-002. No [leads](leads.json) consumed or produced this round. The [r2a rejection review](redirect/r2a/report.md) remains applicable. The prior artificial scenarios establish neither natural victory nor a separate boss encounter.

Validated the store and portable map with the configured binary. Both match the frozen inputs and [pass-003](pass-003-verification.json). Independently reverified the checkpoint. The [strict audit](../commentary/audit.json) passed for 1,796 regions and 2,305 units. The [commented source](../commentary/source/game.asm) rebuilt [byte for byte](../commentary/verification.json) against the original ROM. Confirmed the [reading copy](../commentary/reading-after.asm) matches the expanded source. [Final editorial checks](../commentary/editorial-audit.md) include resource decoding, beam parity and sprite clipping. No pending ranges. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

Checked [archive options](../archive-options.json) against the document-selection contract and [release sources](gameplay.md#us-release-metadata). All 25 Markdown files accounted for, including nine additional retained documents and six superseded instruction copies marked for omission. The fallback record and earlier handoffs are selected. No archive, cleanup or publication performed.
