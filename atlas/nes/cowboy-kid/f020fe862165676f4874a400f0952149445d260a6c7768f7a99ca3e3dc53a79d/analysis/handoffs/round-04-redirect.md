# Round 4 redirect handoff (Cowboy Kid, NES MMC3) - attempt r04-a

Status: COMPLETE. Recommendation: **one more short annotation-only cycle for L016** (0-byte
gain, label/extent refinement plus two commentary open items). This is not a terminal handoff
yet. After L016, the remaining avenues below have no further prospect, so the cycle after it can
be terminal.

## Checkpoint and scope
- Input checkpoint: pass-004 (100.00% classified, 0 unknown, verified byte-identical). The
  commentary gate is met (round-04-commentary.md, audit ok).
- Proposed bytes: 0. Accepted bytes: n/a. The exact unknown complement is empty: 524304 / 524304
  bytes are classified, so no ledger groups remain.
- Research directory: analysis/redirect/r04-a/
  - tools/: textext.py (static extent test), plus run.py and emu.py (copied from r03-a, scratch
    path changed).
  - scratch/ (29 MB):
    - textext.json
    - coverage: cov_s3a / cov_s7 / cov_s7b.json
    - frames
    - snapshots: st2_town.bin, s3a_end.bin, st6_start.bin, s7b_end.bin
    - leads.before.json and scenarios.before.json
- No map, state, source, ROM or toolkit change. input/game.nes is unchanged. The configured
  binary was used through `run.py serve`, and all my servers are stopped. Disk is about 1.9 GB
  free.

## Finding 1 (L016, ready): text-script tables and text-string blocks are bounded
**Prior barrier.** pass-004 narrowed L014: "text-table length not claimed; the $04E2 index range
is unknown and some words point outside the block". I retrieved and re-checked both premises:
- **The index range is recoverable.** $04E2 is written by:
  - ExecuteEventCommand: any byte below $D0 in command position;
  - EvtCmd_D7: its second argument;
  - EvtCmd_D6: from a table;
  - EndStageToSelect: the constant 0.

  The L014 script blocks are already bounded. I decoded them with argument lengths derived from
  the 28:$89xx handlers (their EventScriptNextByte calls).
  - The key correction is that FC/FD are followed by two branch-position bytes, which
    PlayersSelectButtons and ShopPurchaseStep read at CutsceneScriptPos.
  - A linear decode misreads those bytes as message ids (for example $25 and $37 > N). Once
    they are treated as positions, the false counterexamples disappear.
  - The decoder also follows F1 and F0 jumps.
- **The "outside" words are shared messages, not counterexamples:**
  - Entry 3, word 14 -> $BC77. This is the last string of the stage-3 block.
  - Entry 4, word 15 and entry 7, word 12 -> $99D3 (bank 16). That string is byte-identical to
    the one at $BC77 and is also $80-terminated.

**Three independent constraints, all passing** (tools/textext.py; scratch/textext.json):
- **(A)** The lowest pointer target equals table start + 2N.
- **(B)** The message-id domain from the bounded scripts is exactly 0..N-1 for entries 2/3/4.
  For entry 7 its maximum is N-1. No id is >= N.
- **(C)** The text strings (terminated by $80, per TypeTextStep) tile the block with no gaps.
  The last string ends right before an independently known boundary.

| Entry (stage) | Text table (N words) | Strings | Next boundary | Physical splits |
|---|---|---|---|---|
| 2 (3), pair 1 | $B8C9-$B904 (30) | $B905-$BC82 | $BC83 Stage4EventScriptPtrs (L014) | 30937-30997, 30997-31891 (all of region 1891) |
| 3 (4), pair 1 | $BD66-$BD87 (17) | $BD88-$BF89 | $BF8A-$BFFF all $FF (118 B) to bank end | 32118-32152, 32152-32666, 32666-32784 (region 14) |
| 4 (5), pair 8 | $9F24-$9F5B (28) | $9F5C-$A2ED (crosses the bank 16/17 seam in the paired window) | $A2EE word list | 139060-139116, 139116-139280 (region 1896), 139280-140030 (prefix of 113) |
| 7 (8), pair 8 | $AAF6-$AB2B (27) | $AB2C-$AE34 | $AE35 word $AE37, then script-like bytes | 142086-142140, 142140-142917 (prefix of 116) |

The remainders of regions 113 and 116 stay generic. Entry 7's unused ids are $0D, $0E, $17 and
$18. They are not referenced by these scripts, and constraints (A) and (C) still bound the table.

## Finding 2 (folded into L016 for commentary): the 4-byte ExitSearchMode question
- When ExitSearchMode != 0, SearchAreaExit stores AreaSpawnListId $FF and **AreaEntryMode 2**.
  ReadAreaEventAndSpawnList branches away for mode 2 and does not read the record.
