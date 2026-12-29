# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

### Pass 001 · Shingen the Ruler
English title, HOT-B 1990, Nintendo license and January 1545 opening match the NES [manual](https://www.digitpress.com/library/manuals/nes/Shingen%20the%20Ruler.pdf) pp. 3–6, 9–12. Physical footer retains TAKEDA SHINGEN2. English release likely, exact revision not inferred. Manual hypotheses are 21 territories, turn-based administration, open field and siege, Select to change displays or continue, and A to choose units. Local confirmation in [scenarios](scenarios.json) includes title Start, sound A, initial Kai menu, military first command then Right and A for GOING. Use full buttons arrays and enough time between presses. Hold A where text delays can swallow an edge. Start submits division choices. Suruga gives a first field battle with 1/20 TURN. No distinct level bosses established. Territory ownership and resulting end sequence tested artificially via the bank 14 (16 KiB) loop at $8972. Alternative built-in paths at $987E check initial $0520 and port 2 values $83/$C1–C3, untested. These are possible shortcut experiments, no natural entry claimed. No external materials used as ROM classification evidence.

The PRG checksum BE3BF3B3 matches the [US cartridge catalog](https://nescartdb.com/profile/view/179/shingen-the-ruler) for the 1990 release. The [NES strategy guide](https://www.neoseeker.com/shingen-the-ruler/faqs/146186-a.html) describes training heir Katsuyori before succession. That route is externally documented, untested here.

### Redirect r1
[Artificial progression](redirect/r1/handoff.md) confirms victory prompt, castle Yes, second manual engagement with walls, and January age-based succession. Existing RAM store instruction at $C561 with a prepared pointer allowed an artificial age change without direct debugger writes to PRG RAM. Second-pad checks in the title jump to sound test and epilogue choices, not campaign level selection.
