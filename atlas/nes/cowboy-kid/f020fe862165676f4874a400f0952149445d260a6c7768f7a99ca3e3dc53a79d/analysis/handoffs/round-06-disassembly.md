# Round 6 disassembly handoff (Cowboy Kid, NES MMC3) - pass-006

Status: COMPLETED pass. Annotation-only (L017); 0-byte classification change.

ROM classification: 100.00% (524304 / 524304 bytes classified; 0 bytes unknown).

## Summary
- **Checkpoints:** input pass-005, output pass-006.
- **Verification:** analysis/pass-006-verification.json has ok true and byte_identical true
  (map sha256 646e019a...). map.validate ok.
- **Saved outputs:** state saved to analysis/state.json; exported to maps/current.json, which
  equals maps/pass-006.json. input/game.nes is unchanged.
- **Byte counts:** Code 73485, Data 188675, Image 262144, all unchanged. Every bank has 0
  unknown bytes. There are 1928 regions.
- **L017: verified and applied in full.**
  - The r05-a tool outputs were reproduced identically.
  - An independent re-check passes: analysis/round-06/tools/l017check.py.
  - Handler semantics (E7/E8/FA/DF, RunEventScript, position $14, DrawStageMapText) were
    re-read in source.
  - Apply script: analysis/round-06/tools/apply.py. It asserts that the replaced byte set
    equals the new byte set (14162 B).
  - Details: analysis/investigation.md "Round 6 disassembly".
- **Accept, narrow or reject:** every L017 range was accepted. Nothing was narrowed or
  rejected.
  - Presentation choice: 16:$99D3 stays a separate region (1906), now described as stage-1
    message 3 and shared. Stage1TextStrings is therefore two regions, 1911 and 1907.
- **Not done:** no gameplay or emulator runs, because no question needed them. Code regions
  were not altered.
- **Toolkit:** no new toolkit issues found (analysis/toolkit-issues.md).

## Changed regions (for commentary)
All are Data, Static. L017 structure has conf 0.9; generic remainders have conf 0.8. Each region
comment gives the suggested label.

| Region | Status | Physical [start,end) | Bank / CPU | Role (suggested label) |
|---|---|---|---|---|
| 112 | shrunk | [136249,137093) | 16 $9429-$9774 | generic remainder (unchanged role) |
| 1908 | new | [137093,137103) | 16 $9775-$977E | Stage1EventScriptPtrs (5 words) |
| 1909 | new | [137103,137263) | 16 $977F-$981E | Stage1EventScripts |
| 1910 | new | [137263,137313) | 16 $981F-$9850 | Stage1TextScriptPtrs (25 words) |
| 1911 | new | [137313,137699) | 16 $9851-$99D2 | Stage1TextStrings (part 1) |
| 1906 | re-described | [137699,137711) | 16 $99D3-$99DE | stage-1 message 3, shared (was SharedTextString); suggested Stage1Msg03_SharedText |
| 1907 | shrunk/relabelled | [137711,137863) | 16 $99DF-$9A76 | Stage1TextStrings_Part2 |
| 1912 | new | [137863,137887) | 16 $9A77-$9A8E | Stage2EventScriptPtrs (12 words) |
| 1913 | new | [137887,138034) | 16 $9A8F-$9B21 | Stage2EventScripts |
| 1914 | new | [138034,138078) | 16 $9B22-$9B4D | Stage2TextScriptPtrs (22 words) |
| 1915 | new | [138078,138845) | 16 $9B4E-$9E4C | Stage2TextStrings |
| 113 | shrunk/relabelled | [140030,140078) | 17 $A2EE-$A31D | Stage6EventScriptPtrs (24 words) |
| 1885, 114, 1886 | removed | [140183,140383) | 17 $A387-$A44E | absorbed into 1916 |
| 1916 | new | [140078,140431) | 17 $A31E-$A47E | Stage6EventScripts |
| 1917 | new | [140431,140515) | 17 $A47F-$A4D2 | Stage6TextScriptPtrs (42 words) |
| 115 | shrunk/relabelled | [140515,141819) | 17 $A4D3-$A9EA | Stage6TextStrings |
| 1905 | shrunk/relabelled | [142917,142919) | 17 $AE35-$AE36 | Stage7EventScriptPtrs (1 word) |
| 1918 | new | [142919,142953) | 17 $AE37-$AE58 | Stage7EventScripts (one script) |
| 1919 | new | [142953,142979) | 17 $AE59-$AE72 | Entry9EventScriptPtrs (13 words) |
| 1920 | new | [142979,143166) | 17 $AE73-$AF2D | Entry9EventScripts |
| 1921 | new | [143166,143212) | 17 $AF2E-$AF5B | Entry9TextScriptPtrs (23 words) |
| 1922 | new | [143212,143953) | 17 $AF5C-$B240 | Entry9TextStrings |
| 1923 | new | [143953,143955) | 17 $B241-$B242 | Entry10EventScriptPtrs (1 word) |
| 1924 | new | [143955,143957) | 17 $B243-$B244 | Entry10EventScripts |
| 1925 | new | [143957,143959) | 17 $B245-$B246 | Entry10TextScriptPtrs (1 word) |
| 1926 | new | [143959,143978) | 17 $B247-$B259 | Entry10TextStrings |
| 88 | shrunk | [123241,126574) | 15 $A159-$AE5D | generic head (unchanged role) |
| 1927 | new | [126574,126618) | 15 $AE5E-$AE89 | InteriorEventScriptPtrs (22 words, 4 null) |
| 1928 | new | [126618,126984) | 15 $AE8A-$AFF7 | InteriorEventScripts |
| 1929 | new | [126984,127094) | 15 $AFF8-$B065 | InteriorTextScriptPtrs (55 words) |
| 1930 | new | [127094,128684) | 15 $B066-$B69B | InteriorTextStrings |
| 1931 | new | [128684,131088) | 15 $B69C-$BFFF | generic tail of former 88 (starts with a word list) |
| 75 | shrunk/relabelled | [100096,100126) | 12 $86F0-$870D | StageMapTextLists (15 words; entry-11 script table) |
| 1932 | new | [100126,100235) | 12 $870E-$877A | StageMapTextListData (list records + entry-11 scripts) |
| 1933 | new | [100235,100261) | 12 $877B-$8794 | StageMapTextPtrs (13 words) |
| 1934 | new | [100261,100571) | 12 $8795-$88CA | StageMapTexts |
| 1935 | new | [100571,100965) | 12 $88CB-$8A54 | generic tail of former 75 |

## Commentary tasks
- **Labels:** apply the suggested labels.
- **Relabel 16:$99D3:** change SharedTextString to stage-1 message 3. The pointer words that
  reference it are in the Stage2/5/6/8 and Entry9 text tables.
- **Script-command notes:**
  - DF id,1 chains to another script.
  - DF id with any other value except 2 ends the current script.
  - E7 has the layout sel posA posB; the branch applies only for sel 0-3.
  - The hard-wired branch position $14 is set by PlayersSelectButtons_Loop.
  - Note the three single $FF bytes after a halting DF.
- **Caveat:** note the D6 fallback $C9.
- **Uncertainties:** resolve the uncertainties item "text tables of entries 0/1/5/6/8/9 not
  labelled".
- **Next:** per r05-a, after commentary the workflow can terminate. No open classification
  question remains.
