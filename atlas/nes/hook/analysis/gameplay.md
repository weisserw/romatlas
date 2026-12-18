# Gameplay research: Hook (NES)

## Release facts (external sources, checked 2026-12-17)
- US release: **April 1992**. Wikipedia states it for the NES and Game Boy versions and cites Nintendo of America's
  "NES Games" list: https://en.wikipedia.org/wiki/Hook_(video_game). The cited list itself could not be opened here.
  HandWiki's Sony Imagesoft list also gives April 1992 (search excerpt only): https://handwiki.org/wiki/Company:Sony_Imagesoft
- Conflicts: a Wikipedia mirror says February 1992; Giant Bomb has 27 March 1992 for the game in general, not the NES
  version: https://giantbomb.com/wiki/Games/Hook_1992/Releases. All sources agree on the **year 1992**.
- Publisher: **Sony Imagesoft** (Wikipedia). Confirmed locally by the boot logo.
- Developer: **Painting by Numbers** (Wikipedia). Confirmed locally by the in-ROM credits: code Mark Rogers and Chris Kerry,
  art Steve Kerry and Jon Beard (evidence/credits-unpatched-cheat.png). VideoGameGeek lists Ocean Software instead;
  the ROM shows Ocean in the licence screen and the sound-driver signature (Jonathan Dunn & Ocean Software).
- Composer: Matthew Cannon (Wikipedia, not confirmed locally).
- MobyGames and VideoGameGeek pages refused automated fetches; only search excerpts were seen.

## Controls
No manual or guide with NES controls was found. From code and local runs:
- Title: Up/Down moves; Start or another button selects Start, Continue, Hi-score, Sound, Player.
- Map: D-pad turns the compass; A, B or Start travels if a link exists in that direction.
- Stages: Left/Right walk, A jump, B attack, Up/Down climb or crouch; Start pauses and A during pause pans the camera.
- Up+B in a stage spends a counter ($0364) when Tinker Bell is present and starts a flying state (code $8D61; not exercised).
- Underwater: D-pad direction plus A gives a swim impulse. Flying: D-pad moves freely.

## Progression (confirmed locally from ROM data)
- 25 linked map nodes. Stage clear needs an item quota, then the exit.
- Four inventory items gate the map: sword (Rufio), horn, tooth, clock. Hints are in messages 0-3.
- Node 24 is the Hook fight; winning shows messages 20-22 and the credits.
- No password system was found in the ROM. Continue is limited by a credit counter ($F1, starts at 4).

## Built-in shortcut (confirmed locally, unpatched input)
Title screen: Right, Up, Up, Down, Down, Right, Left, Up sets $0328. Select then shows the ending and credits.
With the flag set the map also skips its travel gates (code $8264). Not found in external sources.

Sourced but not checked: 16 levels, near-identical Game Boy version (Wikipedia).

## Added in round 1 redirect (confirmed locally)
- With the title code active, B on the map walks to the linked node and A enters it, so every linked stage can be played.
- Soft reset: pad 2 Select + Start + Left.
- Two players: each uses their own pad; the turn changes after a stage or a lost life.
- Losing to Hook costs a life and all continues, but the fight can be retried while lives remain.
- Underwater, tapping A repeatedly swims free of a whirlpool. Clams hold the stage items.
- Leaving a stage pays 50 points for each marble and fairy dust and adds 30 health.
