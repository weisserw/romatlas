# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Pass 001 — Target Renegade, US NES

The [title](d1/title.png), header and CRC32 93B49582 over the headerless body agree with [GameHacking.org US listing](https://gamehacking.org/game/31095). Its health $DA, weapon $03EF and enemy health $0404–08 recipes were hypotheses. Health at $DA agrees with the $40 cap and observed contact damage. No weapon or enemy-health cheat was required. A [published level 3 shortcut](https://www.consoledatabase.com/cheats/nes/targetrenegade/) suggested an initial stage constant. Local inspection of $921E and $9266 established $91 as the stage index, with no ROM modifications. No guide is treated as byte classification evidence.

Start on the score screen leads into a rescue briefing. Waiting for the fire prompt then holding A+B reaches combat. Directional movement and combined action inputs exercised the motorcycle encounter. The separate button mapping, weapon use and completion of an ordinary stage were not established. Local code distinguishes seven normal setups (0–6) from an alternate title/demo path (7–10). Artificial entry through $80D9 after the game has initialized permits later battles. The final wave on stage 7 has three records in that stage's block, one fewer than earlier blocks. The victory sequence displays a rescued-brother message and fire prompt. No distinct credits transition was identified. Repeated staff text in ROM does not itself prove one. See [scenarios](scenarios.json) for tested controller timing and edits.

### US release and controls

[NesCartDB](https://nescartdb.com/profile/view/718/target-renegade) lists the US cartridge NES-NE-USA as Target: Renegade, March 1990. The [NES manual](https://evercade.info/wp-content/uploads/2024/05/Target-Renegade-Game-Manual.pdf#page=5) describes seven levels, a running flying kick with Up plus Left or Right and B, a sweep with Down and B, and improvised weapons including fire extinguishers and garbage cans. These are manual descriptions. The route above tested combined inputs without isolating individual moves.
