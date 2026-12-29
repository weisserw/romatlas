# Round 3 commentary · pass-003

## Before redirect

Current-source readability complete. All 1,054 regions and 1,461 units
cover the full 393,232 bytes. No deferred ranges or new structural
questions. Editorial review followed redirect.

Both frozen inputs changed from 013762e1 to c71c13ce. Preserved the
[entire prior phase](../analysis/round-2/commentary/progress.md). Compared
the generated sources and matched the physical ranges, CPU aliases and
effective PRG contexts. Carried reviewed units through unchanged ranges,
split the [new coverage](../analysis/map3.txt) at instruction boundaries
and checked source locations against the revised listing. All 836 code
unit names resolve. Remaining short exits and fixed jump entries share
the surrounding explanations. Checked operands for unnamed addresses.

[Title releases](source/game.asm#L13501) now use named masks. The
[printer](source/game.asm#L10764) saves its page index while using the
six directory arrays to place ten staff lines. Each skip exit unwinds one
saved index. The [text](source/game.asm#L10823) starts after the three
page counts. Updated both dispatcher halves and the video gate.
[Limits](uncertainties.md) include the static season route, later pages,
packed stream divisions and tentative strategy names.

The fresh baseline, symbolic builds and pre-redirect verification
were byte-identical to input 24da54ee5c158a1db0ae2d36901bebc6203f00be4079b4a270115664d9b9a758.
Source SHA256 c18fc60705b805e1ccffdddc940d76ec94b32b5cfa6f9ecf4d9d6800e68bb6de.
Refreshed the [reading copy](reading-after.asm). Free space 21 GiB,
scratch 88 KiB. [Toolkit report](../analysis/toolkit-issues.md) unchanged,
one confirmed input mismatch NES-01, no blockers.

## Final acceptance

[Editorial review](editorial-audit.md) addressed the packed screens,
palette boundaries, scratch aliases and pitcher lookup. The [audit](audit.json)
passed on all 1,054 regions and 1,503 units. A fresh [verification](verification.json)
matched the original byte for byte. Confirmed the refreshed reading copy
contains source SHA256 a0769fda9175b5e3d7bd17098d7980951ba382bc12406bae5416acb722897eb9.
No remaining editorial gaps. Free space 21 GiB, scratch 104 KiB. NES-01
remains the only confirmed toolkit issue and does not block completion.
