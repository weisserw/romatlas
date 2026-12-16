# Commentary uncertainties (rounds 1-2)

Investigated limitations; each is explained near the relevant source.

## Game meaning
- Menu pages (bank 1): page 1 "game set-up" (mode bits in ActivePilot+13 high nibble, choices 3/6 two-player),
  page 2 "stage list" (ActivePilot+10), page 3 "level" (one-hot ActivePilot+13 low nibble), page 4 "theatre
  information" (ActivePilot+12). Roles inferred from data flow and the menu observed in pass-001; the exact
  on-screen titles were not re-checked.
- ActivePilot field meanings (+8/+9 medal bits, +10 stage, +11 progress, +12 theatre, +13 mode/level,
  +14/+15 score, +16 flags/rank) are inferred from the password packer and debriefing code.
- FlightResult values: $FF restart, 1/2 and >2 lead to different outcome scenes (bank 13); which value is
  "shot down", "crashed", "captured" etc. is not established.
- Weapon counters $21/$22 are tied to target classes $20/$40; that these are AAM/AGM is a guess from the HUD
  labels. $1F/$20 chaff/flare order likewise.
- Flight object record fields (+0 pitch, +1 turn rate, +2 speed, ...) are inferred from arithmetic only.
- NMI "LoadScreen" jobs: which picture each draws is unknown (CHR banks and nametable sources are listed).
- Bank-13 outcome scenes and bank-11 ending: purpose is tentative.
- PCM sample commands (sound ids $16, $5A-$6C and $78 via PlayPcmSample) are probably speech/effects; not listened to.

## Structure seen during commentary (not changed here; see analysis/leads.json)
- (Round 1 leads L-011/L-012 were consumed in pass-002; those tables are now classified and labelled.)
- Data label sizes in commentary are operand-matching ranges derived from consumer index domains; where the
  extent was not established the source says so.
- Bank-3 code calls into $8000 are assumed to reach bank 2 (phase-1 assumption, B02_RaiseAlert).

## Dual-use RAM
- $0100-$0119 are the flight HUD digit buffer and front-end scratch/timers; named by their front-end role
  with a note in B07_BuildHudNumbers.

## Round 2 additions
- Dead/unreferenced code classified in pass-002 (L-015/L-016) is structural only: no caller is known,
  so names such as FillNametableFF, UploadAttributeTable, SplitTensUnits and the Unused*Stream stubs
  describe what the code would do, not that the game uses it.
- 39 code regions became Observed from redirect r1-a runs that used artificial RAM patches; this is
  execution evidence for the instructions, not proof that normal play reaches them.
- Stale code images (bank 7 $BD84-$BDE3, bank 31 $FE00-$FE8F) are interpreted as leftovers of an
  earlier assembly from their +4 operand shifts; the original build history is not known.
- DmcNoiseSample (bank 30 $C000-$C43F): the DMC address/length arithmetic is clear, the sound content
  (noise/explosion) is a guess; the map still calls these regions generic data (lead L-021).
- Sound commands: the purpose of each stream (which tune or effect) was not listened to; Sound54's
  "skip to the tune's second part" and Sound58's loop-field patch are readings of the code only.
- B01_RollSpecialOutcome, B09_CheckSpecialMedals, B09_CheckRetirement and B09_RandomWeather name game
  meanings inferred from the data flow (career flags, thresholds), not from observed screens.
- Generic pockets in the data banks have no identified role; their notes give the boundary rationale only.
- Absolute operands in $8000-$9FFF remain numeric (152 distinct addresses) because the bank mapped at
  $8000 depends on the calling context.

## Final acceptance (editorial audit)
- "Observed code" section headers record an instruction fetch in the pass-002 map; 39 of these regions
  were fetched only under artificial RAM patches (stated in the source header). Normal-play reachability
  of those regions is not established.
- Zero-page $93-$99/$9E-$BF and a few rarely used zero-page/absolute RAM locations remain numeric; the
  scratch block has no single meaning. No other open questions were added by the final audit.
