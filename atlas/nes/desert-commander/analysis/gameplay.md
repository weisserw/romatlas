# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Round 1 identification and manual
Locally confirmed title: Desert Commander, Kemco ©1989, English US presentation. Physical image hash remains workspace identity. Primary manual: https://www.digitpress.com/library/manuals/nes/Desert%20Commander.pdf (pp.4–7); matching mirrored original manual https://www.gamingalexandria.com/highquality/NES/Desert%20Commander/Desert%20Commander%20Manual%20-%20Original.pdf. Consulted 2026-12-03. Manual states Start opens mode selection, then scenario selection; five scenarios are First Battle, Way to Victory, Offense & Defense, Bloody Battle, North African Front. Start accepts default forces; D-pad/A commands units; B cycles/cancels; Start tactical overview, Select statistics/music. Free scenario selection is a direct later-area route, pending local testing. Manual says unit commands include movement, attack, power, charge; victory condition and terminal transition remain to investigate. External statements are gameplay hypotheses, never classification evidence.

NES RPC inputs require {buttons:["start"],port:1}, release {buttons:[]}. Earlier round1 shared-protocol button/pressed requests were accepted but applied empty arrays and therefore did not represent button presses. Corrected route uses play.py; exact RPC ledger retained. Title animation complete by frame 655; genuine Start at frame 965 accepted and screen faded by frame 993.
