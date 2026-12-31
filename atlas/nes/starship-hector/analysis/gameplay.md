# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## R1 | Starship Hector USA

English Hudson NES title screen and headerless PRG CRC32 9F432594 match [USA listing](https://gamehacking.org/game/30963). [Manual transcription](https://www.world-of-nintendo.com/manuals/nes/starship_hector.shtml) suggested six stages and timed competition. Confirmed Normal, 2 and 5 minutes via mode menu, Start confirms and Down changes selection. M2/M5 HUD visible. Normal History 1 vertical auto-scroll, even histories horizontal. Tested directional movement with A+B together, not single-button isolation. See [routes](scenarios.json) and traces/r1. Mode snapshot at frame 194. Stage selector $61 from 0 to 5 tested before Start, even indices vertical. F377 appears to handle a separate history menu, access from unpatched title unresolved.

USA listing suggests $AF lives, $B0 energy (16), $5F alternate ship. Only tested oversized $B0=80 combined with late scroll, which stalled. Use normal energy. Last horizontal page loads from $65 and $8B set to 14 and spawn cursor $77 to $3C. Enemy records at physical $16E68 onward yield final encounter. Separate $5D=63 shortcut enters closing scene via DDC8 after History 6. Closing text displayed, then $A5=255, $FA=0 at frame 1301 shortened the FA1C/FA26 checks to reach programmer credits. No claim of unassisted progression to these states. No password required for the tested shortcuts.

## US edition and README evidence

The local PRG without its 16-byte header has SHA-1 67fc0e56c5a70604e8e6b060498fc3af546dc53f, matching the [NES Directory US entry](https://nesdir.github.io/9F432594_USA.html). It and the [NES-HH-USA cartridge listing](https://www.arcade-history.com/game/55596/starship-hector-model-nes-hh-usa) agree on Starship Hector and a 1990 US release. The [MobyGames description](https://www.mobygames.com/game/28458/starship-hector/) describes separate air and ground weapons and switching viewpoints. Its earlier original release date does not date this US edition. The local routes confirm the two orientations. The weapon distinction also appears in the assembly's air and ground collision paths.
