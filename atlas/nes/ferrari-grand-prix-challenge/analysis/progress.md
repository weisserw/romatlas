# Disassembly progress

Workspace initialized. Baseline created in round 1 (maps/baseline.json, generated/baseline, analysis/baseline-verification.json: byte_identical true).

## Coordinator log

Coordinator: goal.md workflow (disassembly -> commentary -> redirect, repeated while ready leads exist).
Phase handoffs live in analysis/handoffs/round-NNN-<phase>.md (written by each worker).

| Round | Phase | Status | Input checkpoint | Output checkpoint | Handoff | Notes |
|---|---|---|---|---|---|---|
| 1 | disassembly | done (incomplete) | baseline | pass-001c (verified) | analysis/handoffs/round-001-disassembly.md | 63.49% (166440/262160; U=95720); leads produced L-001..L-009 |
| 1 | commentary | done (complete readability; verified byte-identical) | pass-001c | pass-001c (source in commentary/) | analysis/handoffs/round-001-commentary.md | L-002 race-end recipe refined |
| 1 | redirect | done (next: disassembly) | pass-001c | pass-001c (records only) | analysis/handoffs/round-001-redirect.md | attempt r1-a resumed; consumed L-002, L-007; updated L-001, L-004, L-005, L-006; produced L-010..L-015 (~87.9 KiB proposed, 7,850 B residual) |
| 2 | disassembly | done (incomplete: 3 bytes unknown) | pass-001c | pass-002 (verified; intermediate pass-002a) | analysis/handoffs/round-002-disassembly.md | 100.00% (262157/262160; U=3); consumed L-001, L-004, L-005, L-008, L-009, L-010..L-015; produced L-016, L-017; none rejected |
| 2 | commentary | done (complete readability; verified byte-identical) | pass-002 | pass-002 (source in commentary/) | analysis/handoffs/round-002-commentary.md | round-1 commentary preserved in analysis/round-1/; screens 5/9/11/17-20 and RaceEndReason 2-4 identified from texts |
| 2 | redirect | done (next: disassembly) | pass-002 | pass-002 (records only) | analysis/handoffs/round-002-redirect.md | attempt r2-a; L-016 split: $8095 and $C095 ready (Code/Static), $86DC stays unknown (rejection review); L-003 and L-017 verified; L-018 produced (provenance upgrade from the password session) |
| 3 | disassembly | done (incomplete: 1 byte unknown) | pass-002 | pass-003 (verified) | analysis/handoffs/round-003-disassembly.md | 100.00% (262159/262160; U=1); consumed L-016 ($8095 b12, $C095 accepted Code/Static; $86DC split to L-019 blocked), L-018 (7 regions Observed, 9 partial stay Static); none rejected |
| 3 | commentary | done (complete readability; verified byte-identical) | pass-003 | pass-003 (source in commentary/) | analysis/handoffs/round-003-commentary.md | round-2 commentary preserved in analysis/round-2/; new bytes ResetStubCopy16k_6_OldRts, ColdStartNop commented; L-019 note |
| 3 | redirect | done (terminal incomplete) | pass-003 | pass-003 (records only) | analysis/handoffs/round-003-redirect.md | attempt r3-a; L-019 ($86DC) corrected-inference tests (split/RTS-trick tables, immediate vectors, branches from any byte, entry paths/RAM code) all negative; rejection review updated; 1 byte unknown |
| 3 | final-acceptance | done (editorial audit accepted; classification still incomplete) | pass-003 | pass-003 (source in commentary/; audit.json) | analysis/handoffs/round-003-final-acceptance.md | `commentary.py audit` ok, byte_identical true, 889 entries/1003 units reviewed; 129 table labels, PRG_BANK1 rename, certainty wording fixes; 1 byte unknown (L-019) |

## Round 1 disassembly pass (2026-12-10)

ROM classification: 63.49% (166440 / 262160 bytes classified; 95720 bytes unknown).

