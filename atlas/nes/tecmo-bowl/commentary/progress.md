# Round 2 commentary handoff

Both pass-002 map and state differ from the [preserved round 1](../analysis/round-1/commentary/progress.md). Fresh baseline verified. Compared both generated listings, physical intervals, evidence and bank views. All 125 unchanged regions retain their review credit. Replaced the old SampleData unit with three separately reviewed spans at physical [122896,130576), [130576,130593) and [130593,131056). Rechecked dependencies against [redirect findings](../analysis/redirect/round1-banks/findings.md). No new structural lead.

All 128 regions and 715 units in [review](review.json) independently cover 262160 bytes without gaps. Checked each anchor in the [reading copy](reading-after.asm), inspected longer instruction runs and routines with sparse internal comments, and repaired display, profile and actor explanations. No pending classified ranges or unknown bytes. See [semantic limits](uncertainties.md). Final editorial audit pending.

Representative [game.asm](source/game.asm) locations follow. Reading copy lines are two higher.

- 1114, 1746 and 1682 connect requests to terminated triplets and DMC register scaling. At 27905–27939 the programmed final byte doubles as an opcode. The patch operands reference the load and store labels, and INX sets the flag that ends the loop.
- 8933 explains swapped play choices and task setup. At 14953–15049 both teams supply sprite and background colors under the NMI gate. The biased destination now names the palette transfer buffer.
- 12059 and 20535 link the team tail to SkillFlags. At 20466 the shift pair, mask and carried addition explain the nibble-dependent correction. Lines 20080 and 20329 apply opposite signs to tracked X. At 15457 the first peer skips a stale-hit check. At 23800 the unfinished flight path joins 23766 and changes dispatch tables.

The initial integrated build and final [verification](verification.json) both rebuilt byte-identically. Final assembly SHA-256 5c07a19563e3a9a54d286414ef71733298146561285726c1bbfe3bb15a70fed7. Reading copy refreshed. Maintain source/game.asm directly.

## Final editorial repair after round 2 redirect

Applied the [PlayData evidence](../analysis/redirect/round2-delta/findings.md) within the existing page-six Data region [98320,114672). Preserved all other credit and refreshed every source anchor. [Review](review.json) now covers 128 regions and 731 reviewed units, contiguous through byte 262159. Confirmed each unit name at the recorded location in the [reading copy](reading-after.asm) accounting for two extra heading lines.

In [game.asm](source/game.asm), 24659–24768 now separate the 100 and 67 nine-word directories, command starts, defense matrix and zero tail, both three-row kick groups, eight ten-word replacement sets and manual control entry. Callers use the matching pointers. SeedSideScripts at 26263 checks protection and the shared-script bit. The bounds do not establish individual script endpoints or natural use of skipped rows. The sample overlap example has moved to 27981–28015.

[Fresh verification](verification.json) byte-identical, source SHA-256 0e0fcedc7c472b6275963a62a6a6cfc28574b09f536173555b5774e5b52490dd. Reading copy refreshed. No map changes. Final audit remains with coordinator.

## Final acceptance

[Editorial review](editorial-audit.md) accepted. The [audit](audit.json) checked 128 regions and 731 units, rebuilt the source byte-identically and refreshed the [reading copy](reading-after.asm). No pending review.
