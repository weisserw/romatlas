# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Pass 001 — T2 Judgment Day, NES

Identified by the title frame and Software Creations credit text. English, tested with baseline NTSC timing. Release region and revision unverified. Checked https://gamefaqs.gamespot.com/nes/587693-terminator-2-judgment-day/cheats for a shortcut. Search snippets mixed platform-specific instructions including extra controller buttons. No external cheat was used or treated as evidence.

Local findings are indexed in [scenarios.json](scenarios.json). Controller 1 Start at frame 220 begins the campaign. Right with A and B exercises movement and action logic. The chase responds to steering inputs. Individual button semantics were not isolated. Attract playback reaches story screens without input. The $8037 scene order is 06 01 03 05 00 08, with a side-view fight, motorcycle chase, two different multi-floor encounters, green industrial area and final steel mill. $06F8 is mission index, $D1 scene, $06F9 previous mission. From pre.snap patch the matching pair, advance one frame, then make $06F9 equal $06F8 to bypass a long briefing at $B0F2. Eight frames is too late. These artificial visits do not establish ordinary progression. From late5.snap set $CF to 03 and $A1 to 0E. $814D uses the event bit and $8260 words to reach the stack-unwinding $B809 and far selector $15. This reaches the T-1000 neutralization report and ending dialogue. No natural boss defeat or full credits observed.

### US edition metadata

[Nintendo Life](https://www.nintendolife.com/games/nes/terminator_2_judgment_day) and [MobyGames](https://www.mobygames.com/game/22313/terminator-2-judgment-day/) catalog the action game as Terminator 2: Judgment Day. [NesCartDB](https://nescartdb.com/profile/view/152/t2-terminator-2-judgment-day) lists NES-62-USA in February 1992. The motorcycle pursuit described by MobyGames matches the second scene. This dates the US release without assigning a cartridge revision to the workspace.

### Round 1 ending extension

From the artificial ending snapshot use the [scenario checklist](scenarios.json) terminal panel route. RAM $87=01 and $88=FF enable fast-forward through the remaining dialogue. During the alternating strips set $B8=81 so the next eighth-frame decrement takes the $80 exit. [THE END](redirect/r1-contracts/r1panel.png) and [title return](redirect/r1-contracts/r1exit.png) confirmed. Source lines 20330–20358 repeat the report on timeout or fade on Start. No separate credits path identified in this sequence. The static developer text alone does not establish one. This resolves the terminal panel follow-up without establishing a natural boss victory.