Status: incomplete (easy-gain pass). Checkpoint: pass-001c (maps/pass-001c.json; generated/pass-001c;
analysis/pass-001c-verification.json: ok true, byte_identical true, map sha256 8136d16b...).
Internal store analysis/state.json and maps/current.json equal maps/pass-001c.json; map.validate ok.

Per-bank counts (bytes; from the internal map, scratch stats tool analysis/tools/round1/stats.py):
```
ROM classification: 63.49% (166440 / 262160 bytes classified; 95720 bytes unknown).
header (0, 16, 0, 0)
PRG8K  0 file 00010 code   322 data   160 unknown  7710
PRG8K  1 file 02010 code  1632 data   169 unknown  6391
PRG8K  2 file 04010 code   293 data  1812 unknown  6087
PRG8K  3 file 06010 code  3767 data   837 unknown  3588
PRG8K  4 file 08010 code  3593 data  1013 unknown  3586
PRG8K  5 file 0a010 code  1118 data   913 unknown  6161
PRG8K  6 file 0c010 code  2105 data  1391 unknown  4696
PRG8K  7 file 0e010 code  1394 data   915 unknown  5883
PRG8K  8 file 10010 code   149 data     0 unknown  8043
PRG8K  9 file 12010 code     0 data     6 unknown  8186
PRG8K 10 file 14010 code   308 data   122 unknown  7762
PRG8K 11 file 16010 code     0 data   212 unknown  7980
PRG8K 12 file 18010 code  2331 data     0 unknown  5861
PRG8K 13 file 1a010 code  1031 data   128 unknown  7033
PRG8K 14 file 1c010 code  4587 data    58 unknown  3547
PRG8K 15 file 1e010 code  4980 data     6 unknown  3206
CHR image 131072 unknown 0
regions 642 by provenance {'Observed': 16013, 'Static': 150427, 'Manual': 0}
```
Totals: code 27,610 (Observed 16,013; Static 11,597), data 7,758 (header 16, vectors 48, state
table 58, counted tables ~1,018, uniform runs 6,680 ...), CHR Image 131,072, unknown 95,720 (PRG only).
Execution coverage (separate metric): 6,931 distinct ROM opcode addresses observed in 5,440 traced frames.

Evidence: traced routes R1-T1/R1-T2 (analysis/scenarios.json), snapshots analysis/snapshots/,
observed roots/edges analysis/evidence/r1-observed-roots-edges.json.gz, tracer proposals
analysis/evidence/r1-code-proposals.json.gz, frames analysis/evidence/r1-frames/, tools
analysis/tools/round1/ (run from a scratch dir with the RPC daemon; paths in route scripts are
relative to that dir). Method and corrections: analysis/investigation.md#round-1.

Leads: none consumed (fresh workspace); produced L-001..L-009 (analysis/leads.json).
Gameplay: title, mode select, options, transmission, name entry, restart-code screen, practice
lap select, round 1 / 4 / 6 intros, qualifying races (rounds 1, 4 and the $0358=$0F later round) visited;
race finish/standings/ending not reached (L-002).
Toolkit: 2 confirmed bugs (TK-001 input params, TK-002 discover params), 3 missing features
(TK-003 MMC1 static discovery stops at JSR, TK-004 tracing ~10x slowdown, TK-005 RAM code images);
see analysis/toolkit-issues.md. No blockers.

## Round 1 commentary phase (2026-12-10)

Status: complete (current-source readability); classification unchanged at 63.49%
(166440 / 262160; 95720 unknown). Baseline pass-001c, commentary workspace prepared with
scripts/commentary.py prepare. All 451 code regions / 159 data / 32 CHR / 172 unclassified
ranges carry names, routine comments or boundary notes. There are 417 descriptive global
labels, 335 RAM symbols and 45 constants, and review.json has all 814 entries reviewed with
321 units. Fresh `commentary.py verify`: ok, byte_identical true; reading copy refreshed.
Source is built from commentary/notes via commentary/tools/annotate.py.
Key finding for L-002: the race ends after the 6th lap (RaceEndReason $72=1 -> state 14).
Handoff: analysis/handoffs/round-001-commentary.md. No new toolkit issues.

