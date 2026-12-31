# Gameplay research

Initial workspace record — No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Pass 001 — TaleSpin

US English NES presentation confirmed by local [license](pass1/title.png) and [title](pass1/screen.png). Exact revision unverified. [NES review](https://www.godmindedgaming.com/reviews/nes/talespin.html) suggested testing stationary B to reverse, combat, hidden items, bosses and upgrades. [NESguide description](https://www.youtube.com/watch?v=OAwpIFrZckU) also describes the inverted return flight and cargo system. A search result for a select-stage cheat referred to Game Boy, so it was excluded. No password used. Local [scenarios](scenarios.json) are the tested recipes. Start advances briefings and pauses. A plus direction was tested in flight and B plus up flipped the plane. Shop navigation and balloon bonus worked with artificial progression. Hidden items and complete boss fights unconfirmed.

All counts in scenarios are frame steps, one button set held for the given duration, idle releases all, standard port 1, port 2 idle. [Debugger helpers](pass1/play.py) use max_operations 100000000, timeout_ms 180000 per call. Brief timing probe at startup hit default timeout after 2 frames and was discarded by reset and trace.clear before boot. Use reset then save named snapshots at marked frames and replay dependencies in order. Reassert buttons on restore. Clear traces before each branch. Trace Instruction enabled only on marked calls, capacity zero, deliberate detail drops, zero aggregate drops, per-trace counts and contextual roots in linked JSON. New fetches are incremental in checklist order. All RAM values and addresses are hex. Branches descending from Continue, reward, bonus, enemy or boss edits are artificial. Clean flight f750, route f641, option f845 and area snapshots f929 all show PRG [10,11,14,15] at frame boundary, as does late f932. Reward store f1266 uses [4,5,14,15]. Scenarios hold replay routes, not exported snapshots.

$CC71 selects by $54. Mode 2 advances $31 via $CC91 and switches to the ending at 8. Mode 4 enters $CAF6. $4D0 low state 1 bypasses the continue delay. $CB87 reconstructs the player and loads the stage through $C7E9. Stage 7 reached [THE END](pass1/credits.png). $C8C5 masks a pending $B0 transition to five bits, allowing bonus scene 15. High object probes exercise handlers but omit full sprite initialization. Stage 0 final event has X=$10D8 Y=$03B8 and template $34. $A8ED in 16 KiB bank 6 tests scroll alignment. A successful boss visit would need camera, map and object initialization together. No residual classification gain expected from repeating these states.

## Round 1 redirect

[Boss replay](redirect/r1/boss.py) improves the prior retired-slot test by patching the stage-zero camera, player pages and room at $DDDC just before viewport initialization. [Checklist](scenarios.json) and [log](redirect/r1/boss.log) show the artificial result, attack and movement. No controller-only reachability or defeat claimed. No separate unresolved late-game or terminal milestone with a clear shortcut emerged.

## Release and gameplay cross-check

[Capcom](https://news.capcomusa.com/official_capcom_blog/blog/2017/03/15/90s-kids-rejoice-the-disney-afternoon-collection-revisits-ducktales-rescue-rangers-and-more-retro-classics-on-april-18) identifies TaleSpin as a shooter with reversible flight. [Nintendo Life](https://www.nintendolife.com/games/nes/talespin) lists December 1991 for the North American NES release. [MobyGames](https://www.mobygames.com/game/18224/disneys-talespin/) describes inverted flight. Local flight and bonus checks are recorded above. The [redirect encounter](redirect/r1/review.md) supersedes the initial boss probe for the first stage. The camera-assisted route reached an attack without establishing a natural clear.

## US NES metadata check

[Nintendo Life](https://www.nintendolife.com/games/nes/talespin) lists TaleSpin for NES in North America in 1991. [NesCartDB](https://nescartdb.com/profile/view/123/disneys-talespin) confirms the year for NES-68-USA. [Old School Gamer Magazine](https://www.oldschoolgamermagazine.com/flying-the-not-so-friendly-skies-talespin-for-the-nes/) describes reversing horizontal scrolling and [Games Database](https://www.gamesdatabase.org/game/nintendo-nes/disneys-talespin) describes collecting cargo in the shooter. The local flight test above confirms the flip. These checks concern the public description only.
