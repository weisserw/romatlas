# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Pass 001 • Sqoon

The title and license screen identify Irem/Home Data, 1986, Nintendo of America. Likely US NES build, exact revision uncertain. [NES play report](https://takeontheneslibrary.com/tag/submarine/) describes eight phases, underwater movement, ice shots, a Neptunian message and a loop. [FAQ](https://gamefaqs.gamespot.com/nes/587640-sqoon/faqs/21215) suggests Start/pause, a rescue island and pickups. The third-loop anecdote remains unconfirmed. No password required for tests.

Local checks in [scenarios](scenarios.json) confirm Start, pause polling, directional swimming and combined A+B attacks. No isolated button assignment claimed. Title Select follows $8490 screen logic. $55 also gates player record swapping, alternate modes not proven. $05A7 counts rescued passengers, nine calls the island at $9BE0. $FC selects phase and $0472 countdown restarts scrolling. The pre-phase-8 base transition announces reinforcements, $D859 returns to phase 1 and toggles $FB. No separate credits observed. The message, base encounter, rescue threshold and loop were tested using RAM shortcuts. Actual boss defeat, complete rescue transfer and natural completion remain unverified.

### US edition check

The CRC32 of the combined PRG and CHR payload after the 16-byte header is 44F34172. This matches [NesCartDB's NES-SQ-USA cartridge](https://nescartdb.com/profile/view/2771/sqoon). Its September 1987 US release agrees with [Arcade History](https://www.arcade-history.com/game/55582/sqoon-model-nes-sq-usa). The on-screen 1986 copyright precedes that release. [MobyGames](https://www.mobygames.com/game/28526/sqoon/) describes the submarine rescue and fuel mechanic.

### Redirect r1-returns

Correction to the earlier base approach. The $D835 command produced kind $10, a hull pickup. The timed $D856 diversion reaches a separate structure with four targets including an armored fifth-hit check. Artificial hits and a separate last-target shortcut confirmed counter depletion, gate clearing and stream resumption before the loop. See [review](redirect/r1-returns/review.md) and [scenarios](scenarios.json). No separate credits, boss identity or natural victory established.
