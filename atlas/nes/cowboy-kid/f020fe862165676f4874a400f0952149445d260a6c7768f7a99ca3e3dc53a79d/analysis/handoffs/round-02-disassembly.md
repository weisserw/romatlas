# Round 2 disassembly handoff (Cowboy Kid, NES MMC3)

Status: pass COMPLETED. All bytes classified (0 unknown). Not a claim of full
reachability, semantic understanding or editorial completion: the 1010 new code bytes are
Static structural code with reachability unknown (except the bank-10 RTS-table handlers).

ROM classification: 100.00% (524304 / 524304 bytes classified; 0 bytes unknown).

## Checkpoint / verification
- Input: pass-001 (verified). Output: **pass-002** — maps/pass-002.json, generated/pass-002,
  analysis/pass-002-verification.json -> ok true, byte_identical true
  (map_sha256 edbfbb4c364aa1c9138a914b45810557cf1135b34b427a9b24495066d76c146a).
- analysis/state.json and maps/current.json equal maps/pass-002.json; map.validate ok;
  analysis.unknown total 0. 1888 regions; Code 73485 B, Data 188675 B, Image 262144 B.
- input/game.nes unchanged (sha256 checked by run.py). Toolkit not modified.
- Method: redirect proposals reviewed one by one (decode listings with context, checkprop.py
  re-run: exact partition of the 2934-byte complement, legal decode, no overrun, all
  control targets in classified/proposed code), then 101 map.annotate calls (Static
  provenance; code views use the effective PRG bank context of the neighbouring classified
  code in the same bank: pair [2n,2n+1,30,31] variants or fixed [-,-,30,31]). Apply script:
  /root/rascratch-ck-r2 (scratch, removed) — logic summarised here.

## Proposal review (analysis/redirect/r01-a/proposals.json, ledger.md)
Accepted as Code (40 proposals, 1010 B), each with ledger evidence text, "no known caller,
reachability not claimed" (conf 0.8):
30:$CD92 $CE59 $CEB3 $CF0A $D47C $D668; 31:$ECE2 $F70C; 16:$82D5 $8363; 18:$869F $881D
$8995; 19:$B4F1; 23:$A793 $ADE2; 24:$9678; 25:$A0C3 $A368 $A3B0; 26:$8165 $8439 $858F
$85BB $8655 $8DF2 $9A18; 27:$A7CE; 28:$8102 $8EA6 $936B; 29:$A3F0 $A525.
- L008 bank-10 handlers 10:$827C(+$8287) $8422 $8711 $87C2: Code conf 0.9, reachability by
  static RTS-table dispatch (MusicCmdTable/SfxCmdTable word-1 entries); no observed fetch.
