# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Round 1 • Gyruss

The [Ultra USA manual transcription](https://www.world-of-nintendo.com/manuals/nes/gyruss.shtml) describes Start, Select between eight-way control A and left/right rotation B, then Start. It lists four starting ships and 39 stages including chance stages. [NES walkthrough](https://strategywiki.org/wiki/Gyruss/NES_walkthrough) search excerpt suggests another loop after the final boss. Full walkthrough access failed. These are route hypotheses. Revision unknown. The local Ultra title and Nintendo of America license support US attribution, but the manual's portrait description does not match the observed logo.

Local confirmation in scenarios.json includes control B selection, control A launch, orbital movement, attacks and scoring, the stage map and Neptune approach. $8547 contains the edge masks for A B Right Left Right Left Down Down Up Up at play select. $8542 sets $20 to thirty after the terminator. This shortcut is static only. $91A1 advances $3D through 38 before $91C8 increments the loop, resets stage and planet and selects the ending. Artificial tests reached a chance wave, boss play, Game Over and the peace message. Subsequent loop play was not tested.

## US release and description

The [US release entry](https://gamefaqs.gamespot.com/nes/579355-gyruss/data) and [NES games list](https://www.nesworld.com/nes/files/rarity/nes_games.pdf#page=6) both identify Gyruss as a 1989 US NES release. The earlier copyright on the title screen does not establish the sale date. The [NES gameplay description](https://www.gamesdatabase.org/game/nintendo-nes/gyruss.aspx) and the local combat route support describing the circular movement and inward fire. The public description uses only the year.
