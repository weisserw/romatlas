# Round 3 redirect handoff

- Input checkpoint pass-003 (maps/current.json byte-identical to maps/pass-003.json, sha256 79432647...).
  Classification 100.00% (98318/98320). Map/state/source/ROM/binary unchanged; research and lead records only.
- Attempt dir: analysis/redirect/r3-a1/notes.md (static checks only; no runtime experiments).
- leads.json: round-3 redirect pass appended (empty: no consumed/produced/ready). L002b/L003 remain blocked.

## Decision: (c) terminal incomplete
No ready leads. Workflow termination here is NOT whole-ROM classification completion: 2 bytes remain unknown,
and the final editorial audit/verification gates have not been run as a completion claim.

## Avenue review
- Residual bytes: re-checked (below); no new reference, consumer, pattern precedent or corrected premise.
- Static-only code (~1602 bytes incl. caller-less $FD41, $F99A, $FA5B; L004): already classified Code
  (Static). Further work concerns reachability only and cannot affect the 2 unknowns, since r2-a1
  refscan.out (whole PRG) already excludes absolute words and immediate lo/hi pairs for $AEA1/$AEA2/$F857/$F858.
- Gameplay (analysis/scenarios.json): title, menu, all modes, Pass Stamp to level 8, natural Level-1 and
  Level-3 clears, fail path, ending crown and post-ending all visited. Only deferred item: full natural
  play of Levels 2, 4-6 and Studio 8-11, which differ only in bounded move-list data (L005/L009);
  diminishing value, no connection to unknown bytes. No practical shortcut has credible prospect of new
  structural evidence.
- L005 sub-structure, StampCount bound (MoveListPtr[12]): documentation only, no byte impact.

## Compact final rejection review ($AEA2 file 0x6EB2 PRG bank 3; $F858 file 0xF868 PRG bank 7 fixed; each one $60)
- Candidate claims: (i) generic data/fill; (ii) dead RTS code; (iii) alignment filler; (iv) out-of-range
  indexed data; (v, new this round) a record terminator/count byte for PadMarkerSprite.
- Decisive evidence: r1-a1 run5.out (0 reads/fetches of both bytes); r2-a1 refscan.out (no whole-PRG
  absolute or immediate-pair reference); r2-a1 survey60.out ($F857-$F858 is the ROM's only RTS;RTS pair; no
  other stray byte after an inline data block); DmcSfxSample domain max $20 (DMC_SampleTable,y ends at $F823);
  r3-a1: all DrawOnePiece/WritePiece users take fixed 4-byte records with no terminator (rules out (v)).
- What it rules out: (iii), (iv), (v), and any referenced or executed role. It does not separate (i) from (ii).
- Constraints combined: byte value is an opcode ($60); single byte; preceded by non-fallthrough
  (data $03 / RTS) and followed by observed code; no uniform run, record or fill-value precedent.
- Strongest competing interpretation: leftover RTS of removed code vs stray byte. Both predict zero
  references and zero accesses, so no static or runtime test discriminates them; evidence-policy states an
  unreferenced return opcode alone is insufficient for code, and nothing supports non-code.
- Result: code-vs-data ambiguity is material; no supported proposal or revised test. Keep both unknown.
  Reopen only if a new reference/consumer or a comparable pattern appears.