## Round 1 redirect (2026-12-14, attempt analysis/redirect/r1-a)

Status: complete; recommendation: next disassembly. Input checkpoint pass-001c (unchanged; redirect wrote
records only). Classification unchanged: 63.49% (166440 / 262160; 95720 unknown).
Resumed the interrupted r1-a attempt without replaying its traced route (race finish -> results/standings
-> season ending -> attract demo, retire, not-qualified, practice, pit; all from RAM-patched snapshots).
Session 2 used static analysis only: it extended code statically from the observed handlers, collected
references from classified code, checked smoothness, even-bit noise and duplicates, and computed the
proposal byte sets with conflict checks (analysis/redirect/r1-a/tools, evidence/r1a-proposals.json).
Proposals (not yet accepted): L-010 code 2,568 B; L-004 tables 421; L-012 421; generic data L-001 16,229,
L-011 25,741, L-013 17,341, L-014 17,303, L-015 7,846. Residual 7,850 B.
Handoff: analysis/handoffs/round-001-redirect.md. No new toolkit issues.

## Round 2 disassembly pass (2026-12-14)

ROM classification: 100.00% (262157 / 262160 bytes classified; 3 bytes unknown).

Status: **incomplete.** 3 bytes are still unknown, so this does not establish completion.
- Checkpoint: **pass-002** (maps/pass-002.json, generated/pass-002, analysis/pass-002-verification.json).
  Verification: ok true, byte_identical true, map sha256 8516c2a3...; generate diagnostics are empty.
- analysis/state.json and maps/current.json match pass-002, and map.validate is ok.
- Intermediate checkpoint pass-002a (97.01%, also verified) was taken after batch 1.
- The input ROM is unchanged (run.py checks its sha256).

Per-bank counts (bytes; analysis/tools/round1/stats.py maps/pass-002.json, saved to
analysis/evidence/r2-stats.txt):
```
ROM classification: 100.00% (262157 / 262160 bytes classified; 3 bytes unknown).
header (0, 16, 0, 0)
PRG8K  0 file 00010 code   322 data  7870 unknown     0
PRG8K  1 file 02010 code  1632 data  6560 unknown     0
PRG8K  2 file 04010 code   293 data  7899 unknown     0
PRG8K  3 file 06010 code  3779 data  4413 unknown     0
PRG8K  4 file 08010 code  4474 data  3718 unknown     0
PRG8K  5 file 0a010 code  2368 data  5824 unknown     0
PRG8K  6 file 0c010 code  2532 data  5660 unknown     0
PRG8K  7 file 0e010 code  1409 data  6783 unknown     0
PRG8K  8 file 10010 code   149 data  8043 unknown     0
PRG8K  9 file 12010 code     0 data  8192 unknown     0
PRG8K 10 file 14010 code   308 data  7884 unknown     0
PRG8K 11 file 16010 code     0 data  8192 unknown     0
PRG8K 12 file 18010 code  2336 data  5854 unknown     2
PRG8K 13 file 1a010 code  1031 data  7161 unknown     0
PRG8K 14 file 1c010 code  4646 data  3545 unknown     1
PRG8K 15 file 1e010 code  5432 data  2760 unknown     0
CHR image 131072 unknown 0
regions 886 by provenance {'Observed': 18428, 'Static': 243729, 'Manual': 0}
```
Totals:
- Code: 30,711 bytes (Observed 18,428; Static 12,283).
- Data: 100,374 bytes (16 of them are the header).
- CHR: 131,072 bytes of Image.
- Unknown: 3 bytes (bank 12 $8095 and $86DC; fixed bank $C095).

Execution coverage is a separate metric and is unchanged from the saved round-1 and r1-a traces. No new
emulator runs were made.

Evidence and method: analysis/investigation.md#round-2-disassembly-2026-12-14. Tools are in
analysis/tools/round2/.

Leads (analysis/leads.json):
- Verified/consumed: L-001, L-004, L-005, L-008 (automated review), L-009 (narrowed claim, Data upload
  image), and L-010 to L-015.
