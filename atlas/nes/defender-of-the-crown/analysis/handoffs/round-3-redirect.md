# Round 3 redirect handoff (attempt r3-a1)

Recommendation: **no further classification round needed; proceed to final acceptance (editorial audit).**
No ready classification leads. L-021 is an editorial item (0 B) for the final audit. L-019 is superseded by it.

- Input checkpoint: pass-005 + round-3 commentary.
  - Classification: 100.00% (262160 / 262160; 0 unknown).
  - maps/current.json = maps/pass-005.json, sha256 0201ad25...
- What this redirect changed: research and lead records only. Map, state, source and ROM are unchanged; input/game.nes
  sha256 is still 7d473354...
- Research directory: analysis/redirect/r3-a1/. r1-a1 and r2-a1 are untouched.
- Contents of analysis/redirect/r3-a1/:
  - tools/: consist.py, xref.py, ftsample.py, rpcd.py, plus the probe scripts used to reach the menu.
  - outputs: consist.out, xref.out, ft_*.json, q9-findings.json.
  - backups: leads.before.json, scenarios.before.json.

## (a) Is any existing classification wrong? No contradicting evidence found
- **consist.py: map vs. all retained observed evidence.**
  - Evidence used: round-1 observed contexts plus the r1-a1 coverage and read captures of 7 scenarios.
  - Instruction fetches: 5532 observed fetch offsets. 0 fall outside Code, and 0 land mid-instruction under a
    linear decode of every Code region.
  - Decode integrity: every Code region decodes to exactly its end, with no unofficial opcodes inside Code.
  - Data reads (banks 10-14): 0 reads in Code land on a byte that is neither an operand nor an opcode start.
  - The 26 opcode-start reads without a matching fetch are explained:
    - 19 are dummy reads after a taken branch;
    - 7 (bank 11 $AC26-$AC30, bank 14 $9C1A) follow a jsr or a lone instruction and are consistent with the
      known gaps in coverage paging (TI-004).
- **xref.py: static cross-references (bank-aware: $C000+ → bank 15; $8000-$BFFF → own bank).**
  - Every jsr, jmp and branch target lands on a Code instruction start, except the two documented L-016 stale
    targets ($B4AB jsr $D3A7, $A2DF jsr $CDF6).
  - Absolute data operands into Code: only lda $C286 and the documented text-table bases $D7D5,x / $D7F5,x/y.
    These bases are indexed with x ≥ $80 / ≥ $20, so the actual reads land in TextTablesAndDictionary at $D815+.

## (b) Q-9 frame-table extents: answered
Evidence: q9-findings.json F1-F7; lead L-021.

**Consumer.** DrawObject does `lda (ObjFrameTabLo/Hi),y` with y = ObjFrame. ftsample.py samples the table pointer
and frame each frame and records the (table, frame) pairs seen.

**F1. Bank 14 $9588 / $9598 / $95A8: three 16-entry tables, one per SiegeShotType.**
- Object 1's script switches on SiegeShotType ($066C):
  - boulder → $9598;
  - Greek fire → keeps $9588;
  - disease → $95A8.
- All three cases then share the same script, so they share one frame domain.
- Observed, with the game's own ammunition menu choice and only the pointer position written (new scenario S-015):
  each table is used up to frame 15.
- Result: the residue $959C-$95A7 and $95AC-$95B7 is table content. $95A8+16 = $95B8, the object-0 script.
- The static q6 walker had under-approximated: it gave event handlers the object's initial table only.

**F2. $9630-$9635 (`87 00 00 50 F1 95`): an orphan script case.**
- What it does: step frame 7, then goto $95F1.
- Why it is orphaned: the DefenderLossScale switch table $95F6 has exactly 8 entries and ends at its first case
  ($9606). Its cases are 6-byte records for frames 0-6, and $9630 is the frame-7 record of the same series.
- Tables $9636 and $963E have 8 entries each, bounded by $963E and the event table $9646. So $963D and $9645 are
  entry 7.
- No word reference to any of these addresses. Reachability is not claimed.

**F3. Bank 13 $A0A3-$A0A7: an unreferenced EndScene 3 / frame 0 tail.**
- It is a copy of the scene-1 template, where the same tail at $9EBE is reached via CallAndBranch $A29D.
- Scene 0 lacks that call.

