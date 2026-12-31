# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Pass 1 — Super Glove Ball

NES title screen, Mattel 1990, English and Nintendo of America credit. US release likely, revision unverified. The [NES manual, pp. 10–11](https://www.digitpress.com/library/manuals/nes/Super%20Glove%20Ball.pdf#page=6) suggests clearing a wall then holding Select and a direction, and describes punching or catching the ball, power items, enemy strength, maze exits and end-of-game scores. This motivated the exit test. No external content was used to classify bytes.

[Local routes and frame budgets](scenarios.json) confirm standard controller mode after the title input sequence, D-pad glove travel and A/B play with ball, enemies and tile damage. Select+Right worked with exit flags patched and sufficient travel time. Power Glove hardware was not tested. See [door result](r1/doorb.png), [final encounter candidate](r1/room150b.png), [ending](r1/endb.png) and [scores](r1/loss.png). All four are artificial branches. Room 150 has the packed exit destination FF. A successful natural boss kill, full maze solution, name entry and separate credits were not demonstrated. Hidden title sequence recognizer $E650 uses $E673 records and can expose a starting-room selector through $E62A. Unverified as input, no need for repeated manual play.

The [US cartridge catalog and packaging transcription](https://www.vgcollect.com/item/5967) and [US licensed game list](https://www.thelegendofnes.com/licensed-games/s-licensed-games) agree on the 1990 US NES release of Super Glove Ball. This identifies the published title and year for the README, without assigning a cartridge revision.

## Redirect follow-up

The [redirect checks](redirect/r1-check/review.md) supersede two first-pass limitations. Controller input alone enabled room selection. A separate assisted scenario reached name entry and updated the score board. See the [scenario checklist](scenarios.json) for inputs, edits and execution evidence.
