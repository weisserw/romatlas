# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Round 1 • Guerrilla War (US NES)

SNK title and US copyright on [frame 430](r1/third.png). US identity also matches the coordinator's PRG/CHR CRC32 1554FD9D/DE1B8EA3 and combined 6DECD886 check against [NES directory](https://nesdir.github.io/6DECD886_USA.html) and [cartridge record](https://nescartdb.com/profile/view/2892/guerrilla-war). No further revision claim.

The [NES manual](https://www.thegameisafootarcade.com/wp-content/uploads/2017/02/Guerrilla-War-Game-Manual.pdf) suggested Start with A/B. [Frame Advance](https://frameadvance.net/games/guerrilla-war/) suggests ten areas with bosses, the last outside normal selection, with Japanese material that may differ. Local menu code $A14E and $A1B1 confirms nine choices and three difficulties. From one-player selection use A+Start, then A to wrap from 1 to 9 and Start to launch. B cycles forward. Direction alone did not change area. In play use directions and B or A for the two attacks. Start pauses and Select displays status. See [routes](scenarios.json) for exact inputs, screen links and artificial alternatives.

From the frame-760 gameplay wait, set $0B to the preceding zero-based index and $08 to $0D to run the standard increment and area loader. Use only indices 0–9 for initialized areas. $C9D5 tests $10, but $CB35 contains only ten records. An invalid test reached corrupt tiles. The menu route bypasses manual progression to area 9. Mode $09 independently starts the ending, with $4D, $4C, $41 and $43 controlling credits. No natural victory or verified boss defeat.

## Round 1 redirect • Area 10 leader

[Route and annotated evidence](redirect/r01-a/results.md) and [commands](redirect/r01-a/commands.txt) expand the artificial area-10 branch. Page 48 row D spawned four guards. The row-zero lookahead spawned the central leader in slot 11. After clearing remaining guards, reducing strength and repositioning the player, attacks led to state 23. Accelerating that countdown led to the defeat animation and [congratulations](redirect/r01-a/victory.png). Direct RAM patches, possible stale tiles and skipped rows preclude natural progression claims. No external route needed.
