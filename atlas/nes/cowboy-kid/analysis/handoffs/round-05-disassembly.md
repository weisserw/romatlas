# Round 5 disassembly handoff (Cowboy Kid, NES MMC3) - pass-005

Status: COMPLETED pass (not interrupted). Input pass-004, output checkpoint pass-005.
Annotation-only: region splits of already-classified Data. No byte, kind or classification
change.

ROM classification: 100.00% (524304 / 524304 bytes classified; 0 bytes unknown).

## Checkpoint and verification
- maps/pass-005.json, generated/pass-005 and analysis/pass-005-verification.json: ok true,
  byte_identical true. Map sha256 87f59469eab1...5450.
- map.validate ok. analysis/state.json == maps/current.json == maps/pass-005.json.
- Per bank: 0 unknown in every PRG bank and in CHR. Code 73485 B, Data 188675 B, Image 262144 B
  (same as pass-004). There are 1903 regions.
- input/game.nes is unchanged. The configured binary was used via `run.py serve`, and the
  toolkit was not modified. My server is stopped. Scratch was removed.

## Changed physical ranges (all Data, Static; for commentary sync)
| Physical [start,end) | Bank:CPU | Region id | Now |
|---|---|---|---|
| 30937-30997 | 3:$B8C9 | 1891 (shrunk) | Stage3TextScriptPtrs, 30 words, conf 0.9 |
| 30997-31891 | 3:$B905-$BC82 | 1899 new | Stage3TextStrings ($80-terminated) |
| 32118-32152 | 3:$BD66 | 14 (shrunk) | Stage4TextScriptPtrs, 17 words |
| 32152-32666 | 3:$BD88-$BF89 | 1900 new | Stage4TextStrings |
| 32666-32784 | 3:$BF8A-$BFFF | 1901 new | uniform $FF run to the bank end (generic) |
| 139060-139116 | 16:$9F24 | 1896 (shrunk) | Stage5TextScriptPtrs, 28 words |
| 139116-139280 | 16:$9F5C-$9FFF | 1902 new | Stage5TextStrings, part 1 |
| 139280-140030 | 17:$A000-$A2ED | 1903 new | Stage5TextStrings, part 2 (one label across the seam) |
| 140030-140183 | 17:$A2EE- | 113 (shrunk) | generic data |
| 142086-142140 | 17:$AAF6 | 116 (shrunk) | Stage8TextScriptPtrs, 27 words |
| 142140-142917 | 17:$AB2C-$AE34 | 1904 new | Stage8TextStrings |
| 142917-143978 | 17:$AE35- | 1905 new | generic data (remainder of old 116) |
| 136249-137699 | 16:$8000- | 112 (shrunk) | generic data |
| 137699-137711 | 16:$99D3-$99DE | 1906 new | shared text string (stage-5 word 15, stage-8 word 12; same bytes as 3:$BC77) |
| 137711-138845 | 16:$99DF- | 1907 new | generic data (remainder of old 112) |

- No map labels were set. The suggested names are in the region comments: Data regions have
  no CPU views, so commentary applies the names with .org.
- Comments on 1891, 14, 1896 and 116 no longer say "only the start is established".

## Lead outcomes
- **L016: verified and applied.**
  - Re-check: the r04-a textext.py re-run, plus analysis/round-05/tools/l016check.py. The
    independent additions:
    - every table word is a $80-preceded string start;
    - D6 (whose table values reach $16) and F2 are absent from the decoded scripts;
    - TypeTextStep's $80 terminator was confirmed.
  - Apply: analysis/round-05/tools/apply.py.
  - The claim was extended to include the shared $99D3 string.
  - Entries 0, 1, 5, 6, 8 and 9 are still deferred (low prospect).
- **ExitSearchMode (4-byte records):** re-checked in source and recorded in investigation.md.
  - On the SearchAreaExit path, mode != 0 sets AreaEntryMode 2, which skips the reads of
    bytes 4/5.
  - Only EvtCmd_F2 could read them, and it is not used in entries 2/3/4/7.
- Gameplay: no new runs (100% classified; the ending was visited earlier, S23).

## Toolkit
No new toolkit issues found (analysis/toolkit-issues.md).

## Recommendation
Commentary should:
- sync pass-005;
- add the Stage{3,4,5,8}TextScriptPtrs / TextStrings labels with .org (stage 5 spans the
  bank-16/17 seam);
- resolve the uncertainties.md text-table length and ExitSearchMode items.

After that, final acceptance can be terminal.