**F4. Scene-0 tables $A0FB-$A105 and $A106-$A110: 11-entry copies of scene 1's tables.**
- They are byte-identical to $9F3E / $9F49, which scene 1's scripts use for frames 0-10.
- They are bounded by the next table and by the input table $A111.
- Observed (raid): frames up to 6.

**F5. $AEAE: 10 entries, bounded by $AEB8.**
- Entries 5-9 are $00 and are never selected.
- Observed (tournament): frames 0-4.

**F6. Bank 12 $9B34-$9BFF (204 B): stale copy of ShapeSet17Gfx $9CB4-$9D7F.**
- 204/204 bytes identical.
- It fits an older layout with the graphics base $180 lower.

**F7. Bank 10 $865F-$86FF (161 B): stale copy of Picture08Screen nametable bytes (bank 3 $9A8F-$9B2F).**
- 161/161 bytes identical. $865E does not match.

All of these ranges are already Data. Only notes, labels and extents change, so this does not justify a
disassembly round. Apply L-021 in the final editorial audit and re-verify with commentary.py verify.

## (c) S-014 rescue scene: kept deferred
- Scene 7's frame table $A24A is fully covered statically, with no adjacent residue.
- No classification on the rescue path is in question, so a run would only add Observed provenance.
- The reason is recorded in analysis/scenarios.json.

## Compact rejection review: Q-10 low-confidence classifications
All bytes are classified; this review checks whether any judgement call should be reversed.

| Group | Claim | Decisive evidence | What it rules out | Strongest competing reading | Verdict |
|---|---|---|---|---|---|
| L-016 stale copies (77 B) | Instruction encodings of older-build code | Aligned, rts-terminated, byte-identical (except targets) to live code. Examples: $F799-$F7AC = live $F7DC-$F7EF (copies.txt); bank 13 $A2D0+ = $A2AD/$A2B5/$A2BF. xref shows the only bad targets are the 2 documented ones. | Generic data: the bytes are a code image | Unreferenced data that happens to copy code | **Holds.** Code is the more specific supported role. Conf 0.5 and the non-functional note are honest. |
| L-017 rts / clc-rts (12 B) | Code bytes inside contiguous code streams | Classified code on both sides of each byte, the same idiom is already classified elsewhere, and no data reader (consist/xref: 0 reads or operands) | A multi-byte data object (there is no room) | 1-byte fill | **Holds.** A 1-2 byte gap between instructions in a code stream has no data role. |
| L-020 fragments (12 B Code) | Stale instruction fragments $F7ED, $F871, $F87B | They decode as `jsr $C08F` / `sta $FFFD; rts` / `lda #2; jsr $A265`, matching neighbouring stale code. The InstrumentTable boundary at $F86F is consumer-defined (16 × 8-byte records). | — | Data residue | **Holds** for consistency with L-016. Conf 0.4. |
| L-020 orphan bytes (6 B Data) | $F799, $F870 (orphan operand bytes); four lone $00 separators | No instruction can start there consistently with aligned neighbours; BRK has no handler role (IRQ/BRK vector → bare RTI) | Code | Assembler separators | **Holds.** Generic data, no meaning claimed. |

No revised inference survives that would change a kind or a boundary. Revisit triggers stay as recorded: a reader or
consumer for any of these bytes, or an older-build image.

## Deferred / closed avenues
- **Frame-7 orphan path ($9630) and scene-0 frames 7-10:** the reachability question is closed negatively. No
  selector produces those values (DefenderLossScale stays in 1..6; scene-0 scripts select at most frame 8). No
  further experiment would change classification.
- **$963E/$9636 frames > 0:** need a wall breach during the siege. This is labels only; the static switch domain
  already bounds them.
- **Static walker fix** (give handlers every table an object can hold): not needed now, since the runtime and
  switch-table evidence settle the extents.

## Toolkit
No new toolkit issues found in this phase. TI-001..TI-004 are unchanged (analysis/toolkit-issues.md). The 7 unmatched
reads above are consistent with TI-004 (coverage paging).

Housekeeping: while stopping the relay, a broad `pgrep -f` pattern matched my own shell. Afterwards only this
workspace's own relay and serve processes (by PID) were stopped. The other workspace's serve (PID 25694) was not
touched.