- Weak stubs decided:
  - 30:$CB82 (lda #9/clc/rts, 4 B) — ACCEPTED code, conf 0.6: three coherent instructions in
    the middle of SubtractDigit inside the fixed code bank, same A/C return contract as the
    routine's other exits (borrow digit 9); no data reader, no data-shaped context.
  - 17:$B3A8 (lda #$FF/rts) — ACCEPTED code, conf 0.6: paired alternate exit directly after
    PickupOverrideBits' lda #0/rts, followed by code; same 0/$FF convention.
  - 17:$B9BD (jmp $BAC7 StartAreaEventAndLeave) — ACCEPTED code, conf 0.6: identical to the
    classified tail at $BAC4, sits after RewardByEntry's $FF terminator (reader stops there)
    and before code at $B9C0.
  - 18:$992F (lone $60) — REJECTED as code: an unreferenced lone return opcode lacks code
    structure (evidence-policy); the preceding `jmp $9930` explicitly skips it. Classified as
    1-byte generic Data (conf 0.5, role not claimed). Reopen only if a branch into it is found.
Accepted as Data (60 proposals, 1923 B + 1 B above):
- L009 consumer-proven extents (conf 0.9, role in comment): 16:$84E7 TriggerBoxes tail,
  18:$8D99 GalleryPositions tail, 18:$8E58 WalkerPositions tail, 28:$8084 pair-$0E far-call
  words 66-72, 17:$B9AC RewardByEntry tail, 18:$86D1 stage bit masks, 31:$F707 and
  18:$8818/19:$B4EC/23:$ADDD -4 progression continuations, 19:$A193 card/seat graphics,
  18:$8010 and 18:$8020 pair-9 header words/pointer table/records.
- L010 generic data (conf 0.7, no layout claimed): all remaining ledger-C ranges (data banks
  0/2/3/4/8/9/11/12/15, music streams in 10/11, ride/metasprite records in 16, event-script
  bytes in 17, sparse tables in 24/27/28/29, 19:$A145, 21:$ACA8 (pointer words; range
  starts mid-word, so no word-table layout claimed), 26:$8032).
Rejected: none other. Narrowed: none.

## Per-bank counts (bytes) after pass-002
| Bank | Code | Data | Unknown | Changed in pass-002 (C/D bytes) |
|---|---|---|---|---|
| PRG 0 | 0 | 8192 | 0 | 0/134 |
| PRG 1 | 0 | 8192 | 0 | 0/0 |
| PRG 2 | 0 | 8192 | 0 | 0/22 |
| PRG 3 | 0 | 8192 | 0 | 0/62 |
| PRG 4 | 0 | 8192 | 0 | 0/66 |
| PRG 5 | 0 | 8192 | 0 | 0/0 |
| PRG 6 | 0 | 8192 | 0 | 0/0 |
| PRG 7 | 0 | 8192 | 0 | 0/0 |
| PRG 8 | 0 | 8192 | 0 | 0/46 |
| PRG 9 | 0 | 8192 | 0 | 0/189 |
| PRG 10 | 2260 | 5932 | 0 | 71/67 |
| PRG 11 | 0 | 8192 | 0 | 0/78 |
| PRG 12 | 295 | 7897 | 0 | 0/32 |
| PRG 13 | 0 | 8192 | 0 | 0/0 |
| PRG 14 | 0 | 8192 | 0 | 0/0 |
| PRG 15 | 0 | 8192 | 0 | 0/55 |
| PRG 16 | 992 | 7200 | 0 | 49/371 |
| PRG 17 | 2922 | 5270 | 0 | 6/86 |
| PRG 18 | 6284 | 1908 | 0 | 178/291 |
| PRG 19 | 3497 | 4695 | 0 | 22/318 |
| PRG 20 | 3 | 8189 | 0 | 0/0 |
| PRG 21 | 337 | 7855 | 0 | 0/25 |
| PRG 22 | 5848 | 2344 | 0 | 0/0 |
| PRG 23 | 4064 | 4128 | 0 | 48/5 |
| PRG 24 | 6670 | 1522 | 0 | 3/12 |
| PRG 25 | 1994 | 6198 | 0 | 19/0 |
| PRG 26 | 6439 | 1753 | 0 | 150/14 |
| PRG 27 | 6005 | 2187 | 0 | 36/8 |
| PRG 28 | 7513 | 679 | 0 | 57/30 |
| PRG 29 | 2756 | 5436 | 0 | 24/8 |
| PRG 30 | 7926 | 266 | 0 | 320/0 |
| PRG 31 | 7680 | 512 | 0 | 27/5 |
| Header | 0 | 16 | 0 | 0/0 |
| CHR | 0 | 0 (Image 262144) | 0 | 0/0 |

## Physical ranges whose classification changed (for the commentary phase)
All previously UNKNOWN; no existing region was altered or relabelled (pass-001 labels and
names preserved). Comments carry suggested routine roles; no map labels were added, so
commentary names stay authoritative.
Changed physical ranges (offset..end exclusive, kind, bank:CPU):
- 39..59 (20 B) Data 0:$8017
- 780..816 (36 B) Data 0:$82FC
- 1020..1056 (36 B) Data 0:$83EC
- 5134..5154 (20 B) Data 0:$93FE
- 7392..7414 (22 B) Data 0:$9CD0
- 20520..20542 (22 B) Data 2:$9018
- 29910..29930 (20 B) Data 3:$B4C6
- 31902..31926 (24 B) Data 3:$BC8E
- 32114..32132 (18 B) Data 3:$BD62
- 33049..33078 (29 B) Data 4:$8109
- 34013..34050 (37 B) Data 4:$84CD
- 70963..70984 (21 B) Data 8:$9523
- 73136..73161 (25 B) Data 8:$9DA0
- 76741..76801 (60 B) Data 9:$ABB5
- 77636..77703 (67 B) Data 9:$AF34
- 81143..81174 (31 B) Data 9:$BCE7
- 81383..81414 (31 B) Data 9:$BDD7
- 82572..82594 (22 B) Code 10:$827C — MusicCmd $81/$82 handlers (inc/dec $041B,x)
- 82994..83005 (11 B) Code 10:$8422 — MusicCmd $8F handler (dec $03C8,x)
- 83745..83762 (17 B) Code 10:$8711 — SfxCmd entry 2 handler
- 83922..83943 (21 B) Code 10:$87C2 — SfxCmd entry 7 handler
- 87622..87648 (26 B) Data 10:$9636
- 87875..87901 (26 B) Data 10:$9733
- 89746..89761 (15 B) Data 10:$9E82
- 91542..91566 (24 B) Data 11:$A586
- 91668..91704 (36 B) Data 11:$A604
- 91705..91723 (18 B) Data 11:$A629
- 98608..98625 (17 B) Data 12:$8120
- 106374..106389 (15 B) Data 12:$9F76
- 123186..123241 (55 B) Data 15:$A122
- 131813..131843 (30 B) Code 16:$82D5
- 131955..131974 (19 B) Code 16:$8363
- 132343..132361 (18 B) Data 16:$84E7 — TriggerBoxes records 0..4 tail
- 133396..133418 (22 B) Data 16:$8904
- 133460..133542 (82 B) Data 16:$8944
- 133643..133690 (47 B) Data 16:$89FB
- 133945..133996 (51 B) Data 16:$8B29
- 134157..134222 (65 B) Data 16:$8BFD
- 134309..134322 (13 B) Data 16:$8C95
- 135396..135417 (21 B) Data 16:$90D4
- 135939..135964 (25 B) Data 16:$92F3
- 136042..136055 (13 B) Data 16:$935A
- 136235..136249 (14 B) Data 16:$941B
- 140183..140197 (14 B) Data 17:$A387
- 140364..140383 (19 B) Data 17:$A43C
- 141971..142007 (36 B) Data 17:$AA83
- 144312..144315 (3 B) Code 17:$B3A8
- 145852..145869 (17 B) Data 17:$B9AC — RewardByEntry tail
- 145869..145872 (3 B) Code 17:$B9BD
- 147488..147492 (4 B) Data 18:$8010 — Pair-9 header data words
- 147504..147728 (224 B) Data 18:$8020 — Pair-9 header words + pointer table + 3-byte records
- 149167..149217 (50 B) Code 18:$869F — Stage clear -> poster board transition routine
- 149217..149225 (8 B) Data 18:$86D1 — Stage bit-mask table (01..80)
- 149544..149549 (5 B) Data 18:$8818 — -4 progression continuation
- 149549..149571 (22 B) Code 18:$881D — Object flip helper copy
- 149925..150031 (106 B) Code 18:$8995 — Object displacement step via table $89FF
- 150953..150977 (24 B) Data 18:$8D99 — GalleryPositions tail
- 151144..151169 (25 B) Data 18:$8E58 — WalkerPositions tail
- 153919..153920 (1 B) Data 18:$992F — Bypassed byte (decodes as RTS); generic data, code-vs-pad ambiguity noted in round-02 handoff.
- 155989..155997 (8 B) Data 19:$A145
- 156067..156372 (305 B) Data 19:$A193 — Card/seat graphics data
- 161020..161025 (5 B) Data 19:$B4EC — -4 progression continuation
- 161025..161047 (22 B) Code 19:$B4F1 — Object flip helper copy
- 175288..175313 (25 B) Data 21:$ACA8
- 190371..190397 (26 B) Code 23:$A793 — Busy-wait delay loop copy
- 191981..191986 (5 B) Data 23:$ADDD — -4 progression continuation
- 191986..192008 (22 B) Code 23:$ADE2 — Object flip helper copy
- 202376..202379 (3 B) Code 24:$9678
- 202605..202617 (12 B) Data 24:$975D
- 205011..205014 (3 B) Code 25:$A0C3
- 205688..205691 (3 B) Code 25:$A368
- 205760..205773 (13 B) Code 25:$A3B0 — Random pick from 8-entry table $A359
- 213058..213072 (14 B) Data 26:$8032
- 213365..213377 (12 B) Code 26:$8165
- 214089..214125 (36 B) Code 26:$8439
- 214431..214453 (22 B) Code 26:$858F — Cell-class-3 test ($DF/$E0)
- 214475..214486 (11 B) Code 26:$85BB
- 214629..214631 (2 B) Code 26:$8655
- 216578..216640 (62 B) Code 26:$8DF2 — Push object X by +/-2 by facing
- 219688..219693 (5 B) Code 26:$9A18
- 223198..223234 (36 B) Code 27:$A7CE — Object world->screen conversion
- 227982..227990 (8 B) Data 27:$BA7E
- 229524..229538 (14 B) Data 28:$8084 — Pair-$0E far-call word-table entries 66-72
- 229650..229689 (39 B) Code 28:$8102
- 233142..233153 (11 B) Code 28:$8EA6
- 233671..233683 (12 B) Data 28:$90B7
- 234363..234370 (7 B) Code 28:$936B
- 235415..235419 (4 B) Data 28:$9787
- 237999..238007 (8 B) Data 29:$A19F
- 238592..238599 (7 B) Code 29:$A3F0
- 238901..238918 (17 B) Code 29:$A525
- 248722..248726 (4 B) Code 30:$CB82 — SubtractDigit borrow-9 exit (lda #9/clc/rts)
- 249250..249268 (18 B) Code 30:$CD92 — QueueVramRows alternate entry (A/X + nibble header from (Tmp00))
- 249449..249488 (39 B) Code 30:$CE59 — PPUMASK bit set/clear stubs -> WritePpuMask
- 249539..249565 (26 B) Code 30:$CEB3 — NametableAddrToPixel (inverse of PixelToNametableAddr)
- 249626..249636 (10 B) Code 30:$CF0A — DisableNmi
- 251020..251185 (165 B) Code 30:$D47C — UploadBuffer helpers: fill $FF / copy block / set attribute cells
- 251512..251570 (58 B) Code 30:$D668 — WriteTileAt variant ($1E/$1F base) and ClearScreen helper
- 257266..257271 (5 B) Code 31:$ECE2 — FarCall $12 stub
- 259863..259868 (5 B) Data 31:$F707 — SpriteCenterOffsets continuation
- 259868..259890 (22 B) Code 31:$F70C — Object flip helper (Obj_AnimFrame bit7 -> attr bit6)

## Leads
L001, L002, L008, L009, L010 verified/consumed; L005, L006 superseded (already folded into
L009/L010); L004 left ready/deferred (below); L003 (optional semantic labels) and L007
(verified) unchanged. Pass record added to analysis/leads.json.

## Gameplay
No new emulator scenarios this round. L004 final boss / ending: deferred (scenarios.json S19).
Missing fact: what clears PauseFlag and starts BossPhase in area $83 (entry $A8). Round-1
redirect showed forcing BossPhase / BossFightCleared outputs does not place the boss; retrying
patches without that contract would be an unchanged retry. Suggested redirect question:
trace statically which event command / entry-$A8 handler (Stage8EntryEvents 28:$9805,
FinalBossDamage 22:$9B01) writes BossPhase and PauseFlag, then patch that precondition.

## Next tasks
- Commentary: sync commentary/ to pass-002; name/explain the 40 new code regions (comments
  give suggested roles) and the new data ranges; 18:$992F note as bypassed byte.
- Redirect (optional): L004 boss-start contract; reachability of library helpers (likely
  linked-but-unused) is not needed for classification.

## Toolkit
No new toolkit issues found in this pass; existing TK-001..TK-003 in analysis/toolkit-issues.md
(no blockers).
