# Round 4 redirect handoff (attempt analysis/redirect/r4-redirect-a/)

Outcome: TERMINAL, incomplete. No ready leads. Final checkpoint **pass-004** (maps/pass-004.json, generated/pass-004,
analysis/pass-004-verification.json): 262153 / 262160 bytes classified, 7 unknown in 5 runs (all L-026).
Map, state, commentary, ROM and toolkit untouched; redirect changed only research/lead/scenario records.

Links: commentary handoff analysis/handoffs/round4-commentary.md (complete for pass-004; editorial audit pending);
leads analysis/leads.json (pass "round4-redirect", L-026 history updated); gameplay analysis/scenarios.json
(S28, S29, R4R-gameplay-status); prior rejection review analysis/handoffs/round3-redirect.md.
Before-copies: r4-redirect-a/{leads,scenarios}.before.json.

## Verification results (this phase)
- input/game.nes sha256 7ed3cc25...e251f (unchanged).
- maps/pass-004.json = maps/current.json sha256 ac3a71b1...d036ea (unchanged; pass-004 verify ok=true, byte_identical=true).
- commentary/source/game.asm sha256 982ddf67...e3b6 = commentary/verification.json (ok=true, byte_identical=true).
- Residual complement recomputed from maps/pass-004.json: r4-redirect-a/evidence/residual-complement.txt.

## Exact residuals (unchanged)
| physical | bank / CPU | bytes | prev region | next region |
|---|---|---|---|---|
| 104716 | b12 $98FC | 60 | Code Observed 104683+33 (ends JMP $CE56) | Code Static $98FD (script cmd entry) |
| 112686-112687 | b13 $B81E-$B81F | A9 F4 | Code Static 112459+227 | Code Static $B820 (RTS, branch target) |
| 117364 | b14 $CA64 | 60 | Code Observed (ends JMP $CB71) | Code Observed $CA65 (JSR target) |
| 118866 | b14 $D042 | 60 | Code Observed (ends JMP $CFFC) | Data Static $D043 (3 B table) |
| 124937-124938 | b15 $E7F9-$E7FA | 18 60 | Code Static (ends RTS $E7F8) | Data Static $E7FB (12 B) |

## Rejection review (reused from round 3, premises re-checked)
The coordinator-accepted review in analysis/handoffs/round3-redirect.md ("Rejection review") is reused unchanged.
Premise check:
- pass-004 changes are L-024 (b14 $C8C0-$C8D1, physical 116944-116961) and L-025 (b15 $E754-$E765, 124772-124789).
  Neither is adjacent to or a consumer of any residual ($CA64/$D042 are >$190 bytes past $C8D1; $E7F9 is $94 past
  $E765). Residual bytes and both neighbours of every run are identical to the round-3 description.
- No new reference/consumer: reference scans not repeated (r3-redirect-a/evidence/*); no commentary change touched
  a residual neighbour except comment text.
- New execution evidence: the S28 blimp-destruction trace (3595 instruction contexts, bank context 8/9/14/15 plus
  story/chapter-card modes) executed 0 instruction bytes in Unknown and 0 instruction starts inside Data regions.
  Consistent with the review (residuals on no control-flow path); no Data classification contradicted.
- Alternative methods considered: none materially different remains. Each residual is an isolated 1-2 byte
  return-shaped stub with no reference, consumer, vector, dispatch entry or execution; there is no table/record
  structure to apply an extent proof to and no copy-length/source contract covering them. Per evidence-policy an
  unreferenced return opcode lacks sufficient structure alone; generic-data pattern evidence is also absent.
Missing fact (unchanged): a reference/selector/consumer for one of these addresses, or a policy ruling on
unreferenced RTS after JMP in a code stream.

## Gameplay (one bounded shortcut attempt)
- Static contract: ScriptSpecialObject (bank 12, physical 101321; "Other"/Solo path) falls once ObjVelA,x >= $20;
  TouchHandler8 accumulates hit strength into ObjVelA up to $20. Touch by the player (ObjectsTouch, depth within $0A,
  object depth forced 0) sets ProgressFlags |= $80 and requests page $87.
- S28 (visited, artificial damage): blimp scene via S26 route, write ObjVelA[4] $0324 := $20; walk [up]+[right]
  to the falling object (touch at frame 140). Natural continuation: ProgressFlags $82, page $87, then
  "CHAPTER TWO - MALL OF TERROR" card (goals: Robosaurs, shop, destroy Atom Ed, supercharger).
- S29 (visited): [start] -> chapter-2 street level $02 (Mega Mall), untraced.
- Not reached: boss defeat (Atom Ed / interior boss of S27) and natural ending. Deferred: single-attempt budget
  used; candidate contract AddHitDamage (Obj540 vs $B1E0[StageIndex]) unverified. Gameplay cannot plausibly reach the
  residuals (no control-flow path).
- Reusable snapshot: r4-redirect-a/evidence/snap-chapter2-card.json (chapter-2 card, ProgressFlags $80).
- Script: r4-redirect-a/blimp.py; log evidence/blimp.log; coverage evidence/cov-U2-blimp-destroy.json.

## Next cycle
None justified for classification: 7 B remain blocked (L-026). Remaining work is final editorial audit of the
commentary. Disk ~1.1 GB free; scratch/frames small (r4r-*.png not needed).
