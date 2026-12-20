# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Round 1, pass-001

The title screen [capture](dis1/title.png) confirms Konami's Jack Nicklaus' Greatest 18 Holes of Major Championship Golf, copyright 1989. The coordinator matched PRG CRC C313EF54 to the [US cartridge](https://nescartdb.com/profile/view/606/jack-nicklaus-greatest-18-holes-of-major-championship-golf). The local tag MAST891102 is consistent with this timeframe. No further revision assumption.

The [NES manual](https://www.digitpress.com/library/manuals/nes/Jack%20Nicklaus%27%20Greatest%2018%20Holes%20of%20Major%20Championship%20Golf.pdf) suggests Start, left/right mode choice, up/down player count, A to confirm, CPU player and tee options, registration OK, and Select for Skins prizes. Confirmed title, menu, default Stroke and two-person Skins setup on this ROM. Start directly accepts default registration, then A advances the hole portrait and overview. On hole 1 a sequence of A presses moved the swing gauge and produced a 303-yard shot. See [scenarios](scenarios.json) for exact timing. Ordinary course progression is 18 holes rather than boss fights. The patch to zero-based hole index and its copy let the normal setup draw the last tee. Round-end transition tested separately, never completed an unmodified round. No built-in shortcut assumed.

Select at the Skins tee brought up [two-player totals](dis1/skintee.png). The same button during introductions did not immediately show the chart.

The US cartridge record dates release to March 1990, distinct from the title copyright. The [Konami manual, p. 4](https://www.nesfiles.com/NES/Jack_Nicklaus_Golf/Jack_Nicklaus_Golf.pdf) describes playing against Jack and combining holes from Pebble Beach, St. Andrews and other courses. These are published features for the README.

Round 1 redirect. [Artificial route](redirect/r1/review.md) confirms a working hole selector through registration phase 3, no ordinary entry established. Finishing via play phase 36 on hole 18 gave a legible [statistics screen](redirect/r1/stats.png) and [Play a Round or Quit](redirect/r1/again.png). Down then A returned to the copyright screen. See [scenarios](scenarios.json) for patch timing.
