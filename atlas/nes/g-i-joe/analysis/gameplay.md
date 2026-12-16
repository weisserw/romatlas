# Gameplay research

## Identity
- Title screen text (local render): "G.I. JOE / A REAL AMERICAN HERO", "(C)1990 TAXAN USA CORP.", "(C)1990 HASBRO, INC.",
  "LICENSED BY NINTENDO OF AMERICA INC.", preceded by a "PRESENTED BY TAXAN" logo. ROM text at $FFE9 (file 0x1FFF9): "G.I.JOE".
- Published English title: **G.I. Joe: A Real American Hero** (title screen and most databases; Wikipedia lists it as *G.I. Joe*), NES, Taxan.
- US release year: **1991**. Source: web-search result for https://www.wikipedia.com/wiki/G.I._Joe_(NES) (1991 NES run-and-gun,
  Taxan; sequel *The Atlantis Factor*). The on-screen 1990 dates are copyright dates, not release dates. The ROM cannot confirm the
  year. Checked again 2026-12-15: Giant Bomb's release page (https://www.giantbomb.com/gi-joe/3030-21731/releases/) gives January 1991 for North America.
- US text and Nintendo of America licence line; iNES header mapper 4, 128 KiB PRG + 256 KiB CHR. Exact revision not established.

## Sources
- FAQ (controls, characters, walkthrough, 17 passwords): https://www.video-games-museum.com/en/faqs/Nes/5060-GI-Joe-A-Real-American-Hero.pdf
- RAM codes: https://almarsguides.com/retro/walkthroughs/nes/games/GIJoeARealAmericanHero/ActionReplay/
- tcrf.net could not be fetched (DNS failure in the fetch tool); not used.

## Structure (external claims; C = confirmed locally)
- Six missions (C). Order of parts is 1, 2, boss arena (4), 3, boss arena (5) (C, code at 12:$819A-$81DA). Mission 6 has only
  parts 1 and 2; part 2 is the Cobra Commander arena and leads to the ending (C).
- Missions: 1 jungle/Amazon, 2 missile base/Antarctica, 3 New York, 4 Black Hills, 5 Sahara, 6 Cobra main base.
- Bosses (FAQ names): 1-1 end Condor, 1-4 Raptor, 1-5 Range Viper; 2-1 end Sea Ray, 2-4 Buzz Boars, 2-5 Metal-Head; 3-1 end Fang II,
  3-4 AI Comp, 3-5 Overlord; 4-1 end A.G.P., 4-4 Roadpig, 4-5 Voltar; 5-1 end Cobra Bugg, 5-4 Golobulus, 5-5 Destro; 6-2 Cobra Commander.
  The ROM holds 16 names for its credits roll, in this same order (CHR stream offset $2BFA on): COBRA CONDOR Z.., RAPTOR, RANGE VIPER,
  COBRA SEA RAY, COBRA BUZZ BOAR, METAL-HEAD, COBRA FANG .., AI COMP, OVERLORD, A.G.P., ROAD PIG, VOLTAR, COBRA BUGG, GOLUBULUS,
  DESTRO, COBRA COMMANDER. ".." marks numeral tiles not decoded. Correction 2026-12-15: this line pointed to scenarios.json, which had no names.
- Characters and stamina/jump/punch/weapon ratings shown by the select screen (C): Duke 13/23/15/17, Blizzard 12/18/11/13, Capt. Grid-Iron 11/20/19/19.
- Part 2 of each mission: plant bombs on marks (FAQ; 1-2 showed a 0/2 counter, no bomb was planted). A "HURRY UP!" timer scene follows
  part 4 (C for 1-4, 2-4, 4-4; 5-4 shows a captured General Hawk first). Correction 2026-12-15: bomb planting was marked as confirmed.
- Quest 2 and 3: party of two ($0658=2, C through a password); quest 3 doubles damage (FAQ).

## Controls (C unless marked)
Title: Select toggles NEW GAME/PASSWORD, Start accepts. Select screen: Left/Right browse, A picks. Mission card: Start skips.
Stage: D-pad, A jump, B attack, Up+B fires upward, Start pause/status. Down+A drops through platforms (FAQ).
Password: Up/Down cycle a digit, Right moves on, Start submits. Left was not tried.
Correction 2026-12-15: Up+B was held in scripts but its upward shot was not checked on screen, so treat it as FAQ-sourced.

## Passwords (C)
Alphabet in index order: `0123456789BCDFGHJKLMNPQRSTVWXYZ` (31 symbols, no vowels); nine digits at RAM $0780-$0788.
| Password | Source | Local result |
|---|---|---|
| 6369N5XG6 | printed by the ROM after 1-5 | accepted: $07FB/$07FC = 2/1, party 3 |
| PSNNDX2Z4 | FAQ, mission 2 quest 1 | accepted: 2/1, party 3 |
| ZND39N5XF | FAQ, mission 1 quest 2 | accepted: 1/1, party 2 |
| GDDSN5SZ4 | FAQ, mission 6 quest 3 | accepted (launch scene) |
| 000000000 | invalid control | rejected, screen stays |
FAQ passwords containing the letter O cannot be typed as printed (no O in the alphabet); probably zeros. Not tested.

## Disabled debug features (static finding)
12:$80C7 `lda #$00 / and #$08` disables a block: A+B+Right kills the current character ($BF=$81), A+B+Left ends the stage ($BF=$21).
The same constant-mask idiom disables blocks at 10:$8082, 10:$8116, 10:$812E and 10:$8EF9. Writing $BF=$21 reproduces the stage skip.

## RAM shortcuts tested
$B2/$B3 mission/part at the first character-select prompt (any stage); $D8=$9F protection; $0727=99 ammo; $07AF/$07B0 time;
$0440,x enemy HP; $05C0/$05CE/$05DC,y player projectile kind/x/y; $07C2 stage-end countdown; $BF=$21 stage clear.
Also $E7=0 super jump and $DE player y (climb.py); $73 credits index (endings.py).
Helpers: analysis/tools/{play,tour,chain,bosses,climb,endings,menus}.py. Progress and results: analysis/scenarios.json.

Update 2026-12-15 (redirect r1-a, RAM-patched runs): upward shots of all six members and bomb planting with its counter were seen; see scenarios upward-shot and bomb.
