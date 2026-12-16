# Round 3 disassembly handoff

Status: **incomplete** (1 byte unknown). Single pass, done.

ROM classification: 100.00% (262159 / 262160 bytes classified; 1 bytes unknown).

## Scope and checkpoint
- Input: pass-002 (maps/pass-002.json == maps/current.json == analysis/state.json, sha256 8516c2a3...).
- Scope: the round-2 redirect proposals (analysis/handoffs/round-002-redirect.md, attempt r2-a): L-016 and L-018.
- No new gameplay runs. Every progression milestone in analysis/scenarios.json is visited, and the one
  remaining unknown byte does not depend on gameplay.
- Output: **pass-003**. Files: maps/pass-003.json, generated/pass-003, analysis/pass-003-verification.json.
  The map sha256 80af6b78... is identical for maps/pass-003.json, maps/current.json and analysis/state.json.

## Verification
- map.validate returned ok.
- `run.py checkpoint pass-003` returned ok true and byte_identical true.
- input/game.nes is unchanged (sha256 0f10d13b...).
- Per-bank counts are in analysis/evidence/r3-stats.txt. The only unknown is bank 12, at 1 byte.
- Code is 30,713 bytes (Observed 18,983, Static 11,730). Data is 100,374 bytes and CHR Image is 131,072 bytes.

## Findings and outcomes
- **L-016 $8095, bank 12 (phys 98469, $60). ACCEPTED** as Code/Static, conf 0.6, label `ResetStubCopy16k_6_OldRts`.
  - The view is $C095 with prg_banks [0,1,12,13]. It follows the bank-12 stub copy, which is linked at $C000. Redirect had proposed $8095 with [12,13,14,15].
  - Independent re-checks (analysis/tools/round3/review_apply.py):
    - The 0x95-byte stub is identical in all 8 even banks.
    - The extra $60 appears at stub+$95 only in bank 12 and in the bank-8 older image. In bank 8 it is followed by old fixed-bank code; in bank 12 it is followed by a fill table. So the byte belongs to the older stub include.
    - The fill at $8096-$80FF never sets bit 5 (0/106 bytes), and $60 does.
    - No byte references it and it is not fetched in any session (round-1, r1-a or r2-a).
  - No reachability is claimed.
- **L-016 $C095, fixed bank (phys 114853, $EA). ACCEPTED** as Code/Static, conf 0.65, label `ColdStartNop`, view $C095 [0,1,14,15].
  - Bank 8 matches bank 14 shifted by one byte: bank8[i] == bank14[i-1] for 7,720 of 8,042 bytes after the stub.
  - That shift shows the older layout: stub, $60, NOP at $C096, ColdStart. The hard-coded `JMP $C096` landed on the NOP, so the NOP was executed code in that build.
  - In this build the NOP is skipped. It is not part of the stub: the newer copies in banks 0/2/4/6/10 lack it.
  - No reference or fetch exists, and no reachability is claimed.
- **L-016 $86DC, bank 12 (phys 100076). NOT accepted; split out as L-019 (blocked).**
  - I re-read the code around it: `$86D4 BMI` -> `$86D9 JMP $A00C`, then `$60`, then `$86DD` (a subroutine with JSRs from $8644/$8667/$8694).
  - A PRG scan finds no `DB 86` / `DC 86` word, and no reference or fetch exists.
  - The r2-a rejection review stands. Code (an orphan RTS after a JSR->JMP edit) and non-code are equally supported. evidence-policy.md says an unreferenced return opcode alone is insufficient, and no second build of the driver exists for comparison.
- **L-018 (provenance). Verified.** Every instruction start was checked against the union of the saved roots in the view context.
  - **7 regions fully fetched -> Observed, conf 1.0 (555 bytes):**
    - bank 4 $95DB;
    - bank 6 $97AE GameState17, $996A and $9DFB GameState19;
    - bank 7 $A0DF;
    - bank 12 $844A and $8792.
  - **9 regions only partly fetched (e.g. $914C 260/261, $A365 137/144, $8525 32/41) stay Static.** The fetched count is appended to their evidence. They were not split, because that would fragment labelled routines for provenance alone.
  - No byte counts changed.
- No leads were rejected. Before-state: analysis/evidence/leads.before-r3.json. Applied records: analysis/evidence/r3-applied.json.

## Unresolved questions
- **L-019 ($86DC).** It can only be decided by a reference to $86DB/$86DC, an opcode fetch, or a second build of the sound driver. None is known.
  - Next redirect can reuse the round-2 rejection review on unchanged premises.
  - It is expected to hand off **terminal incomplete** for this byte unless new evidence appears.

## Deferred work
- **Splitting the 9 partly observed L-018 regions into Observed/Static runs.** This is optional provenance refinement with no classification impact.
- **Manual-transmission race (R2A-MANUAL).** It only exercises classified, observed code.
- **Commentary.** It needs to cover the two new regions (`ResetStubCopy16k_6_OldRts`, `ColdStartNop`) and the L-018 evidence changes in pass-003.

## Toolkit
No toolkit issues found in this pass. analysis/toolkit-issues.md is unchanged.

## Recommendation
**next: commentary (pass-003)**, then redirect. Redirect can confirm the terminal residual L-019.
