# Round 4 disassembly handoff (Cowboy Kid, NES MMC3) - pass-004

Status: COMPLETED pass (not interrupted). Input pass-003, output checkpoint pass-004.
Annotation-only: no byte, kind or classification change.

ROM classification: 100.00% (524304 / 524304 bytes classified; 0 bytes unknown).

## Checkpoint and verification
- maps/pass-004.json, generated/pass-004 and analysis/pass-004-verification.json: ok true,
  byte_identical true. Map sha256 d78b72a0af10...0053.
- map.validate ok. analysis/state.json == maps/current.json == maps/pass-004.json.
- Per bank: 0 unknown in every PRG bank and in CHR. Code 73485 B, Data 188675 B, Image 262144 B
  (same as pass-003). There are 1894 regions.
- input/game.nes is unchanged (sha256 f020fe86...). The configured binary was used via
  `run.py serve`, and the toolkit was not modified. My server is stopped. Scratch was
  removed.

## Changed physical ranges (all Data, Static; for commentary sync)
All 9480 bytes below were already classified Data. The replaced byte set equals the new byte
set.

| Physical [start,end) | Bank:CPU | Region id | Now |
|---|---|---|---|
| 29930-30631 | 3:$A000- | 12 (shrunk) | generic data |
| 30631-30663 | 3:$B797 | 1889 new | Stage 3 event-script pointer table (16 words), conf 0.9 |
| 30663-30937 | 3:$B7B7 | 1890 new | Stage 3 event scripts (contiguous block), conf 0.9 |
| 30937-31891 | 3:$B8C9 | 1891 new | starts the Stage 3 text-script pointer table; rest generic |
| 31891-31923 | 3:$BC83 | 1892 new | Stage 4 event-script pointer table |
| 31923-32118 | 3:$BCA3 | 1893 new | Stage 4 event scripts |
| 32118-32784 | 3:$BD66 | 14 (moved start, enlarged) | starts the Stage 4 text-script pointer table; rest generic |
| 136249-138845 | 16:$8000+ | 112 (shrunk) | generic data |
| 138845-138877 | 16:$9E4D | 1894 new | Stage 5 event-script pointer table |
| 138877-139060 | 16:$9E6D | 1895 new | Stage 5 event scripts |
| 139060-139280 | 16:$9F24 | 1896 new | starts the Stage 5 text-script pointer table; rest generic (to bank end) |
| 140383-141819 | 17:$A44F | 115 (shrunk) | generic data |
| 141819-141851 | 17:$A9EB | 1897 new | Stage 8 event-script pointer table |
| 141851-142086 | 17:$AA0B | 1898 new | Stage 8 event scripts ($AA0B-$AAF5) |
| 142086-143978 | 17:$AAF6 | 116 (moved start, shrunk) | starts the Stage 8 text-script pointer table; rest generic |

- Removed regions (their bytes are absorbed above): 13, 1856, 1857 and 1887.
- Stages use the StageNumber + 1 naming already used in commentary (Stage8 = entry 7).
- No map labels were set. Suggested names are in each region comment:
  - Stage{3,4,5,8}EventScriptPtrs
  - Stage{3,4,5,8}EventScripts
  - Stage{3,4,5,8}TextScriptPtrs

  Data regions cannot have CPU views, so a map label would lack a CPU .org. Commentary already
  owns Stage8EventScriptPtrs and Stage8EventScripts. Commentary should:
  - apply these names with .org;
  - replace the "script ends not established" notes for bank 17 (regions 1887 and 116 are gone);
  - correct the old region-1856 note "tile-id pair list" to the stage-4 event-script pointers.
- Evidence-only changes: 6 Code regions, 333, 390, 1364, 1428, 1503 and 1639 (L015 note).

## Lead outcomes
- **L014: verified, narrowed.**
  - Re-check: analysis/round-04/tools/l014check.py; apply script analysis/round-04/tools/apply.py.
  - All four entries pass the same four independent constraints: the lowest target is the
    table end; each start is preceded by $FF; the last script's first $FF sits right before the
    text table; and the block stays in one bank.
  - Narrowed: text-table length is not claimed. The $04E2 index range is unknown, and some
    words point outside the block.
  - Entries 0, 1, 5, 6, 8 and 9 are unchanged (not clean).
- **L015 item 4: verified and applied.**
  - cov_s5a has 0 offsets outside Code.
  - Six regions now carry the note, including 22:$8DE1 Boss5Update with 140 fetched offsets.
    Provenance stays Static, because the s5a run is artificial state.
- **L015 items 1-3:** still ready, for commentary.
- Gameplay: no new runs. All bytes are already classified, and the remaining stage 3/6/7 boss
  rooms are deferred with a known recipe (r03-a exitscript.py).

## Toolkit
No new toolkit issues found (analysis/toolkit-issues.md; there is one design note about Data views).

## Recommendation
Commentary: sync pass-004 (structural splits in banks 3/16/17, plus 6 evidence notes), then
apply the L014 names and the L015 items 1-3. After that, final acceptance can be terminal.