- Produced: L-016 (the 3 ambiguous bytes) and L-017 (reachability of static fragments that have no caller).
- None rejected. L-003 deferred: it gates no unknown byte.

Gameplay: no new runs. The progression milestones (race end, results, standings, ending, attract, practice,
pit) were already visited, and no remaining unknown byte depends on gameplay (scenarios.json R2-REVIEW).

Toolkit: no new toolkit issues found. TK-005 was re-confirmed: uploaded views are still rejected. See
analysis/toolkit-issues.md.

## Round 2 commentary phase (2026-12-14)

Classification (unchanged by this phase): 100.00% (262157 / 262160; 3 unknown bytes, L-016).
Baseline pass-002 (sha256 8516c2a3...). The complete round-1 commentary was preserved in
analysis/round-1/commentary/ before `commentary.py prepare` made the fresh baseline; names,
comments and review were carried by physical bank:cpu keys (commentary/notes) and rebuilt with
commentary/tools/annotate.py. Readability scope: all 522 code regions, 332 data regions, 32 CHR
units and the 3 unknown bytes. review.json: 889 scaffold entries reviewed, 872 units;
editorial_audit pending. Fresh `commentary.py verify`: ok, byte_identical true; reading copy
refreshed. Handoff: analysis/handoffs/round-002-commentary.md. No new toolkit issues.

## Round 2 redirect (2026-12-14, attempt analysis/redirect/r2-a)
- **Input and changes.** Input was pass-002 (sha256 8516c2a3...; 100.00%, 3 bytes unknown). Only records changed: the map, state, source, ROM and binary are untouched.
- **L-016 method.** The method compared the reset stubs across banks and the stale bank-8 image, took bit statistics of the bank-12 fill, scanned the ROM for `JMP; $60` conventions, scanned for indexed readers and checked the fetch sets.
- **L-016 outcomes, byte by byte:**
  - Bank 12 $8095: proposed as Code/Static, an unreachable RTS left at the end of an older revision of the stub include (confidence 0.6, Padding as the fallback).
  - $C095: proposed as Code/Static, a NOP that is skipped (confidence 0.65). It is the reset JMP target in the older layout.
  - Bank 12 $86DC: remains ambiguous; rejection review in the handoff.
- **L-003 verified.** Restart codes were typed with ordinary input on the grid (alphabet `4BCD7FGH8JKLMN9PQRST6VWX5Z`). Monaco went to round 4 and the final code to Australia round 16 (scenarios R2A-PASSWORD).
- **L-018 produced.** In that session, 16 Code/Static regions had observed fetches.
- **L-017.** There are no fetches in any saved session. It is closed as a wording item only.
- **Tools and evidence:** analysis/redirect/r2-a/tools and analysis/redirect/r2-a/evidence. No new toolkit issues.

## Round 3 disassembly pass (2026-12-14)

ROM classification: 100.00% (262159 / 262160 bytes classified; 1 bytes unknown).

Status: **incomplete.** 1 byte is still unknown (bank 12 $86DC, phys 100076, lead L-019).
- Checkpoint: **pass-003**. Files: maps/pass-003.json, generated/pass-003, analysis/pass-003-verification.json.
- Verification: ok true, byte_identical true, map sha256 80af6b78....
- analysis/state.json and maps/current.json are identical to pass-003, and map.validate is ok.
- input/game.nes is unchanged.

Per-bank counts (analysis/tools/round1/stats.py maps/pass-003.json, saved to analysis/evidence/r3-stats.txt):
```
PRG8K 0-11 unchanged from pass-002 (0 unknown)
PRG8K 12 file 18010 code  2337 data  5854 unknown     1
PRG8K 13 file 1a010 code  1031 data  7161 unknown     0
PRG8K 14 file 1c010 code  4647 data  3545 unknown     0
PRG8K 15 file 1e010 code  5432 data  2760 unknown     0
CHR image 131072 unknown 0
regions 888 by provenance {'Observed': 18983, 'Static': 243176, 'Manual': 0}
```
Totals:
- Code: 30,713 bytes (Observed 18,983, Static 11,730).
- Data: 100,374 bytes.
- CHR Image: 131,072 bytes.
- Unknown: 1 byte.

