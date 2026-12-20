# Round 3 redirect handoff (attempt r003-a)

- Input: checkpoint pass-003 (map sha256 1c48f0e1...99b9; 262158/262160 classified; unknown 15:$F65E phys 128622,
  15:$FFDC phys 131052). Round-3 commentary accepted. ROM, map, source and binary are unchanged; only research records
  changed. Records are in analysis/redirect/r003-a/ (findings.txt, ramexec.py/.txt, bankheads.py/.txt/.json,
  headrefs.py/.txt, skipret.py with *.log/*.json, area0b.py/.json, leads.before.json).

## Findings
- **Residual bytes (L-002b/d).** I tested a changed inference: could a target be produced by RAM-resident or
  self-modifying code, by split lo/hi tables, by RTS-trick tables, or by a JSR operand? All four are excluded
  (ramexec.txt):
  - No code transfers control into RAM or PRG-RAM. The only PRG-RAM writes are the $7000 demo-recording writes.
  - All 11 indirect jumps load whole words. Return addresses are pushed from immediates.
  - The byte pair $5E,$F6 does not occur anywhere in PRG.
  This strengthens "no reference", but it does not separate code from data. Both bytes stay unknown (review below).
- **L-014 (new, ready, commentary).** PlayerForm movement mode 1 is a buoyant swim mode.
  - StageSkipRoomPlacePlayer clears the low nibble. The kind-3 door path saves no form. So EXIT's `inc PlayerForm`
    restores mode 1, but only for area $0B, whose door return point ($0A7C,$00C0) is underwater (seabed scenery).
  - A/B test at that spot (artificial entry). With mode 1, holding A gives a slow rise (Y 189→154), then a slow sink
    after release. With mode 0 it is an ordinary jump arc. Max X speed is $98 in mode 1 and $A1 in mode 0.
  - The mechanics are certain; "underwater" is a probable reading. Commentary should rename the Slide* symbols and notes.
- **L-007 (reopened, ready, disassembly + commentary).** Earlier rounds deferred this because table end proofs were
  missing. That premise was wrong: splitting at consumer-anchored *heads* needs no end proof. Each sub-block runs from its
  head to the next head, and no exact table end is claimed.
  - bankheads.txt gives every header slot → head → consumer, with physical offsets. That is about 30 labelled sub-blocks
    in banks 6-9 (metasprite sets, VRAM scripts/strings, palette sets, spawn lists, CHR schedules, object
    scripts/definitions, the title scripts, and the sound pointer list vs. the stream body).
  - The 1-byte null records at 7:$801C and 8:$801A are identified.
  - It adds 0 bytes; the gain is the readable, labelled porting source.
- **L-015 (new, ready, small).** IslandStageSkipRoomObjectLists 10:$B81A is an 8-word IslandIndex table plus three
  9-byte lists (3 × X,Y,type), ending at Code $B845. The bounds are closed by the consumer loop (cpx #$0C) and by
  contiguity.
- **ApplyChrBankRegisters caller.** None exists in ROM: no $C5,$E2 or $C4,$E2 byte pair, no immediate pair, no RAM code.
  Reachability is unknown and not claimed. This is a commentary note.

## Ready leads
L-007 and L-015 (disassembly: split Data regions, labels, byte-identical rebuild; then commentary); L-014 (commentary).

## Deferred / rejected avenues
- L-001 orphans: there is no producer of their addresses, and the RAM-code route is now excluded too. Exhaustive play
  is not justified.
- L-003 banks 0-5: the lvl2-derived bounds contain overlaps and zero-length rooms. A head split would encode sharing that is
  not yet resolved, so loader validation at 11:$A810 is needed first. Readability only.
- L-004 record formats inside the bank 6-9 sub-blocks: semantic only, after L-007.
- Which other kind-3 doors ($11,$20,$22,$28,$30,$39,$3A) are on land: untested and low value.
- A natural walk through area $0B was blocked at a ledge (area0b.json) and not retried.
- Stage-skip room sprite identities: readability only.

## Rejection review (residual 2 bytes; refreshes round-002-redirect.md)
- **Claims.** 15:$F65E (phys 128622) and 15:$FFDC (phys 131052), each a lone `$60` in fixed bank 15 ($E000). Each is
  either Code (RTS) or generic data.
- **Decisive artifacts.**
  - input/game.nes context: `85 71 60|60|18 6d` and `4c 70 e2 60|60|ff ff ff|"ADVENTUREISLAND3"`.
  - r001-a findings A1-A4: word and immediate-pair searches; the only read of $F65E is the RTS dummy read.
  - r002-a idxscan.txt: no indexed window; idiom census finds no other rts-rts; layout budget for $FFDC.
  - r003-a ramexec.txt: no RAM or self-modifying code, no split tables or RTS-trick tables, no $5E,$F6 pair.
- **What this rules out.** Any consumer-backed data role and any referenced or computed code entry. Also padding by value
  (fill is $FF), alignment, and a split instruction.
- **Constraints combined.** The bank-15 layout proves both bytes were emitted before the $FF fill. The checksum covers
  them but holds for any value. The cross-bank template allows one null RTS, and $FFDB already fills that role. The
  death-tail twin at $F6D3 has a single RTS. All of these restate "emitted, unreferenced $60". None discriminates
  between an instruction and a byte directive.
- **Strongest competitor.** `.db $60` versus a stray `rts`. Both fit every observation. The bytes are not visibly
  non-code, so the generic-data fallback has no basis. evidence-policy says a lone unreferenced return opcode lacks
  sufficient structure.
- **Outcome.** No supported proposal and no remaining discriminating test: the ROM has no producer that could
  reference these bytes, so neither runtime nor static methods can separate the readings. Both stay unknown, and that
  is final unless the ROM evidence changes.

## Disk / scratch
24 GiB free (59% used); traces/scratch is 59 MB. I pruned the superseded r003-area0b.png. The cited r003-skipret-*.png
files are kept.

## Recommendation
Run another disassembly → commentary cycle for L-007 and L-015 (structure/labels, 0 bytes) and L-014 (commentary). The
2 residual bytes are terminal unknowns with the review above. Once those leads are applied and no new avenue appears,
expect a terminal-incomplete stop at 262158/262160.
