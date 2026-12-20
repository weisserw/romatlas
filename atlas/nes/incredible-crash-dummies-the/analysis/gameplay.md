# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Round 1 — The Incredible Crash Dummies

English 1993 LJN / Software Creations NES title confirmed from the local title screen. Region/revision unspecified. The [NES manual](https://www.digitpress.com/library/manuals/nes/Incredible%20Crash%20Dummies.pdf) suggests changing tools with Select, the pier pirate, junkyard machinery and a final Junkman fight. Only NES instructions considered. No external asset or ROM used. [Scenarios](scenarios.json) verify Start to advance, direction plus A/B during platforming, points, circus, ship and final dialogue. The title checker at $A6B1 indexes $A6E8. No tested password or cheat needed. No claim for individual tool behavior, a continuous victory, all bosses, or complete credits.

Use emulator.input with buttons as the full held list and [] on release. The early experiments through fight actually held nothing. Corrected title-to-walk route is natural. From active play set $056B to the destination byte. $C068 takes its nonnegative request via $C100, then $C075 stores it to $019B and enters the ordinary reload path. $C032 tests bit 2 for a special transition and $C10B distinguishes $22. Confirmed $04 circus to the next area, $12 pirate ship, $18 junkyard, $21 late furnace stage, $22 post-boss dialogue. $0A shows a challenge screen. No inference of natural accessibility from edits.

### US publication

The 1993 on-screen copyright is distinct from the US NES release. [MobyGames](https://www.mobygames.com/game/34968/the-incredible-crash-dummies/releases/) and [GameFAQs](https://gamefaqs.gamespot.com/nes/587353-the-incredible-crash-dummies/data) both identify the US NES publication as August 1994. This dates the release without assigning a particular revision to the local image.

[Redirect 1](redirect/r1-inline/report.md) extended move22 with alternating A and B held 61 frames each, six cycles. The ending dialogue advances to a factory scene and fade. No continuous win, full credits or return to title verified.