Lead outcomes:
- **L-016:** verified.
  - Bank 12 $8095 accepted as Code/Static, conf 0.6: ResetStubCopy16k_6_OldRts, view $C095 [0,1,12,13].
  - $C095 accepted as Code/Static, conf 0.65: ColdStartNop.
  - $86DC was not accepted and was split out to L-019 (blocked; the r2-a rejection review is upheld).
- **L-018:** verified.
  - 7 fully fetched regions were raised to Observed (+555 bytes Observed).
  - 9 partly fetched regions stay Static, with the fetch counts added to their evidence.
- None rejected.

Execution coverage: no new emulator runs. The L-018 provenance uses the saved r2-a roots.

Evidence: analysis/tools/round3/review_apply.py and analysis/evidence/r3-applied.json. Handoff:
analysis/handoffs/round-003-disassembly.md.

Toolkit: no toolkit issues found (analysis/toolkit-issues.md).

## Round 3 commentary phase (2026-12-14)

Baseline pass-003 (sha256 80af6b78...). The complete round-2 commentary was preserved in
analysis/round-2/commentary/ (diff -r identical, README added) before `commentary.py prepare`
made the fresh baseline; names, comments and review were carried by physical bank:cpu keys
and rebuilt with commentary/tools/annotate.py (no orphaned keys). New notes/07-round3.txt
comments the two newly classified bytes (ResetStubCopy16k_6_OldRts, ColdStartNop); the
unknown-byte note now cites L-019; stale screen-observation wording revised after the L-018
provenance upgrades. Readability scope: all 524 code regions, 332 data regions, 32 CHR units
and the 1 unknown byte; review.json 889/889 reviewed, 874 units; editorial_audit pending.
Fresh `commentary.py verify`: ok, byte_identical true; reading copy refreshed. Handoff:
analysis/handoffs/round-003-commentary.md. No new toolkit issues.

## Round 3 redirect (2026-12-14, attempt analysis/redirect/r3-a)
- **Input.** pass-003 (sha256 80af6b78...; 100.00%, 1 byte unknown: L-019 bank 12 $86DC). Records only; map,
  state, source, ROM and binary untouched.
- **Method change.** The coordinator found that r2-a searched only contiguous $86DB/$86DC words and branches in
  linearly decoded code. tools/corrected_refs.py tested split lo/hi and RTS-trick tables (consumer-anchored),
  immediate-built vectors, branches from every bank-12 byte position, and entry paths/RAM-code exits.
- **Outcome.** All negative (evidence/corrected_refs.txt): $86D9 is entered only by BMI $86D4, and nothing
  references $86DA-$86DC. The rejection premises are unchanged and the review is updated in the handoff.
- **Recommendation.** terminal incomplete. No new toolkit issues.

## Coordinator decision after round 3 redirect (2026-12-14)

