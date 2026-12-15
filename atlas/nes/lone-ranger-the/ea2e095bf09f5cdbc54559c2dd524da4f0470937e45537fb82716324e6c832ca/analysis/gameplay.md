# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Round 1 • The Lone Ranger, NES

Local English title, Konami 1991, MSTR910405 stamp. Region and exact release unconfirmed. The [Ethereal Games password list](https://etherealgames.com/nes/t/the-lone-ranger/cheats-secrets-tips-tricks/) suggests eight areas and a numeric cheat. The [cheat database](https://cah4e3.shedevr.org.ru/cheatsbase_l.php) instead describes a device-enabled level select. No ROM patches used. Passwords untested. Local $CE30 in bank 17 independently wraps the selector 1..8, gated by $3E, and writes $59/$5A.

See scenarios.json for timing. Start during narration opens Start/Password, Start on the first choice then Right and Start picks Controller instead of Zapper. The introductory text scroll lasts over 2000 frames. Use $21=7 at frame 688 to close it via the normal substate handler or wait through the natural route. The area map leads to Tonto dialogue, side-scrolling areas and first-person scenes. A+B with Right causes a jump in side view. The finale scene and THE END were tested via RAM edits. Boss identity and control flags, staff roll, and natural stage completion remain unresolved.

### Release check

The published title The Lone Ranger and 1991 US NES release agree across [NesCartDB](https://nescartdb.com/profile/view/2558/the-lone-ranger) and [MobyGames](https://www.mobygames.com/game/34049/the-lone-ranger/). The latter describes the overhead, side-scrolling and first-person views. This identifies the release for the README. The exact cartridge revision remains unverified.

### Redirect r01a on pass-001

[Replay and captures](redirect/r01a/handoff.md) and [exact scenario checklist](scenarios.json). $4D=7 with map8 and $5D=0 uses the full town transition. From town, $4D=7,$6D=2,$6E=14 decimal,$5E=0 initializes the train scene and horizontal movement loads actor $3D. A separate type $34 encounter shows a gunfighter and broken upper tiles. Identity of the last boss is unconfirmed. The finale transition from the saved rider state to $21=9 takes several hundred frames to show STAFF. These are artificial scenarios.

### Pass-002 cave routes

See [scenario checklist](scenarios.json) and [replay](play2.py). From the restored town, $4D=7, $6D=2, $5E=0 and $6E set to 17, 18 or 19 decimal initialize distinct cave layouts. 19 loads a large flying enemy, type $37. A separate cave 17 camera replay stopped externally (exit 143) after the frame 688 capture, before the planned camera edit. No additional encounter was established. Artificial scenarios only.

### Redirect r02a on pass-002

[Completed cave 17 camera replay](redirect/r02a/handoff.md) from the restored town. Setting camera X to 192 at frame 975 brought type $34 state 1 into the initialized cave. The opponent appears at frame 1329. Artificial route only. Identity unresolved. See scenarios.json for controls and evidence.
