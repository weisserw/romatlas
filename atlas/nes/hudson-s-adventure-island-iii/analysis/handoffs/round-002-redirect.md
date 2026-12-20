# Round 2 redirect handoff (attempt r002-a)

- Input: checkpoint pass-002 (262158/262160 classified; unknown: 15:$F65E phys 128622, 15:$FFDC phys 131052);
  round-2 commentary accepted. Map, ROM, source and binary unchanged; research records only.
  Records: analysis/redirect/r002-a/ (findings.txt, idxscan.py/.txt, boss*.py/.log/.json, skiproom.py/*.json;
  leads/scenarios .before.json backups). Snapshots: traces/scratch/snap/r002-*.snap.

## Findings
- **L-012 (new, ready, high).** 15:$E2C5-$E2C8 (phys 123605..123608, map id 834) is classified Data, but the
  bytes are `ldx #$05 / bne $E2CB`. The branch is always taken and enters the loop of the Observed routine
  ApplyBankRegisters, which writes MMC3 registers R5..R0 (the CHR banks) and returns through that routine's
  RTS. Data reading: no consumer, no indexed window and no reference. The original Data label was a
  fallback. Reachability: no caller and not fetched, the same status as the L-001 orphans. Proposal:
  Code/Static (about 0.8), label ApplyChrBankRegisters. This corrects a code/data error; the classified count
  does not change. A screen of all other bank 10-15 "no direct reference" Data regions found them to be data.
- **L-013 (new, ready, commentary).** 15:$FFE0-$FFF9 is the Nintendo internal ROM header. The PRG checksum
  $ADBA and CHR checksum $8ED6 match the image, and the header checksum sums to 0. Field labels only.
- **L-011 → ready (commentary).** In the stage-skip room, EXIT (left) when entered from area $0B sets
  PlayerForm 0→1 and returns to area $0B. Entered from $11, it leaves PlayerForm unchanged. SKIP (right)
  goes to the island map.
- **Boss defeat (S11 → visited, RAM-assisted).** Boss rooms are areas $18-$1F; area $29 spawns no boss.
  Used area $18, scrolled to BossState 1, then set boss ObjHitPoints $05D4=1 and PlayerWeapon $038D=1. One
  axe hit took BossState $FF→$FE, sub-state 10 (GameplayIslandClear) ran, IslandIndex went 0→1, and the
  game returned to the island map. Without the HP patch each hit does -4 from 20. New scenario S13 covers
  the stage-skip exits.
- **L-002b/L-002d.** Re-examined and kept unknown. No proposal; see the review below.

## Ready leads
L-012 (disassembly reclassification), L-011 and L-013 (commentary).

## Deferred / rejected avenues
- L-002b/d: every reference, consumer, layout and idiom route is now exhausted (review below). Retry only
  with a genuinely new constraint.
- L-001: no producer of the orphan addresses. Exhaustive play is not justified.
- L-003/L-004/L-007: the bytes are already Data. Specific table extents need per-table end proofs (missing
  fact) and give no classification gain.
- Placed-object identities in the stage-skip room: readability only. Left for commentary.

## Rejection review (residual 2 bytes)
- **Claims.** 15:$F65E (phys 128622) is Code (RTS) or generic data. 15:$FFDC (phys 131052) is Code (RTS) or
  generic data. Context: the $E000 fixed bank 15.
- **Decisive evidence.**
  - input/game.nes bytes: `...85 71 60 | 60 | 18 6d...` and `...4c 70 e2 60 | 60 | ff ff ff | "ADVENTUREISLAND3"`.
  - r002-a/idxscan.txt: no indexed or absolute window, no immediate pair, and (r001-a) no word reference.
  - r001-a play5 'dummy': the only read of $F65E is the RTS PC+1 dummy read.
  - Idiom census (findings A2): this code base contains no other rts-rts. Every double terminator has a
    labelled branch target.
- **What this rules out.** Any consumer-backed data role, any referenced code role, padding by value (fill
  is $FF), a split instruction ($F65D and $F65F are complete, referenced instruction boundaries) and
  alignment.
- **Independent constraints, taken together.** The bank-15 layout budget, with the header now proven at
  $FFE0, shows both $FFDC bytes were emitted by the source. But a checksum that covers $FFDC holds for any
  value, so it does not discriminate. The cross-bank template gives a single null RTS per bank, and that
  byte is already accepted at $FFDB, so $FFDC is outside the template. The death-routine tail pattern also
  appears at $F6D3 with only one RTS.
- **Strongest competitor.** In each case, one `.db $60` byte versus a stray `rts` line. Both explain every
  observation. Nothing is visibly non-code, so the generic-data fallback is not justified (evidence-policy:
  "An unreferenced return opcode ... lacks sufficient structure on its own").
- **Conclusion.** Neither inference is sufficient, and both bytes stay unknown. This review is reusable
  while the ROM and these premises are unchanged.

## Recommendation
Another cycle. Disassembly should review and apply L-012; commentary should apply L-011, L-012 and L-013;
then redirect. The 2 residual bytes are expected to stay unknown (terminal residuals unless new evidence).
