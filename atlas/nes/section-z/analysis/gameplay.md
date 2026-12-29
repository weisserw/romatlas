# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Round 1 · Section Z (NES)

US-facing ©1987 Capcom USA title and Nintendo of America license observed. iNES mapper 2, NTSC debugger. Revision unresolved. [StrategyWiki walkthrough](https://strategywiki.org/wiki/Section_Z_%28NES%29/Walkthrough) and [DEngel walkthrough](https://gamefaqs.gamespot.com/nes/578417-section-z/faqs/44008) suggest three areas with locked portals, generators and bosses in sections 19, 39 and 59. These prompted tests of area × 20 + local section, validated by HUD digits in [captures](pass1/) and the $FDF3 bank switch. The guides describe alternate warps and rewards, which were not independently routed. The [manual](https://www.nesfiles.com/NES/SectionZ/SectionZ.pdf#page=5) and [controls](https://strategywiki.org/wiki/Section_Z_%28NES%29/Gameplay) suggest A right, B left, Right and Select to choose weapons. Confirmed Start, intro, directional controls, reversible firing and pause in Section 00. Inventory changes unconfirmed. Game Over offers Continue and Retry. A stage-load shortcut and direct cinema states reached the final boss and staff screen independently. See [scenarios](scenarios.json). No password assumed. The possible controller-two stage selector at $D0E5 is a static hypothesis only.

## Pass 002

Section 00 natural A+B after three neutral frames invokes special selection. From first.sav the default icon at ($80,$80) is collected by moving left, launching type 3 and reducing energy from 20 to 16. Patching energy to 04 suppresses the icon on the same press. [Tests](pass2/fire.txt) and [pickup](pass2/take.txt). Select inventory behavior remains unresolved.

## Release and controls

The [US cartridge catalog](https://nescartdb.com/profile/view/624/section-z) and [Arcade History US listing](https://www.arcade-history.com/game/83989/section-z-model-nes-sz-usa) agree on Section Z and a 1987 US NES release. The [manual transcription](https://www.world-of-nintendo.com/manuals/nes/section-z.shtml) describes directional movement, A for rightward fire and B for leftward fire in the fortress. The opening section tests support the separate firing directions. In the [pass 002 scenarios](scenarios.json) pressing both opened a special selector with sufficient energy. Moving left selected a launcher and reduced energy from 20 to 16. The low-energy RAM test skipped the selector.
