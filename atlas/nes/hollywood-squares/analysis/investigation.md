# Investigation ledger

## Round 1 disassembly
Reproduce: `python3 analysis/tools/codetrace.py` (recursive decode, seeds in seeds.json) and `python3 analysis/tools/annotate.py` (all regions, with extent assertions). Coverage replays: analysis/tools/scenarios.py.

- **Banks 0-4, text.** 480 records, each with exactly four $0D-separated fields and a $3C terminator. Per-bank counts 97/98/95/95/95 equal the start table $E5DD (0,97,195,290,385,480). Tails are uniform $FF.
- **Bank 5.** Title and car graphics, five car maps, sound driver and data. Asset table $BF5A supplies starts; upload counts make every block meet the next. Music parses with the driver's own command grammar with no gap apart from $BB66-$BB84.
- **Bank 6.** Board and contestant graphics, maps, metasprites, font, portraits, two screen builders. Encoded sizes meet pointer targets exactly.
- **Bank 7.** Fixed code, dispatch tables, text, palettes. Button tables have one pointer per set bit of $5D.

### Supported structure, reachability unproven (classified, Static)
- Code: $E5E9/$E60A/$E62C (print a question record; mutual calls resolve), $E84F, $EA6B, $F7B6 (bank 7); $B0C8, $B0DA (bank 5 effect queue entries for other channels). Each has a complete control/data contract and exact fill between known objects.
- Sound commands 3, 7, 8, 9: in the ten-entry handler table, not used by any parsed music stream and not fetched. (Command 2 is used by sound effects and was fetched.) Command 8 does not advance the stream index.
- Data: music stream $BB66-$BB84 and celebrity pose $9B67-$9B96, both well formed and unreferenced.

### Unknown
- R1-L1, $C24C-$C24E (`4C 00 58`): see leads.json. Left unknown because decoding alone does not prove code.

### Notes
- $E64B/$E6B7 always copy 45 tiles although portrait sets hold 33-44, so uploads run into the next object. Extents use the pointer table, not the copy count.
- RAM keys: $3F player, $40 human players-1, $42 celebrity truth, $4C option, $56-$59 scores, $60 game, $61-$69 board, $6A/$6B cursor, $80 Secret Square, $8D winning key, $8E keys tried, $0300 used questions.
- Observed coverage: 5320 of 6155 statically decoded instructions (11118 of 12921 code bytes) were fetched; no fetch fell outside the decoded boundaries. Only 2013 were seen without a debugger edit active, and traces cover about seven frames per button press, so this is a lower bound and mostly artificial-state evidence.

## Corrections from the round 1 redirect
- $8D is the car (0-4) that the key fits, and $8E has one bit per car already tried. The RAM key list above calls them "winning key" and "keys tried"; $D2CC sets $8D at random without reading the key position, and $F4A5 compares it with the selected car.
- TieBreakResolve ($CDF9) is now fetched for both outcomes: analysis/redirect/round-1-redirect-01/tiebreak-output.txt.

## Round 2 disassembly: R1-L2 checks
Each of the 18 corrections was checked against the raw decode, tables and tiles. Applied in analysis/tools/annotate.py and names.json.
- **PPU script $DA11.** $DA7A: 0 sets the address and falls into the tile write, 1 writes a tile, 2 sets the address only, 3 writes a tile 15 times, larger bytes return. Walking with these lengths ends on the $80 at $DA79.
- **Spr_Blank $AA7C, Map_PersonBlank $AA79.** Table entries are as proposed, and no pose-0 body sprite list contains a $FF tile, so the expression entries 6/10/14/18 are never read for sprites. The proposal said the blank sprite is drawn "in slot $3F"; that is wrong. $DBAB passes its own first slot to $E9BD/$EA77, so the header value is skipped. The map text says so.
- **Lock and key.** Tiles rendered from Gfx_CarRoundB: $F8E3/$F905 are the lock halves, $F917 a key, $F93D the key grip edge-on. $F739 moves the key left and up and hides its tip sprites for the last steps, which fits insertion.
- **Mus_Silent $BEEC.** Song-table entries 23 and 52-55 only; bytes 83 00 A7 00.
- **Song 0.** Of the stores to $BC in bank 7, only $C213 (title) and $F577 (high-score path) supply 0.
- **RefuseButtonsWhileHostSpeaks $F1DB.** $88 is a counter of remaining mouth changes ($C95D sets 12, $ED23 decrements), not a flag as the proposal's reason says. The label still holds: while it is nonzero the routine buzzes and button dispatch is skipped.
- **Other routines.** $EE07 clears $8E-$90; $F7B6 writes $0203, the X byte of OAM sprite 0; $E5E9 prints two consecutive record fields through $E1FB.

## Round 3 disassembly: R1-L1 closed by fallback
$C24C-$C24E is now Data in pass-004 because the user authorized an exception to structural proof for these three bytes. No new evidence was found. The meaning is unknown, and the earlier reading (code more likely, unproven) has not been refuted. The entry under "Unknown" above describes the map up to pass-003.
