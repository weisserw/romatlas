# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Pass 001 • Spy vs Spy

Local license, title, option text and Kemco/First Star credits match the NES US release family. Revision unconfirmed. The [NES instruction manual transcription](https://www.world-of-nintendo.com/manuals/nes/spy_vs_spy.shtml) describes the idle demo and Start menu, Select or vertical mode changes, horizontal selection across eight levels, white on pad 1 and black on pad 2 in versus mode, directional movement, A interactions and B trap selection. Training needs a case and one item. Normal competition needs the case and four documents or valuables, then the airport exit. The [NES speedrun notes](https://kb.speeddemosarchive.com/Spy_vs_Spy) also describe the inventory and traps. No password needed for late maps. These are separate embassy matches. No independent boss or credits milestone identified.

Verified here via [scenarios](scenarios.json) and [frames](views1/) — Start, Down to VS COM, motion, level 1 and level 8 layout, timeout and airport. Level selection limits at $E703/$E713 agree with 0..7. Level 8 uses a patched menu field. Normal mode's inventory check at $E7D6 requires $2A=1 and $E5=$0F, training accepts any nonzero $E5. The terminal escape used an artificial location and inventory. No natural pickup chain, dedicated two-controller route or second-floor traversal verified.

## US release identification

The headerless cartridge SHA-1 ccb306a328e6905d72a2e11c9f86a303d51d5a04 matches the [NES-SP-USA listing](https://www.vgpreise.de/gameslist/game/588/Spy-vs-Spy). [GameFAQs release data](https://gamefaqs.gamespot.com/nes/587639-spy-vs-spy/data) dates the US NES release to October 1988. The public title follows the manual transcription and [First Star Software](https://firststarsoftware.com/) spelling Spy vs Spy without a period. The manual describes four required items in the briefcase, matching the full inventory mask.
