# Commentary uncertainties (round 1)

Structural questions (bytes referenced as code through indirect tables but unclassified):
- Bank 7 $F82D-$F84E, $F854-$F858, $F871-$F939 (phys $1F83D-$1F85E, $1F864-$1F868, $1F881-$1F949):
  targets of EffectHandlers ($F788, JMP (Ptr0) in ExecuteEffect). Probably code.
- Bank 6 $88A2-$88FD (phys $188B2-$1890D): SndControlHandlers entries $88A5/$88BD/$88D8;
  entry $89AE lies in an 11-byte region phase 1 classified as Data ($89AE-$89B8).
- Bank 2 $BE55-$BF65 (phys $1BE65-$1BF75): StoryVblankJobs entries; $AEC6-$AEEB unknown.
- Bank 3 $B8CC-$B8F9 and bytes before $BA28: EventSpriteJobs / Event62Jobs entries.
- Bank 5 $BC00 is called from Command_Equip (FAEB) with bank 5 mapped but is not classified.
- Bank 7 $ECF5-$ECFF is text read by Guild_ShowLevel but classified as Code (mis-decode).
- Data tables referenced by code inside unclassified ranges were labelled without changing
  classification (e.g. ViewOffsetsIndoor $CD46, PanelRowAddrs $D4F9, AreaEntryCells $E3C6).

Semantic uncertainties:
- Area classes: G3_EnterAreaB4 / G3_EnterAreaB2 types unknown; "dungeon" for $16/$17 tentative.
- Status effects ($6D bits 4-6: $10/$20/$30 values; $30 drains HP like poison) - names tentative.
- Effect/spell codes in ExecuteEffect and the rune system ($3A-$3D) only partly understood.
- ProgressFlags46-49/$69 bit meanings unknown beyond the tests listed in source.
- Stat $4A is the level (guild level-up); $5C/$5D attack/defense sources not traced.
- $0E (JoyPortBit2Log) has no identified reader.
- Sound driver field names are inferred from code only (no runtime confirmation).
