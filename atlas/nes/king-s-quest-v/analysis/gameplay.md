# Gameplay research

## Identity
- **King's Quest V: Absence Makes the Heart Go Yonder!**, NES. Local title screen: "King's Quest V - Absence Makes the Heart Go Yonder", copyright 1991 Sierra On-Line / Konami, followed by "KONAMI Presents" and "SIERRA Design" (confirmed from local frames).
- Wikipedia (https://en.wikipedia.org/wiki/King%27s_Quest_V): point-and-click adventure; NES port June 1992, developed by Novotrade, published by Konami, reduced graphics. Release date and developer are source claims; this ROM shows neither. Region/revision was not established.

### Source check (round 2)
| Fact | Value | Sources |
|---|---|---|
| Title | King's Quest V: Absence Makes the Heart Go Yonder! | local title screen; Wikipedia; Hardcore Gaming 101 |
| Genre | adventure (point and click) | Wikipedia (infobox "Adventure"); HG101 tags. Disagreement: PriceCharting says RPG |
| US NES release | June 1992 | Wikipedia: "June 1992", region not stated; PriceCharting: June 1, 1992. HG101 says Konami published it in North America, without a date |
| Developer, publisher | Novotrade, Konami | Wikipedia, HG101, PriceCharting |
| Distinctive feature | icon bar: a direct walk icon and a separate travel icon, plus look, talk and hand | HG101 (two ways of walking); confirmed locally |

- URLs: https://en.wikipedia.org/wiki/King%27s_Quest_V, http://www.hardcoregaming101.net/kings-quest-v-absence-makes-the-heart-go-yonder/, https://www.pricecharting.com/game/nes/king%27s-quest-v
- The year 1992 has no disagreement among pages that date the NES version. HG101's header says 1990, which is the PC original. The 1991 on the title screen is a copyright date. The exact day rests on PriceCharting alone.
- Refused automated access (403): MobyGames, GameFAQs, NesCartDB, arcade-history. No primary source (Nintendo or Konami) was found.

## Controls (all confirmed locally unless noted)
- D-pad walks Graham; Select opens the icon bar, highlight starts on Inventory. Left/right moves the highlight, A chooses, B leaves.
- Icons left to right: walk, travel, look, talk, hand, current item, inventory (box), M (menu), music.
- A dismisses text and acts at the cursor. Start shows GAME PAUSED.
- Inventory shows "SCORE 000 of 260"; the new game holds Crispin's wand. Using it outside his house: "Graham gives the wand a good shake, but it only fizzles and dies."
- M opens SAVE / RESTORE / RESTART. SAVE shows a 15-character password (alphabet "-", 0-9, A-Z) with FILE / CHECK / ESCAPE; FILE offers two slots. RESTORE offers FILE / PASSWORD / ESCAPE and an entry keyboard.
- The music icon asks "Do you want the music and the sound?" NO / YES.
- Highlight timing: from g0.snap, `select:8:60 right:16:40 left:9:40` lands on M. A long hold moves two icons.

## Progression (sources, then local status)
- UHS hint index (https://www.uhs-hints.com/uhsweb/kq5; platform not stated): Great Desert, Witch's Forest, Town, Mountains, Sea, Mordack's Island, Mordack's Castle. Rooms for all of these were displayed locally.
- Wikipedia ending: duel with Mordack, fire form beaten by rain, Crispin restores the family and castle, Cassima sent home. Confirmed in local ending text ("He turned himself into a fire and I put him out with rainwater").
- "Have you previously played King's Quest V?" YES starts outside Crispin's house; NO plays the prologue.

## Passwords
- CheatCC (https://cheatcc.com/articles/kings-quest-v-cheats-cheat-codes/) is reported by search to list 15-character passwords for several points. The page refused automated access (403), so no list was obtained. 15 characters matches the format seen here; platform not confirmed.
- Omnipedia's NES instruction booklet page returned 402. A search summary says FILE saves last only while powered; not tested.
- Password observed at the start position: `03081JXFXVD0PS0` (read from a frame; 0/O not disambiguated, not re-entered).

## Shortcuts for experiments (artificial state)
- Enter any room: `analysis/tools/goto.sh ROOMHEX OUT SHEET tokens` (stops at VM $1F17 and replaces r0 and A0).
- Start any room script: `analysis/tools/script_jump.py` (stops at VM $156F and replaces A0, the absolute script pointer). Ending recipe is in scenarios.json `ending`.
- `$763F=FF` brings up the death RESTORE / RESTART dialog.