- So on the SearchAreaExit path, bytes 4/5 of 4-byte records are never read.
- Only EvtCmd_F2_TakeExit (TransitionMode1 = mode 1, first record of the page) could read
  +4/+5 under that layout. F2 does not occur in the bounded scripts of entries 2, 3, 4 and 7.

## Gameplay additions (analysis/scenarios.json S29-S31)
- **S29, stage-3 boss (StageNumber 2).**
  - Exit record $B366 (entry $DB, script $0D). The warp sets ExitRecordPtr as in r03-a.
  - The script ran, and BossPhase went 0 -> 2. The Boss3 handlers executed: 104 offsets, never
    fetched in earlier coverage files.
  - The fight was not exercised: the player did not move, and no boss sprite was identified on
    screen.
- **S30, stage 7.**
  - A natural start from the stage-select state: StagesCleared=$1F and ScreenSeqState=$11, then
    an A confirm. This led to the message screen and then the vertical horseback scroller.
  - The S14 map-area recipe does not apply here: StageMapAreaIds is 0 for StageNumber 6/7, and
    area $4A crashed.
  - Boss7 code ran only under an artificial BossPhase=1 (167 offsets). The real boss at the top
    was not reached within 1000 frames.
- **S31, stage-6 bosses:** deferred. A start recipe is known; the Var82 $0D-$0F room chain is
  not.
- Every new fetch (s3a 6818, s7 5958, s7b 5232 unique offsets) lies in Code. Nothing contradicts
  the map.

## Rejection review of the remaining avenues (closing; premises re-checked)
- **Stubs 30:$CB82 (SubtractDigit_Borrow9), 17:$B3A8 (PickupOverrideBits_RetFF), 17:$B9BD
  (RewardByEntry_Leave). Claim: short code exits.**
  - Decisive artifacts:
    - The r01-a xref and decode: legal, no overrun, no reader.
    - Zero fetches in every coverage file, now including s3a, s7 and s7b.
  - New check: a whole-PRG scan for little-endian words equal to target or target-1.
    - Every hit is either inside a Code instruction operand (for example 17:$BCE2 `CMP (zp),Y`
      followed by operand bytes) or inside an unrelated generic table/text region with no
      dispatcher.
    - The two $CB82 hits (bank 3 region 11, bank 18 region 208) straddle word boundaries of
      $82xx/$80xx word lists, so they are not $CB82 words.
    - The bank-17 targets also hit in other banks (2/3, 10-12, 21, 26-27). Those hits are in
      unrelated data or operands, with no consumer that maps bank 17.
    - No jump table or RTS-trick entry reaches these stubs.
  - What this rules out: a missed table-driven caller. It does not rule out dead code.
  - Competing interpretation: data or fill. Nothing supports it: there is no reader, no
    uniform run, and the bytes form idiomatic `LDA #imm/RTS`, `LDA/CLC/RTS` and
    `JMP StartAreaEventAndLeave` sequences matching their neighbours' contracts.
  - The bytes are classified either way. No discriminating test remains, because an artificial
    call proves only mechanics.
  - Conclusion: keep them as they are.
- **18:$992F 1-byte pad:** generic data behind a JMP. Unchanged.
- **Script blocks of entries 0, 1, 5, 6, 8 and 9:**
  - The prior barrier was "$FF inside arguments / odd or null words". The handler-derived
    decoder built here (FC/FD positions, E1/E2/E3/EB/F9 variable lengths) is the method that
    barrier called for.
  - It remains untested on these entries. It now exists in textext.py, so applying it is
    mechanical.
  - Prospect is low:
    - All bytes are already classified generic.
    - The gain would be labels only.
    - Their tables contain null or odd words, so constraint (A) is not available, and a
      bounded result would need (B) and (C) alone.
  - Deferred as diminishing. The recipe is in L016's tool and needs no new fact.
- **Editorial backlog (about 2500 control-flow local labels, about 620 raw RAM operands):**
  the audit accepted these as limitations. Renaming them without new semantics would invent
  meaning, so there is no structural question here.
- **Stage 6/7 real boss fights:** representative stage-3 and stage-7 visits were added, and all
  their fetches are in Code. No classification question depends on the rest.
- **L003 (round-1 optional area-table labels):** marked superseded. The area directory ($8034),
  area header table, StageExitTables and the exit record are already documented.

## Leads (analysis/leads.json)
- **L016, ready (disassembly annotation-only, then commentary).** The recipe is in the lead.
  Expect 0 byte change and classification to stay at 100%.
- L003 is superseded. A pass entry was added for r04-a (added L016, updated L003).

## Recommendation
- Run one short cycle:
  1. Disassembly applies L016 splits/comments (Static, rationale A+B+C) and verifies
     byte-identical.
  2. Commentary adds the Stage{3,4,5,8}TextScriptPtrs/TextStrings labels and resolves the two
     open items in uncertainties.md: the text-table lengths and the ExitSearchMode question.
- After that, final acceptance can be terminal: whole-ROM classification complete. The review
  above leaves no avenue with a credible prospect.
