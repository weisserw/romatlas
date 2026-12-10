# Round 3: redirect handoff (attempt r03-a)

Input checkpoint: pass-003 (byte_identical true; ROM classification 100.00%,
262160/262160, 0 unknown). Inputs: round-03 commentary handoff,
commentary/uncertainties.md questions 1-3, and leads.json.
- Research dir: analysis/redirect/r03-a/ (tools/, evidence/, leads.before.json,
  scenarios.before.json). Bulky scratch (~30 MB of trace streams) was deleted after
  the cited summaries were promoted.
- Map, state, source, ROM (sha256 0a20d72e...) and the binary were not touched. Emulator
  runs used a copy of the store, and no servers are left running.

## Result
- Two ready leads, **L030** (data role and evidence) and **L031** (commentary plus
  optional provenance).
- **No code/data boundary change** is proposed (0 bytes proposed, 0 unknown).
- L027 was re-checked with new runtime data and kept.

## (a) Consumer of the $6F00 bonus display: resolved (L030)
- **Method:** a PRG-RAM Read/Write stream (space `prg_ram`, offsets 0xF00-0xF1F),
  then one frame of unfiltered Instruction+Read events. Each read was matched to the
  instruction fetched just before it.
- **Before defeat:** 0 accesses in 60 frames in the arena. The template is idle until
  the boss is defeated.
- **After the artificial `$0620=2` patch:**
  - Readers are bank 2 DrawObjectMetasprite: $8078 reads the count (+0), $812E X
    (+1,+5..), $810A Y (+2,+6..), $8091 tile (+3,+7..) and $809B attribute (+4,+8..).
    GetAnimFramePtr at $81D3 reads +$1E.
  - BossDefeated_FlyAway/Tally ($A12E-$A1A2) also read the block.
  - All of these ran with prg_banks [2,3,14,15].
- **How it works:** the type-$27 animation list at bank 2 $83D2 (phys 0x43E2) starts
  with the word **$6F1D**, which is a RAM address. The 32-byte template is therefore a
  complete animation:
  - +$00-$1C: metasprite. A count byte, then 7 records of X, Y, tile and attribute.
  - +$1D-$1F: frame list. $00 is the duration. $E3 is the metasprite offset:
    $6F1D-$100+$E3 = $6F00. The final $80 is not reached under this timer flow.
  - Animation 1 is selected when the boss enters state 1, and the generic object sprite
    path draws it. There is no dedicated drawer.
- **Tiles:** $D5/$D7 are the glyphs "P"/"ts". The screen shows "5300 Pts"
  (evidence/boss_defeat_bonus_display.png).
- **Count byte:** during the tally it falls 7->6->5, which hides the leading zero
  digits.
- **Leading digit:** it equals the world number ($C3/$C5/$C7/$D3 for worlds 1/2/3/9).
- **Correction:** this replaces "last three bytes are not part of the records". The
  $86CF = blank-column match is a coincidence.

## (b) Boss state 2 and the bosses of later worlds: resolved (L031)
- **Static chain:** Boss*_Run -> BossUpdateHit(Knockback) -> ObjContactUpdate $DFAC
  -> JMP ObjCheckHitByObjectY. When HP minus the attacker's damage underflows,
  ObjCheckHitByObjectY_KnockOut runs `LDA #$02 / STA ObjState,X` at fixed $E0DB
  (phys 0x1E0EB). This is the generic defeat path that every object uses.
- **Artificial run (S009):** BossDefeated_Explode -> FlyAway -> Tally -> Leave
  (SubAreaState 3, mode 4) all executed.
- **Later-world arenas (S010):** visited with the $040C=3 shortcut. The round must be
  an x-3 round, i.e. tgt = round index 5/8/22. Rounds 3-1 and 4-1 do not create a
  boss.

| World | Boss state | Handler | HP |
|---|---|---|---|
| 2 | 4 | BossFlyer | 40 |
| 3 | 5 | BossBouncer | 40 |
| 9 | 11 | BossFinal | 100 |

- This confirms state = world nibble + 3 and the StateList_Type27 note.
- **Not visited:** worlds 4-8. Their handlers (Hopper/Flyer) already ran in other
  worlds, so prospects are low.

