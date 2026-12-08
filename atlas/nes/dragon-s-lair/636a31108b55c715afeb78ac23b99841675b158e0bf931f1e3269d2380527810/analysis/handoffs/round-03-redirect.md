# Round 3 — redirect handoff (attempt r03-a)

Status: **done.** Ready leads found (region role/boundary refinement, provenance, evidence text). No
classification change; ROM not declared complete.

## Input and identity
- Input: commentary-004 (map = pass-003, sha256 e8a953dc...). 100.00% classified (131088/131088), 0 unknown;
  unknown complement empty.
- Changed only research/lead records: analysis/redirect/r03-a/ (README.md), leads.json, scenarios.json,
  investigation.md, progress.md. ROM, map, state.json, source, commentary and toolkit untouched.

## Findings
1. **(a)+(b) Bank 5 $8869-$898B** (b5_spots_walk.out; static, immutable ROM read + consumer code).
   - ScoreDigitColumns: UpdateScoreDisplay (bank 5) indexes it with x in exactly 0-14 (player digits
     0-9, or x<5 → x+10; other-player digits 0-4). Extent $8869-$8877 (15 B).
   - Hit_Class28_Special ($C701, maps bank 5 first) gets its list pointer only from immediates
     ($887C for CurLevel 0, $888A otherwise) and walks [X limit, VRAM] records forward until
     BoxBX < limit-6. There is no explicit end test; a limit of $FFFF is the effective sentinel.
   - Hit28SpotsLevel0 = 2 records $887C-$8883 + $FFFF at $8884-$8885.
     Hit28SpotsOther = 64 records $888A-$8989 (limits strictly increasing $0060-$0AF0) + $FFFF at
     $898A-$898B, ending exactly at BgFrameLo $898C.
   - **Map defect:** the region boundary at $8989 splits record 63 (F0 0A 5E 23 at $8986-$8989). Region
     3096 ($8989-$898B, conf 0.7) describes itself as the "tail of record 5E 23 FF FF", which is
     misaligned. Its real role: last byte of record 63 + list sentinel.
   - $8878-$887B (68 00 4D 23) and $8886-$8889 (58 00 4B 23) have the record format (they continue the
     VRAM $234B-$234F plank sequence) but lie outside both walks and the ScoreDigitColumns domain; no
     operand or label reference. They are unreferenced spot-format records. "Unused" is not claimed.
2. **(c) StepList_8742.** Every writer of ScriptPtrA/B/C and EventActorPtrs was listed: the immediates name
   other lists; VramAddr-sourced stores are actor-block pointers; ScriptStepD (EventActorPtrs) has no
   caller. The raw word $8742 occurs only in 5 generic-data spots. So no loader exists in decoded code.
   The format claim stands on its own: its jump word $8743 points to its own byte 1, the convention of
   the 5 loaded neighbours. Nothing more to test; stopped.
3. **(d) Bank-6 links, NATURAL** (R03A-S1, bank6_load_attrib.json; options → START, no edits, 400 frames,
   0 dropped).
   - lda LevelDescPtrLo/Hi,x ($FBA7/$FBAC) reads bank 6 $81E2/$81EA.
   - lda LevelMusicTable,x ($FDD8) reads bank 6 $BE93.
   - lda PalettePtrTable,x ($C1CA/$C1D0) reads bank 6 (13×, title fade and level load).
   - All other hits in those CPU windows are unrelated: indirect copies (CopyVramRect bank 5, column
     streamer bank 0, $CAF9 bank 4) or a jsr into bank 5.
   - LoadPalettes still uses its caller's bank; only bank 6 was seen.
4. **(e) Gameplay (artificial, L-025 god-mode contract)** via scripts/god_run.py:
   - **Level-3 boss** (R03A-S2):
     - Lvl3Event_0A0E/0A8E ran, then the boss setup (phase $2C) and the fight.
     - Clearing the boss actor's active flag ($03A2+$0D) made the game's own code set BossDefeated=1
       and LevelGoalFlag=1.
     - After that, holding right moved Dirk left and there was no level exit within 600 frames. Not
       investigated.
   - Level 1 from start to CameraX $04FE (R03A-S3) and level 2 from start to $051C (R03A-S4).
   - Union: 1644 Static opcode offsets in 41 Code regions (bank 4 1239, fixed 400, bank 5 5); 0 fetches
     outside Code. ScriptStepD, Lvl2Event_Unlisted86F8/870B and $848B were not fetched.
   - The checklist marks the level-3 boss visited. 2-player alternation is still deferred: no structural
     question depends on it.
