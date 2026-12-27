# Gameplay research

The US NES release year is 1991. The local 128 KiB PRG checksum matches the [NesCartDB cartridge record](https://nescartdb.com/profile/view/1034/qix). The [NES gameplay description](https://www.gamesdatabase.org/game/nintendo-nes/qix) also identifies the year and two drawing speeds.

## Qix · US NES, 1991

Title and controls seen in ROM. Coordinator matched PRG CRC32 95E4E594 with https://nescartdb.com/profile/view/1034/qix and release with https://gamefaqs.gamespot.com/arcade/584113-qix/data . Exact revision uncertain. [NES FAQ](https://gamefaqs.gamespot.com/nes/587541-qix/faqs/34400) suggests Select cycles modes, practice omits progression, two Qix can be split for multipliers, timed Sparx escalation and directional initials entry with A. These are hypotheses except where confirmed below. No password or campaign ending identified.

[Recorded routes](play1.json) confirm Start at title, Start at menu, Up wraps to Practice, Select advances, Start pauses and resumes, direction plus A or B draws. Embedded help describes fast A and slow B. Return to wall fills territory. RAM $44 modes 0/1/2, $63 level, $64 spare lives, $66 claimed, $4D threshold. Artificial threshold edits confirmed LV05 Spritz instructions at 70% and LV99 at 80%. $8245 saturates at 99. Game Over observed by last-life patch. No separate boss or credits transition evident. The first pass left the split and initials entry unconfirmed.

Artificial [initials and split probes](redirect/r1/review.md) confirmed a first-place name edit using Up and A, and a split multiplier increase with a second position inside a cut. See scenarios.json. Natural reachability untested.
