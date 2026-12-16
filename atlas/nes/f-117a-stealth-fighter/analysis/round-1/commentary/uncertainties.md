# Commentary uncertainties (round 1)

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
- L-011: several unclassified ranges are read as indexed tables by classified code (bank 30 $D084, $D5FD,
  $DB3B, $DB55; bank 1 $AF86; bank 5 $A13D, $A42A, $A43A, $B350).
- L-012: bank 31 $F0E3-$F0F3 is read by HudPanelUpdateB as part of its tile table but is unclassified.
- Data label sizes in commentary are operand-matching ranges derived from consumer index domains; where the
  extent was not established the source says so.
- Bank-3 code calls into $8000 are assumed to reach bank 2 (phase-1 assumption, B02_RaiseAlert).

## Dual-use RAM
- $0100-$0119 are the flight HUD digit buffer and front-end scratch/timers; named by their front-end role
  with a note in B07_BuildHudNumbers.
