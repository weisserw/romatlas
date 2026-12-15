# Gameplay research

Research performed 2026-12-15 (round 1 disassembly). External descriptions are hypotheses
until confirmed against this ROM; local confirmation status is given per item.

## Identity (locally confirmed title)

- Title screen of this image shows the Bandai logo ("BANDAI CO.,LTD.") followed by the
  "FRANKENSTEIN" logo (local frames, round 1). Identified as **Frankenstein: The Monster
  Returns** (NES), developer Tose, publisher Bandai America.
  Sources: https://en.wikipedia.org/wiki/Frankenstein:_The_Monster_Returns ,
  https://datacrystal.tcrf.net/wiki/Frankenstein_-_The_Monster_Returns
- Genre: side-scrolling action / beat-'em-up platformer (Wikipedia).
- US release: July 1991 (Wikipedia, Data Crystal); manual is (c) 1990 Bandai America
  (https://archive.org/download/NESManuals/Frankenstein%20-%20The%20Monster%20Returns%20%28USA%29_text.pdf).
  No JP/EU release found. Data Crystal notes dumped prototypes (not this analysis's target).
- Hardware per Data Crystal: MMC1, 8x16 KiB PRG, 16x8 KiB CHR, horizontal mirroring, no SRAM.
  Matches local inspection (mapper 1, 128 KiB PRG, 128 KiB CHR, no battery).

## Controls (manual M; almarsguides A)

- A jump (double press: jump kick); B punch / current weapon; Down crouch / pick up / stairs
  down; Up climb / doors; Down+A drop down; Up+B bomb or Thunder; Start start/pause, skips
  story; Select uses stored Life item.
- Local confirmation: on the START/CONTINUE menu, **A** selects (Start does not); on the name
  entry screen A enters a letter, D-pad moves; selecting "OK" with A proceeds (round 1).
- Toolkit note: NES emulator.input takes `buttons` (array of held buttons); see
  analysis/toolkit-issues.md TK-001.

## Structure and progression (hypotheses)

Sources: W = Wikipedia; T = https://tasvideos.org/Forum/Posts/409332 ;
V = https://vg-mania.blogspot.com/2011/01/review-frankenstein-monster-returns.html ;
P = https://princewatercress.blogspot.com/2025/01/princewatercress-plays-frankenstein_02063867503.html ;
A = https://almarsguides.com/retro/walkthroughs/nes/games/frankensteinthemonsterreturns/

- Four stages plus a final "Evil Dimension"/last stage (sources disagree whether last stage is
  stage 4 or 5).
- Stage 1 village (dogs rush, skunks, water dragon, Death sub-boss, Demon Horse boss).
- Stage 2 forest (wounded man, He/She tree monsters, lily pads + merman, Medusa two forms).
- Stage 3 graveyard (green demon 3-1; 3-2 whip and Gatekeeper; Dark Warrior).
- Stage 4 / last: Manwolf, Vampire, Dark Warrior, Frankenstein form 1, giant form 2.
- Ending: Emily rescued, closing dialogue, evil eyes, final score; A returns to title (P, T).
- Bosses have a dialogue screen first.

## Passwords and shortcuts (from A; not yet tested locally)

- 12-letter passwords shown after each stage; CONTINUE on the title menu leads to entry.
- Stage 2: PCDBJZMRPNFR; Stage 3: PHDPJTPDPLDR; Stage 4: PZZTNLWJLDTJ;
  Last stage: PNDKJNMJPHDN.
- Name "PLAYER" reportedly a cheat (effect undocumented).

## RAM observations (local, round 1; see analysis/investigation.md)

- $28 = top-level game mode index dispatched by NMI through inline table at $DA4C
  (17 entries). Observed: 9 title, $0A start/continue menu & name entry, $0B name entry,
  7 after name accepted.
- $29 = main-loop mode index dispatched at $C1CD (inline table $C1D0, 12 entries).
- $38/$39 held buttons P1/P2, $3C/$3D newly pressed; $65 current 16 KiB PRG bank number.

## Limitations

- TCRF lookups returned no genuine article (the fetched pages contained injected text that was
  ignored). MobyGames/TV Tropes refused automated fetches. No ROMs or assets were downloaded.
