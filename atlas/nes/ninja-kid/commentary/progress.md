# Commentary • round 3

Current-source review complete on pass-003. [Round 2](../analysis/round-2/commentary/) preserved in full before preparing the new baseline. [Carry checks](../analysis/c3/carry.py) matched local image bytes, instruction listings and origins, then checked classification changes against the 75 new Text bytes. Of 852 prior units, 840 retain their boundaries, including 13 with revised prose. The other twelve were reviewed as 37 entries. [Inventory](review.json) and [location checks](../analysis/c1/check_locations.py) cover all 302 regions in 880 units after acceptance (582 code, 298 data, text or padding). All labels and locations match the current source. No deferred ranges or new structural leads. Final editorial audit passed.

The [source](source/game.asm) separates the page-seven RAM aliases from CHR bank 3 packed addresses. MapArt at line 18317 contains seven marker frames before three node lists. CoordinateLists at 13692 includes the fourth list in fixed PRG. HelperFrames at 13248 indexes nine fortress poses and effects. DrawVerticalPair at 4609 explains why a terminal blank needs no flag. CaptionPointers at 14411 references five tile strings. FieldCaption at 18549 and InterludeArtTail at 18557 make one continuous twelve-tile caption. SoundStreams at 17318 and ChaserCue at 17371 now describe backward jumps. See the [independent check](../analysis/d3/handoff.md) and [semantic limits](uncertainties.md).

Fresh [verification](verification.json) rebuilt byte-identically. [Reading copy](reading-after.asm) refreshed and matched source within the wrapper. Historical carry scripts reproduce specific editing passes only. Continue from source.

## Final editorial acceptance

[Audit](audit.json) passed and rebuilt pass-003 source byte-identically. All 880 locations checked and [reading copy](reading-after.asm) matched the build source within its wrapper. [Editorial notes](editorial-audit.md) cover the interlude, dash and inventory corrections. No deferred source ranges.
