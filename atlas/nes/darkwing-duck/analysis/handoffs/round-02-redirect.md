# Round 2 - redirect handoff (attempt r02-redirect-a)

## Scope and checkpoint
- Input checkpoint pass-002 (maps/pass-002.json == maps/current.json == analysis/state.json,
  sha256 3adc5623...c623), 100.00% classified, 0 unknown bytes. Unknown-complement ledger: empty.
- Work: (a) evidence review of weak classifications (L-008 generic data, $F68F, L-018, L-015
  record run); (b) boss/ending progression with RAM shortcuts; (c) sound commands $F3-$F7 and
  "what follows the ending".
- Records: analysis/redirect/r02-redirect-a/{findings.json, proposals.json, observed-new.json,
  evidence/, tools/}. ROM, map, state, source, toolkit untouched (hashes checked after the runs).
  The serve process started here was stopped; scratch was removed (two 5 MB snapshots kept as cited
  route evidence).

## Findings
1. L-008 generic data has no conflicting code evidence (now verified). Checks run: every decoded
   JSR/JMP/branch target from all Code regions, all 25 dispatch tables, every round-1 and r02
   fetch, JSR/JMP opcodes in Data aimed at known entries (0 of 370), plausible chains of 10 or
   more instructions in Data (19, all visibly tables), and code that falls through into Data
   (only inline-table JSRs and two always-taken `LDA #$F8/STA/BNE`). Limit: this checks code
   against data only. It does not identify the meaning of the 79.6 KiB.
2. $F68F-$F694 (0.5) is confirmed as Static code. No pointer or branch references it, and no
   run fetched it. A new independent constraint supports it: the carry contract. Its `BCC` enters
   `$F679` (`SBC Work11`) with carry clear, the same way the main path does, and its fall-through
   starts with `CLC`. No competing data role (no consumer). Optional confidence 0.5 -> 0.6.
   Reachability is still unknown.
3. L-018: none of the nine routines (or the $988B/$808B helper) was fetched in the boss or ending
   runs. Classification is unchanged and no caller was found.
4. L-015 record run: the consumer is SpawnFromList, which reads `$8AB3+4*i` (flags/type/anim/
   hitbox) and `$8C57+4*i` (health). Extent proof: the index domain of all 7 stage lists is
   0..104 plus a final `$FF` terminator, so there are exactly 105 records. That gives
   `$8AB3-$8C56` and `$8C57-$8DFA`, followed by zeros and then a `$FF` fill from `$8E00`.
   Proposal: L-021.
5. Sound commands $F3-$F7: of the 110 PlaySound/PlayMusic sites, the only commands requested are
   $F0-$F2. Table sources are below $F0, and only PlaySound and reset write SndQueue. No request
   source for $F3-$F7 exists in the program; the handlers stay Static (inline-table contract).
6. Boss contract (L-019 verified):
   - The LoadSection tables give the boss sections: even sections $02-$0C use music $0F and match
     the boss spawn positions. Stage 0 -> $02; the final stage (6) -> $0E.
   - `BossDamage $EE >= $10` triggers BossDefeated.
   - Correction: the round-1 E3 "boss section" ($11) is a timed survival room (type $5E), not the
     boss room. When its timer runs out it warps to $12.
7. Runs (all artificial; ROM unchanged):
   - X1: stage 0 boss $51 defeated. Chain: `$4F` -> PS `$15` -> PS `$11` -> stage clear.
   - X2/X3: final boss. The $61 target was taken down by a real shot (8th hit, with an artificial
     hit counter and position). Then $62 descended and was defeated. Chain: FinalStageClear ->
     ending text -> Hooter scene -> EndingScene (StageIndex $0B) -> `GameHalt=$FF`.
   - 816 Static instruction starts were fetched across the runs, including AltObjectSpriteDrawer
     $9800 (170), EndingScene (124), and bank-1 boss code $9736/$B315. No fetch landed outside
     Code.
8. What follows the ending: the "THE END" screen stays forever. Over 1800 frames passed and a
   Start press did nothing; there are no credits and no return to the title. Q answered.

## Lead IDs
- Produced: L-021 (ready).
- Updated: L-001, L-019, L-008 (now verified); L-005, L-010, L-015, L-018 (attempt records).
- Consumed: none.

## Ready leads / corrections for disassembly
- L-021 (low priority, 0 byte change): re-split the pass-002 Data regions 0x10a1a..0x10f0f at
  0x10ac3 / 0x10c67 / 0x10e0b. Label SpawnTemplates (0x10ac3-0x10c66) and SpawnHealth
  (0x10c67-0x10e0a), Static, confidence 0.9. Replace the stale "consumer unknown" text in
  commentary. Exact ranges are in proposals.json.
- Optional (no lead needed): raise $F68F confidence to 0.6 with the carry-contract note. Change
  the commentary scenario notes so section $11 reads "timed room", not "boss".

## Deferred avenues (with reasons)
- Bosses of stages 1-5: the recipe exists (scenarios S18). They share the already-observed defeat
  code. Their AI handlers are already classified Static, so running them would only add
  artificial-observation provenance. There are diminishing returns, and nothing unresolved
  depends on them.
- Natural callers for L-018 / $F68F: an exhaustive static search found no pointer, table or
  branch reference, and broad runs did not fetch them. No method is left that could tell
  "unused" apart from "reached through an unmodelled path".
- Q2 (SndReadByte $8000/$8001 writes): this is a question about meaning only, with no structural
  stake. It stays in commentary/uncertainties.md.
- Specific meaning of the 79.6 KiB of generic data: not required for classification, and there is
  no conflicting evidence. Per-table semantic work belongs to final editorial work only where
  consumers are already named.

## Terminal review (compact)
The strongest remaining weak claims were each checked against primary evidence:
- $F68F: the code role rests on control/carry contracts. The competing data role has no
  consumer. Kept as code.
- L-018: each routine has a complete contract, and sibling or idiom matches support it. The
  missing caller is a reachability gap, not a structural one.
- L-008: the conflict scan above found nothing.
None of these suggests a revised test that could change a classification. Gameplay reached the
final terminal screen.

## Recommendation
Run one short disassembly + commentary cycle to apply L-021 (labels/boundaries only) and the two
optional notes, then proceed to final acceptance (editorial audit). If the coordinator prefers to
skip a cycle for a 0-byte refinement, proceed to final acceptance directly and apply L-021 there.
No blockers.
