# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Round 1 · Paperboy 2

[Local title](r1-frames/f120.png) shows Mindscape and 1991 Tengen. NES, English, NTSC debugger, exact revision unconfirmed. [NES manual pp. 4–6](https://www.digitpress.com/library/manuals/nes/Paperboy%202.pdf#page=4) suggests Start, rider selection, two players, subscriber deliveries, a bonus stunt course and three seven-day weeks. No boss fight or password needed for this study. Manual statements are hypotheses, especially for two-player mode and penalties.

[Routes](scenarios.json) confirm Start on the player screen enters Easy Street. Up and steering move the rider, A/B trials reduce paper supply. Neutral play enters a demo. Day index $01CD runs Monday through Sunday and $01CF identifies Easy Street, Middle Road or Hard Way. $B5BF in bank 14 compares route numbers 8735 and 4796 in little-endian form for later streets. Direct menu number entry untested. $01D8..DA is the active route checkpoint before $8898. A RAM-assisted run reached obstacles, crash, daily report and Sunday victory. No ordinary seven-day victory claimed.

Round 1 redirect also exercised the [Middle Road checkpoint](redirect/r1-stack/review.md) with RAM edits. The recorded visit covers riding and throwing under the changed checkpoint, without a fresh week setup.

## US edition and later route checks

The [NES release list](https://www.nesworld.com/nes/files/rarity/nes_games.pdf#page=9) and [GameFAQs US entry](https://gamefaqs.gamespot.com/nes/563448-paperboy-2/data) agree on April 1992 for Paperboy 2 (NES-Y7). The title screen's 1991 copyright is distinct from this US release. The [manual](https://www.digitpress.com/library/manuals/nes/Paperboy%202.pdf) and the observed throws support the arcade action description. The rider delivers to both sides of the street.

The [Middle Road ride](redirect/r1-stack/review.md) supersedes the initial deferral for that street in the checklist. Two-player play remains untested. These visits used RAM edits for the later routes.