## (c) Static-only code and lowest-confidence classifications: no change
- **Fetch coverage:** the four new artificial runs fetched 18 more Static code
  regions, all at instruction starts inside Code regions. There were **0 fetches in
  Data regions** (evidence/boss_runs_cov_summary.json).
- **Never fetched in any run:**
  - the 7 lone RTS bytes;
  - $977A (bank 12);
  - $A66B;
  - the sound JMP block $8568;
  - SFX triples $9652/$97F8;
  - $CE01;
  - $FA61.
- **Edge checks next to lone RTS bytes:**
  - $A531, right after lone RTS $A530, is now fetched as an entry.
  - The world-9 run's last fetch before lone RTS $A5E3 is at $A5E0 (JMP).
  - Both edges confirm the instruction boundaries around these bytes.
- **Map scan for confidence <= 0.8, excluding the 257 ordinary 0.8 code regions:**
  - The scan found 15 regions:
    - 7 lone RTS bytes (0.6);
    - 4 alternate-entry / sibling stubs (0.7);
    - 2 code regions at 0.75;
    - 2 data regions (0.75 / 0.8).
  - All 15 were reviewed in r02-a. The 4 new runs added no new reference, reader or
    fetch.
  - $977A is a complete 207-byte object-state routine (0.8): it starts with the
    sibling prologue JSR $DFAC, and every path ends at $9848. The structure is sound,
    and only reachability is unknown.

### Rejection review (remaining doubts)
- **Lone RTS bytes (L027, code 0.6):**
  - Keep-evidence: each byte sits on an exact boundary after a terminal instruction or
    a table of proven extent. No code, pointer, target-1 or immediate reference exists.
    No data reader exists either: none of the 34,279 observed data reads touches them.
    The ROM's fill byte is $00, not $60.
  - Counterexample scope: there is no consumer of any kind. The only alternative is a
    "leftover byte", and nothing supports it.
  - Why further methods won't help: whole-ROM reference and index-domain scans are
    already complete. Six artificial scenarios plus ordinary play executed the
    neighbouring code and never reached these bytes, which is expected for
    unreachable RTS. Reclassifying would not move any decode boundary.
- **$977A, $A66B, $8568, SFX triples, $CE01, $FA61 (code 0.7-0.8):**
  - Keep-evidence: multi-instruction routine contracts that match referenced siblings
    and end in verified entries.
  - The checks found no pointer, word or target-1 reference to them.
  - Counterexample scope: none. Byte-pair scans found only incidental operand matches.
  - Why further methods won't help: their only open question is natural reachability.
    No selector writer or caller exists to trace, and more boss/world visits keep
    fetching other code.
- **Bank 12 $8D1F-$8D20 (0.75) and bank 1 $BFA7 (0.8 data):** the table extents and the
  absence of code entry were confirmed in r02-a. No new evidence.

## Deferred
- **Natural boss defeat:** the static chain is known. A natural hit needs a
  Felix-projectile contact with the boss (ObjContactA/B). Value is low, because the
  setter is already identified.
- **Worlds 4-8 bosses:** they share the visited handlers.
- **SFX $02/$04/$07/$08/$0B/$0E/$0F callers:** BossDefeatSounds ($09,$18,$10,$05) does
  not include them, and no static caller exists. Classification is unaffected.
- **L009:** readability only.

## Recommendation
- **Ready leads -> round 4: L030, L031.** Both are role, evidence and commentary
  corrections with **no structural (code/data) change**.
- A light disassembly annotate pass (L030 role/evidence, L031 optional provenance)
  and a commentary refresh for StatusBarTemplate, RamVramCmd, the type-$27 animation
  list and the BossDefeated_* headers would close commentary questions 1-2.
- If the coordinator judges evidence-only corrections not worth a full cycle, it can
  apply them during final acceptance instead. Either way, no further structural
  changes are expected, and question (c) stays a reachability-only residual.

## Toolkit
- No new issues. The trace `space` name for NES PRG-RAM is `prg_ram`; writing
  `cartridge-ram` silently filtered everything out. This is documented here only and
  is not a bug.
- trace.query returns both `events` and `items`.