5. **Stale map evidence.** 29 Data regions still carry the generic "Meaning/consumer not established"
   evidence, although commentary documents their consumers (stale_evidence.out). Examples: the step
   lists, LevelDesc*, the sound tables, LevelMusicTable/Hitbox, CHR blocks.

## Ready leads (analysis/leads.json)
- **L-028 (medium):** split/merge map regions 2513+3096 into:
  - ScoreDigitColumns 84089+15
  - unreferenced record 84104+4
  - Hit28SpotsLevel0 84108+10
  - unreferenced record 84118+4
  - Hit28SpotsOther 84122+258 (records + sentinel)

  Impact: fixes the record-splitting boundary and replaces the 0.7 window with consumer-backed roles.
  0 classification bytes.
- **L-029 (low):** replace the "assumed bank 6" wording for $81E2/$81EA, $BE93 and $8798 with the
  natural observation. Commentary/evidence only.
- **L-030 (low):** refresh the evidence strings of 29 Data regions from the documented consumers. No
  boundary change apart from L-028.
- **L-031 (low):** artificial provenance upgrade of 1644 opcode offsets, the same procedure as L-025.
  Replay recipe is in the lead.
- L-027 is marked verified (applied in commentary-004).

## Decision
**One narrow disassembly → commentary cycle is warranted**, then the final editorial audit/acceptance.
- L-028 corrects a wrong map boundary/role and L-030 corrects map evidence that contradicts the source.
  Both are map edits that only the disassembly phase may make and checkpoint.
- L-031 is cheap to batch into the same pass.
- L-029/L-030 wording then goes to commentary.
- No further redirect research is planned unless the cycle raises new questions.

## Rejection review (compact; evidence-policy.md)
- **$8878-$887B / $8886-$8889 as live list records.**
  - Decisive evidence: both list bases are immediates ($C718/$C723), the walk only goes forward from
    them, and ScoreDigitColumns' index is at most 14.
  - What this rules out: any read by the known consumers.
  - Strongest competing reading: a list that was shortened by moving the pointer (development
    leftover). It is consistent with the record format but cannot be shown.
  - Outcome: generic data with a format note. Proposed in L-028.
- **StepList_8742 loader.**
  - Decisive evidence: the complete list of writers (finding 2).
  - What this rules out: a static loader in decoded code.
  - Competing reading: a dropped development list, like the unlisted level-2 handlers next to it.
  - Outcome: format role kept on its self-loop constraint. Stopped: no evidence source remains.
- **Other reduced-confidence windows** (bank 3 $848B; bank 4 $83D7, $8F87; bank 5 $B669/$B6C9/$BFC9;
  bank 6 $B7C2/$B962/$BFE2; $FFF8).
  - The r02-a review is reused; its premises are unchanged.
  - The r03-a runs add 0 non-code fetches.
  - Only $8989-$898B had a concrete corrected inference, now L-028.
- **Natural level-3/level-5 boss defeat and the level-3 exit.** Provenance-only. God mode suppresses
  weapon damage (r02-a), so a natural defeat would need unassisted play. Stopped: diminishing value.
- **Static-only code left** (about 6300 B before L-031). Its structural claims rest on decoding and
  control flow, as accepted. The remaining unfetched handlers sit at later camera ranges of levels 1, 2
  and 5 and in unreferenced routines. Further god runs would add only provenance; not pursued now.

## Items for the final audit
- Carried over from round 3: about 569 mechanical local labels; about 150 numeric actor-state pointers;
  record internals documented by range only.
- L-029 wording, the L-030 evidence refresh, and a note on the unreferenced spot records.
- Toolkit: no toolkit issues found (analysis/toolkit-issues.md unchanged).
  Note: trace.configure `range` without `space` did not filter RAM events (space='rom' did). This is
  probably by design and is not filed.
