# Round 4 — commentary handoff

Status: **complete**. This was a full current-source readability pass. The final editorial
audit was not run, by design. Input checkpoint: pass-004 (maps/current.json =
analysis/state.json, map sha256 c258b309...; classification 100.00%, 0 unknown bytes).

## Preservation and baseline
- The map changed since round 3 (pass-003 -> pass-004; evidence/confidence edits only), so the
  entire round-3 commentary was copied to analysis/round-3/commentary/ (`diff -r` identical).
  The round-1 and round-2 copies were not touched.
- A fresh `commentary.py prepare` followed: byte_identical true, 1401 scaffold entries. The
  scaffold and before/game.asm are identical to round 3.
- notes/, tools/, review.json and uncertainties.md were carried over. They are keyed by
  bank:CPU address, which is the physical identity. Before any edit, the carried notes rebuilt
  the round-3 source byte for byte, so no boundary or record was invalidated.

## Changes
- **L030, bank 8 $86B0:**
  - The label is renamed in source to **BossBonusDisplayTemplate**, consistently across the
    copy-loop operands, RoundStartMode, RamVramCmd, BossDefeated_FlyAway and the template
    note. The map label is still StatusBarTemplate; the source states that it is a misnomer.
    A matching map edit is optional.
  - The header is rewritten: count byte (7), seven 8x16 records with tiles $D7 "ts", $D5 "P"
    and digits $C1+2n, and a one-frame frame list at +$1D-$1F ($E3 gives $6F1D-$100+$E3 =
    $6F00). It is drawn by GetAnimFramePtr/DrawObjectMetasprite through type-$27
    animation 1.
  - The stale "last three bytes are not part of the records / drawer not traced" text was
    removed.
  - New data label **AnimList_Type27** (bank 2 $83D2), with a note that its first word is the
    RAM pointer $6F1D.
- **L031, boss defeat:**
  - The BossDefeated_Explode header now cites the generic setter: ObjContactUpdate ->
    ObjCheckHitByObjectY_KnockOut, `STA ObjState` at $E0DB. That instruction has a new
    inline comment.
  - The StateList_Type27 note gives the sequence 2 -> 1 -> leave, and states that worlds
    2/3/9 were seen in states 4/5/11 in artificial runs.
  - The bank-13 file note now mentions the artificial S005/S009/S010 runs.
  - The BossDefeated_FlyAway/Tally text is corrected. Each frame the tally adds ScoreTable
    entry 4 (100 points) and lowers the displayed bonus by one hundred, with borrow (below
    "0" wraps to "9"). Effect $16 plays on each borrow into the thousands. The count byte
    is set to 3 + the number of nonzero leading digits, +4, which hides leading zeros.
    Three inline comments were added.
- **commentary/uncertainties.md:** former questions 1 and 2 are resolved and summarised. The
  tentative list is trimmed.

## Readability assessment
- 942/942 code entries are named. There are 825 local labels, 259 data labels and 429
  headers.
- A scan finds no raw absolute operands except the commented `lda z:$ff`. tools/checklabels.py
  output is unchanged from round 3.
- review.json: 1401 entries + 1199 units, all reviewed. editorial_audit is pending.
- The whole source still meets the readability standard; no known gaps.

## Verification
- Fresh `commentary.py verify`: ok, **byte_identical true** (source sha256 0bcb7ae1...).
- input/game.nes is unchanged (sha256 0a20d72e...).
- The reading copy was refreshed (commentary/reading-after.asm).

## Remaining questions
- Natural reachability of the Static code: boss handlers were run only artificially; the lone
  RTS bytes, $A66B and bank 12 $977A were never fetched. This affects classification
  confidence, not readability.
- Bosses for worlds 4-8 were not visited.
- Unchanged tentative items: SFX with no caller, the effect of BossArenaHelper, unused DMC,
  SndStreamParamDD/E1.
- Not done: the final editorial audit (reserved). Optional: rename the map label to match the
  source.
