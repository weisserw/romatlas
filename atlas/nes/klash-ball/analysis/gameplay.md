# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Round 1

Sofel Klash Ball, NES, likely US given English Nintendo of America licensing and ©1991. Exact revision unresolved. [NES manual](https://www.digitpress.com/library/manuals/nes/Klash%20Ball.pdf#page=4) suggests Start at title, up/down and A in menus, solo Knockout or League, two-player Knockout or Single Round, time settings, instructions and idle demo. Tested solo modes and instructions in [scenarios](scenarios.json). In-game [control card](r1/controls.png) says A shoots, A with B lobs, timed A catches, moving with B slides or tackles. Actions depend on possession and proximity. Movement and live clock confirmed, individual hits unverified. League week screen sets B9=FF. No password relied on. The branch at C9F3 compares scores and 06CB against 20 hex, leading via CA72 to the [victory screen](r1/win.png) in an edited state.

The PRG CRC32 F4DFDB14 matches [NesCartDB's NES-4K-USA entry](https://nescartdb.com/profile/view/1106/klashball) for KlashBall, released in the US in 1991. The [manual](https://www.digitpress.com/library/manuals/nes/Klash%20Ball.pdf) also uses KlashBall and describes side wall warp tunnels for passing across the arena. This mechanic is documented externally, without a claim of observed transit.
