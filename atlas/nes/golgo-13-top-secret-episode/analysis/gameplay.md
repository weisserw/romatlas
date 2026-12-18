# Gameplay research

## Identity
- Published title: **Golgo 13: Top Secret Episode** (title screen: "GOLGO 13" / "TOP SECRET EPISODE", "TM & (c) 1988 VIC TOKAI INC./SAITO PRO.", "LICENSED BY NINTENDO OF AMERICA INC.").
- Region/version: US NES release (Nintendo of America licence text on the title screen; footer ASCII "GOLGO13" at PRG bank 7 $FFE9). No revision marker found.
- US NES release year: **1988** (September 1988). Japanese Famicom release: 26 March 1988. Source: https://en.wikipedia.org/wiki/Golgo_13:_Top_Secret_Episode. The 1988 date also matches the title screen.
- Developer and publisher: Vic Tokai. Director: Shoichi Yoshikawa (Wikipedia; the staff roll in ROM credits the same name).
- Genre: action-adventure that mixes several engines.

## Distinctive mechanics (confirmed locally unless marked "sourced")
- Side-view walking, jumping, shooting and fighting scenes ($14 = 3-6), including swimming scenes; 79 scene numbers ($00-$4E).
- First-person gun fights with a free-scrolling view, crosshair, compass bar and icons that count the remaining enemies (scene codes $50-$69). Giant Bomb describes some as helicopter stages (sourced, search snippet only).
- First-person maze bases ($78-$89) with a compass.
- Sniper sequences: move the scope with the D-pad, B zooms in on the target, A fires. The approach scene shows the on-screen help "APPROACH +, CLOSE UP B, SNIPE A, PUSH START".
- Dialogue windows with portraits, location captions, act title cards (the last is ACT 13, AND THERE WERE NONE), a timed intro text crawl, cast roll, staff roll and END screen.
- Start pauses in side-view scenes ("GOLGO 13 THE MAN WITH THE CUSTOM M-16"). Life ($38) and bullets ($3A) are shown at the top left. In first-person scenes the picture goes dark when bullets reach zero.
- Sourced, not tested: Select in a maze with fewer than 10 bullets converts life to ammunition.
- Game over leads to a "TO BE CONTINUED" screen and a continue; the counter next to "#" on the title screen goes up. The code stops continues when $050F reaches $33 (static reading).

## Level select
- Sourced from https://almarsguides.com/retro/walkthroughs/nes/games/golgo13topsecretepisode/: on the title screen hold P1 Up+A+B and P2 Up+Left+A+B, then press Start. Scene codes listed there: 00, 02, 08, 0A, 0E, 12, 1A, 1E, 32, 38, 3B, 40, 49.
- Local confirmation: check at 7:$FD7B needs $012A = 3, pad 1 & $FB = $1B, pad 2 = $53. It opens a code entry screen; A commits $0107. The runs of rounds 1 and 2 patch $012A to 3.
- It also opens without a patch (found by the round 3 commentary worker in the helper, repeated by the round 3 redirect worker on the toolkit emulator from power-on). Wait for the picture of the eyes, the third part of the intro, and press Start there. On the title screen that follows, hold the button code on both pads. The eyes are shown from about frame 2,546 to 2,764 when nothing is pressed. Start in any other part leads to a title screen that ignores the code. A then starts the scene shown.

## Progression model (RAM)
- $17 scene, $14 mode, $0100 act, $28 = 1 with $29/$2A/$2B requests a move to destination code/x/y (7:$DBD5). Codes: below $50 side view, $50-$76 first person, $78-$8F maze, $90 and up cutscene step (code - $8F).
- Act transition lists: 7:$E712. First-person exits: 2:$81C3.
- First-person scenes end when the object count $0301 reaches 0 (2:$80C6).
- Final boss is scene $69: phase counter $04AA steps 2-6 through scripts at 2:$8571; clearing it sets $14 = $0C (2:$8194), which plays "...AT LAST THE BATTLE HAS BEEN FINISHED...", the cast, the staff roll when $0507 is non-zero, and END.

## Source notes
- StrategyWiki and MobyGames refused automated access (403) and datacrystal has no page (404).
- The tcrf.net page returned instructions aimed at AI agents instead of game data. It was not followed and is not used as a source.
