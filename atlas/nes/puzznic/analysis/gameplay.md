# Gameplay research


## Pass 001 — Puzznic

The title and Nintendo of America license suggest US NES, copyright Taito 1990. No specific revision established. The [NES manual](https://www.digitpress.com/library/manuals/nes/Puzznic.pdf) describes two modes, retry/continue passwords, mode selection with arrows or Select and letter entry with A or B. Tested on this image via scenarios.json and captures1. After the title delay Start opens mode choice. Down chooses Gravnic, Up wraps to Password. Start enters. D-pad with A manipulates blocks in timed Puzznic and selects whole-board gravity moves with limited turns in Gravnic. Start in play offers retry and password. Cancel, retry and continue tested. Password cursor and entry tested, successful password decoding untested. No external code relied upon.

Limits inferred locally from $9426/$95A4 and verified at final boards via stage injection. Puzznic runs to 16-10, Gravnic to 8-10. Distinct clear tallies lead to shared congratulations and Game Over. See investigation.md for artificial transition details. No separate boss seen.

US NES release year 1990 confirmed for NES-ZP-USA by [GameFAQs](https://gamefaqs.gamespot.com/nes/587536-puzznic/data) and [MobyGames](https://www.mobygames.com/game/15247/puzznic/releases/nes/). The [manual](https://www.digitpress.com/library/manuals/nes/Puzznic.pdf#page=10) and local Gravnic play support the gravity mechanic in the README description.

## Redirect 001

[Controller routes](redirect/r1-contracts/findings.md) confirm both mode-specific browsers via password and B wrap. The artificial Puzznic final clear followed by pressing A during time conversion reached congratulations and Game Over, resolving the earlier deferral. A separate artificial 16-5 load confirmed the beyond-grid store.

## Redirect 001 follow-up

Both stage browsers opened using controller input only. These shortcuts use special key sequences, leaving ordinary saved-password decoding untested. The artificial Puzznic ending test also reached congratulations and Game Over. See [tested inputs and state transitions](redirect/r1-contracts/findings.md) and the [scenario record](scenarios.json). No specific cartridge revision was established.
