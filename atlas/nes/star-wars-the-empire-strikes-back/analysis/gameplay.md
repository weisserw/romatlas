# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Round 1, US NES

The frame at [120](pass1/intro.png) identifies The Empire Strikes Back, JVC, Lucasfilm Games, Sculptured Software, 1991 copyright and Nintendo of America. US cartridge payload CRC32 240DE736 matches [NES Directory](https://nesdir.github.io/240DE736_USA.html), which lists a 1992 release. Exact production revision unverified.

* [GameFAQs NES codes](https://gamefaqs.gamespot.com/nes/584297-star-wars-the-empire-strikes-back/cheats) suggested Left+Select at the early intertitle. The [tested route](scenarios.json) reached the music menu and displayed a cursor. A separate effects page was not confirmed. $A0F5 checks those bits in PRG pair 5.
* [Ethereal Games](https://etherealgames.com/nes/s/star-wars-the-empire-strikes-back/cheats-secrets-tips-tricks/) and [Console Database](https://www.consoledatabase.com/cheats/nes/starwarstheempirestrikesback/) suggested a pause chord and a repeated button sequence. Their final Start for stage skip conflicts with this ROM. In the Force menu, press Select alone, then Right+Start+Select+A+B within 50 polls. While holding Right, tap B, B, Start, A, B, Start, B, B and finally Select. Pair 5 $B62D checks Select, $B642 checks $F1, $B65A tests eight masks and $B67A advances on Select. Start sets ability flags at $B698 instead. The [button trace](pass1/buttons.log) confirms $BE advancing to 1 without edits. This shortcut wraps stage 9 to 0, unlike $CEE4.
* Start opens the Force menu, B attacks, A jumps on foot, directions move Luke or steer the craft. Observed Hoth riding and dialogue, speeder combat, base interiors, forest, flight, Cloud City and the final two Vader encounters. See [scenarios](scenarios.json) for patched milestones and exact frames. The final message and restart were observed after debug edits. No natural full playthrough or password claim.

The source of truth for stage order is $CB05 and the per-route captures. $BE 0..9 indexes progression. $BF selects scene and object resources separately. $053D and $06D9 route around the long departure sequence. $4A-$4D hold the camera, and the player uses slot 1 of the four position arrays. The duel actor types in the last two records of list 8 are $42 and $43. Setting slot 0 did not move the player.