Reviewed the compact rejection review for L-019 (bank 12 $86DC, phys 100076) in
analysis/handoffs/round-003-redirect.md and its decisive artifacts (r2-a evidence rts_refs/jmp_rts_sites/
indexed_readers; r3-a evidence/corrected_refs.txt). The coordinator asked for a corrected-inference re-check
(split lo/hi and RTS-trick tables, immediate-built vectors, branch targets, entry paths). All of it came back
negative. Counterexample scope is whole-ROM, consistent with evidence-policy.md ("an unreferenced return
opcode ... lacks sufficient structure"), and no discriminating test remains. Accepted: workflow terminal
INCOMPLETE at 100.00% (262159/262160; 1 byte unknown). This is not whole-ROM completion.
Next: final editorial acceptance pass on the current source (commentary audit, byte-identical verify, reading
copy) to make the artifacts ready for archive, then archive-options.json. No archive is executed.

## Round 3 final acceptance (2026-12-14)

Final editorial acceptance of the pass-003 commentary. It used targeted checks and reused prior
reviews; there was no whole-source reread. Fixes:
- 129 data labels for indexed table reads (notes/08-final-labels.txt). 20 are header equates,
  so routine @local scopes stay intact. Fixed-bank reads of $8000-$BFFF stay raw.
- The contradictory PRG_BANK1_SPRITES is renamed PRG_BANK1_SCENERY.
- The ClearRam page bases and the StartSoundEffect $0742 alias are corrected.
- Stale raw addresses in comments are replaced by symbols.
- "Unreachable" wording is now "statically unreachable", and the 16K bank 4 claim is softened.
- The pit-stop $AB25 description is corrected.

editorial_audit is recorded as reviewed in commentary/review.json; findings are in
commentary/editorial-audit.md. `commentary.py audit`: ok, byte_identical true (game.asm sha256
05865843...), 889 regions and 1003 units reviewed. Results are in commentary/audit.json and
commentary/verification.json, and the reading copy commentary/reading-after.asm was refreshed.
Classification is unchanged: 100.00% (262159/262160), 1 explained unknown byte (L-019). This is
not whole-ROM completion. The audit tool did not reject anything because of the unknown byte.
input/game.nes is unchanged. No toolkit issues. Handoff:
analysis/handoffs/round-003-final-acceptance.md.

## Terminal handoff (coordinator, 2026-12-14)

Workflow state: TERMINAL INCOMPLETE. This is not whole-ROM completion, and ROM classification is not complete.
ROM classification: 100.00% (262159 / 262160 bytes classified; 1 bytes unknown).
- Final checkpoint: pass-003 (maps/pass-003.json == maps/current.json == analysis/state.json), verified byte-identical
  (analysis/pass-003-verification.json).
- Unknown residual: L-019, bank 12 $86DC (phys 100076, 1 byte). The rejection review is in
  analysis/handoffs/round-003-redirect.md, and the coordinator accepted it (section above). Do not relaunch
  redirect on unchanged premises. Reopen only with new evidence, such as a reference to it, a fetch at it, or
  another build of the sound driver.
- Commentary: current-source readability complete; final editorial acceptance done (commentary/editorial-audit.md,
  review.json editorial_audit=reviewed). `commentary.py audit` ok, byte_identical true, and the reading copy is
  refreshed (analysis/handoffs/round-003-final-acceptance.md).
- Leads: analysis/leads.json (L-019 blocked; the rest consumed/verified). Toolkit issues: analysis/toolkit-issues.md
  (TK-001..TK-005, no new ones).
- Archive preparation: archive-options.json lists the additional final documents (handoffs, redirect attempt
  READMEs, preserved round-1/round-2 commentary records), the omitted documents (duplicated toolkit instruction
  copies in analysis/round-N/commentary/) and the NES game object. No archive was executed and no cleanup was
  done. scratch/commentary-round{1,2}-moved are disposable duplicates of analysis/round-{1,2}/commentary.

## User-directed manual fallback for the residual byte (2026-12-14)

The batch did not accept the terminal-incomplete handoff without a final audit. The user explicitly authorized a
batch-only exception for at most 10 residual bytes: classify them as generic Data with unknown meaning, under Manual
provenance. This is a user-directed fallback, not an observed or statically proven data role.
- **Complement verified first:** maps/current.json gap scan and server `analysis.unknown` both report exactly one range,
  physical offset 100076, length 1 (bank 12 $86DC, lead L-019). That is within the 10-byte limit.
- **Prior ambiguity, preserved:** the byte decodes as a lone RTS right after the code run ending at $86DB. Nothing
  references $86DA-$86DC: no branch, jump, pointer, split lo/hi or RTS-trick table, immediate-built vector or opcode
  fetch (r2-a rejection review, r3-a corrected_refs.txt, round-003-redirect.md). The orphan-RTS and padding readings
  remained equally supported. Those records are unchanged.
- **Applied:** `map.annotate` region id 890, kind Data, provenance Manual, confidence 1.0 (the API value for manual
  assertions), label UserFallbackData_b12_86DC, no execution views. The evidence text states that this is a user
  fallback and makes no claim about role, format, consumer or reachability. Script:
  analysis/tools/final/manual_fallback.py. Record: analysis/evidence/final-manual-fallback.json.
- **Map:** map.validate ok. Saved analysis/state.json and exported maps/current.json; the diff against pass-003 adds
  exactly one region and removes none. ROM bytes are unchanged (sha256 0f10d13b...).
- **Checkpoint pass-004:** maps/pass-004.json, generated/pass-004, analysis/pass-004-verification.json: ok true,
  byte_identical true, map sha256 4442f1d2....
- **Counts:** 262160/262160 bytes classified, 0 unknown. Provenance by bytes: Observed 18,983, Static 243,176,
  Manual 1. Proven (Observed+Static) classification is 262159/262160. The remaining 1 byte is classified only by the
  user's manual fallback.

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown; 1 byte by user-directed Manual fallback).

