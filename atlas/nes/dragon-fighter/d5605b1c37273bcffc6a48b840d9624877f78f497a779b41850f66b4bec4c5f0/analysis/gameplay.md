# Dragon Fighter familiarization — round 001

Title locally confirms DRAGON FIGHTER, ©1991 SOFEL, licensed by Nintendo of
America. Likely USA; no checksum/revision catalogue assertion.

Sources consulted 2026-12-05 (no ROM/assets downloaded):
- Original manual: https://www.digitpress.com/library/manuals/nes/Dragon%20Fighter.pdf
  Controls/progression hypotheses: A jumps; B sword; hold B to charge projectile;
  Up + A transforms with sufficient meter. Six stages with guardians.
- Walkthrough search excerpt: https://www.neoseeker.com/dragon-fighter/faqs/72109-walkthrough.html
  Full page inaccessible through browser. Search text corroborates controls.
- https://www.youtube.com/watch?v=AjVcvL0pgW4 description identifies stages 1–6,
  final boss and ending. Hard difficulty route, so timing applicability uncertain.
- https://gamegenie.53lu.com/cheats/nes/dragon-fighter/1.html
  Secondary source US RAM hypotheses: $0002 stage modifier; $0050 health (8 or 9);
  $004D invulnerability $4F; $0053 dragon energy $18; $0058 charge $80;
  $0488 boss HP for bosses 1/3/4, $0489 boss 2 HP. These are hypotheses until
  local writes followed by visible behavior and actual instruction fetches.

Runtime uses NES `emulator.input {buttons:[...]}` with explicit empty-array
releases. Initial shared-protocol button/pressed requests had no effect in NES;
those early requests do not establish a tested Start input. Corrected before
stage-entry exploration. Progression recipes and validation belong to scenarios.json.

### Locally tested guardian cursor shortcut (round001 redirect)
The prior page17-only edit lacked spawn cursor initialization. Source-backed record bank1 CPU$9acd/physical$5add is c0 16 28 08 05 00. Restoring stage1-play.json and patching world$16:$c0 plus$28/29=$9acd, clearing enemy slots/count and freezing camera creates type28 in slot8. Subsequent page17 triggers guardian state1 then2 and partial visible large body on artificially retained terrain. Exact patches, bounded execution, negative traced-timeout and successful changed method are retained in redirect/r001-static-contracts/boss-stream-probe.json and boss-continuation-bounded.json; scenarios.json records visit. This confirms artificial spawn/handler mechanics, not natural late-level reachability or full scene initialization. No need replay unchanged page-only experiment.
