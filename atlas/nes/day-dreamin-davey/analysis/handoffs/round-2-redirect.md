# Round 2 redirect handoff (attempt r2-a1)

- Status: **finished, proposals ready** (no terminal claim). Input checkpoint **pass-003**
  (99.91%, 392887/393232, 345 unknown in 18 ranges; analysis/round2-residual.txt).
  ROM, map, state, commentary source and configured binary unchanged; only research/lead
  records written. Attempt directory: analysis/redirect/r2-a1/ (r1-a1 untouched).
- Ready leads (analysis/leads.json, pass "redirect r2-a1"): **L022, L023, L024, L025** =
  345 bytes proposed (342 code, 3 data). Residual after proposals: 0 bytes if all accepted;
  8 bytes (L025) if the reviewer rejects the low-confidence duplicated terminators.
- L020 superseded (its "no reference" premise was wrong for 4 ranges); L021 verified.

## Classification findings (exact ranges in leads.json and r2-a1/residual-ledger.txt)

Changed method vs round-2 L020 search (which looked only at JSR/JMP/branch operands and
word / word-1 tables): immediate lo/hi operand pairs (tools/immsearch.py), consumer index
domains, routine entry contracts and fall-through boundaries, plus bounded artificial
runtime checks.

- **L022 (137 b, fixed bank 31, high)**: $F462/$F496/$F4FE/$F566 are NMI handlers installed
  through SetNmiHandler ($C76A, X/Y=lo/hi -> NmiVector) by classified code: ShowStillScreen
  $DF89 and Cmd4E $E573 -> $F462; Command $61 $CBEA -> $F4FE (shop); Cmd62 path $F5F5 ->
  $F566 (duel mini-game). $F496 = sprite-0 setup falling into StillScreenNmiTop $F4AA.
  Every instruction start fetched in artificial scenarios (E4, from
  traces/snaps/area10_stage8.json): $4E/$45-script -> F462+F496; $61 (+$0437=1) -> F4FE+F496;
  $62 (+$07BE=1,$65=$36) -> F566..F596. Natural reachability not claimed.
- **L023 (197 b, medium)**: static code with independent contracts, no caller found:
  bank26 $87B6 (clear ScriptNumber, falls into EndScriptAndCommand), $89AD-$8A1B
  (DrawMetasprite variant for OamBuffer2: same record format/entry contract as
  DrawMetaspriteNoBank, OamUsed2/SpritePalOverride like AddHudSprite), $8C23 (screen
  pixel -> map cell like PlayerProbePoint into $41/$3F, falls into PointInHazard);
  bank27 $A036 (byte copy of ShotType3Effect body + JMP ObjectMoveDown); bank28 $8DEB
  (falls into DefeatRemoveSpecial); bank29 $B687 (mirror of the $B4B6 hit path, JMP
  AttackObjectCollision_Spark); fixed $D626 ClearAttrWork (128-byte loop = buffer size).
- **L024 (3 b data)**: $F3D6-$F3D8 palette-cycle colour table: PalCyclePtr set to $F3D6 at
  $F392/$F3A1; PaletteCycleTick/Apply read indices 0-2 only.
- **L025 (8 b, low)**: duplicated terminators after tail jumps (lone RTS $A98D, $9B2B,
  $BF01, $EFDE, $F03B; duplicate JMP ($0030) $A8A9). Combined constraints + counterexample
  check (deadrts.py: the only classified-data $60-after-JMP is a consumer table base) are
  recorded; reviewer may keep them unknown under the "lone RTS" rule.

## Gameplay (analysis/scenarios.json)
- **L021 resolved**: stage clears are script-driven. Intro scripts (bank $0C ScriptTable
  $B462) end with cmd $7B + a stage-entrance command whose EntranceExtra sets PasswordStage
  (bank $0E NewGameState). Starters: item pickups ($8BCC: item $10 -> S08 -> stage 2,
  $05 -> S29 -> stage 6, $03 -> S4B -> stage 8), defeat class 9 (types $26-$28 -> S10 ->
  stage 3), choice prompts ($860B: prompt 2 -> S52/S17 stage 4, prompt 5 -> S4C/S54 stage 9),
  AreaEnterEvent. Medusa (class 13) drops overlay item $24 -> S3C -> Cmd37 (needs item $1B,
  else defeat) - not a stage clear, which explains the round-2 result.
- Visited (ARTIFICIAL): stage 1 -> 2 via ScriptNumber=$08 (E1) and via a synthetic overlay
  item $10 pickup (E5); area $10 (stage 8) via Cmd $59; shop screen (Cmd $61); quick-draw
  duel mini-game (Cmd $62); dialogue/choice still screen (Cmd $4E, script $45). Credits
  were already visited (password). New snapshot: traces/snaps/area10_stage8.json.

## Commentary questions (round-2-commentary.md)
- Q2 shop: confirmed - Command $61 shows the "BUY" price screen (NMI $F4FE); label ShopNmi.
- Q3 mini-game: Command $62 shows a cowboy quick-draw close-up (NMI $F566). Light-gun vs
  d-pad input still unresolved (not needed for classification; ZapperPoll semantics would
  need a controller-port-2 experiment).
- Q4 uncalled stubs: the four fixed NMI entries are now explained (L022); TrampolineB0D
  slots remain uncalled - deferred: they are already classified, so a caller only affects
  reachability notes.
- Q1 enemy type -> ObjState and Q5 mechanical counters: deferred - commentary-only refinement
  with no classification impact; recipe: dump spawn lists $A508/$A8AC/$AC0E/$AED3 (bank $0E)
  field +3 against ObjBehaviourTable $946A.

## Deferred / not done
- Natural placement of item $10 in stage 1 (trigger-record decoding via MarkTargetHit
  tables) - no unknown bytes depend on it.
- Walking route to area-$10 rectangles: plain right-walk blocked at feet X=9; used command
  patches instead.

## Recommendation
New round: disassembly applies L022-L025 (independent review; L025 optional), then
commentary for the newly classified ranges (suggested labels in leads), then redirect.
Toolkit: no new issues. Tools: analysis/redirect/r2-a1/tools/ (xp.py self-contained RPC
helper, e4_nmi.py, e5_item10.py, immsearch.py, absrefs.py, deadrts.py, rdis.py, addr.py).