Next: commentary phase on pass-004 (carry over the round-3 commentary, update the L-019 note, reconcile the inventory),
then the final review and strict editorial audit, fresh byte-identical verification, and archive-options.json.

## Round 4 commentary and final editorial acceptance (2026-12-14)

- Checkpoint pass-004 (map sha256 4442f1d2...).
- Preservation: round-3 commentary preserved in analysis/round-3/commentary/ (`diff -r`
  identical, README added). The working copy was moved to scratch/commentary-round3-moved/.
  A fresh baseline was prepared.
- Carry-over: names, comments and review were carried forward by physical bank:cpu keys; no
  key was orphaned.
- $86DC note: the L-019 unknown-byte note is rewritten as a note on the Manual-fallback byte
  UserFallbackData_b12_86DC. It says the meaning is unknown and that the byte may be a
  vestigial RTS or padding. It is generic data only by explicit user direction.
- Wording fixes: the HEADER and one stale "unclassified" (SndNotePeriod) were fixed.
- review.json: 889/889 entries and 1004 units reviewed; editorial_audit reviewed.
- `commentary.py verify` and `commentary.py audit`: ok true, byte_identical true. game.asm sha256
  02e059a9...; the reading copy was refreshed.
- Classification: 262160/262160 classified, 0 unknown. Of these, 262159 are proven
  (Observed/Static) and 1 byte is a user-directed Manual fallback.
- Handoff: analysis/handoffs/round-004-final-acceptance.md.

## Final handoff (coordinator, 2026-12-14, batch exception)

Workflow state: TERMINAL. All 262160 bytes are now classified, but only 262159 have evidence-backed classification.
ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).
- **Proven classification (Observed + Static):** 262159 / 262160.
- **Manual fallback, reported separately:** 1 byte, physical 100076 (bank 12 $86DC, L-019). It is generic Data of
  unknown meaning, classified only under the user's explicit batch exception. No evidence-backed role is claimed.
- **Checkpoint:** pass-004 (maps/pass-004.json == maps/current.json; analysis/state.json is the matching internal
  store). It is byte-identical (analysis/pass-004-verification.json, map sha256 4442f1d2...).
- **Commentary:** round 4, carried forward from round 3. The round-3 copy is preserved in analysis/round-3/.
  `commentary.py verify` and `commentary.py audit` both report ok and byte_identical true (game.asm sha256
  02e059a9...), with 889/889 regions and 1004/1004 units reviewed and editorial_audit true. The coordinator re-ran
  verify, the store-validate unknown scan (empty) and archive.editorial_status (complete true). The reading copy is
  refreshed. Handoff: analysis/handoffs/round-004-final-acceptance.md.
- **archive-options.json:** updated with the round-4 handoff and the round-3 records, plus a final_fallback record.
  The round-3 toolkit instruction copies are omitted. The game object is unchanged. Every Markdown file in
  analysis/ and commentary/ is accounted for.
- **Not done:** no archive was executed, no cleanup was done, and nothing was published. The toolkit is unchanged,
  and input/game.nes is unchanged.
- **Disposable scratch:** scratch/commentary-round3-moved is a duplicate of analysis/round-3/commentary.
