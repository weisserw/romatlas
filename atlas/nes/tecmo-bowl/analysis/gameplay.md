# Tecmo Bowl — NES

Title at frame 181 says Tecmo Bowl, © 1989 Tecmo and Nintendo of America licensing. The 12 team rosters and 1989 roster banner fit a US release. Exact revision unverified. This is an NTSC debugger run on mapper 1.

The [US instruction manual](https://www.world-of-nintendo.com/manuals/nes/tecmo_bowl.shtml) describes one player against the CPU, two players and Coach, A to snap and the fourth-down kick choices. The [manual scan](https://gamingalexandria.com/highquality/NES/Tecmo%20Bowl/Tecmo%20Bowl%20-%20Manual.pdf#page=4) places the kicking side on controller 1 and receiving side on controller 2 in Coach. [RetroMaggedon](https://retromaggedon.com/index.php/tecmo-bowl-nes-passwords/) suggests picking Password on the one-player team screen, cycling digits with up/down, moving with left/right and submitting with A. Its mirror-match codes (e.g. Indianapolis 43AFFEAC) are untested here. They offered less direct access to the championship than the season-index patch.

Local tests in [scenarios.json](scenarios.json) confirm Start skips the initial presentation, Select cycles modes, Start confirms, and A accepts the default team. A second team cursor appears after selecting Coach. A starts kickoff. One-player chooses an opponent by cycling the team cursor. The matchup title uses a zero-based index at $8F. After the 11th match a win branches into the championship presentation, trophy and roster roll. We exercised the final-match route with edits. There is no platform-style boss or level model indicated by this season loop. Sudden death follows equal totals in the bank 1 compare at $85A3. It was not separately exercised. Controller inputs, edits, captures and limitations are in scenarios.json. Web sources informed tests only.

The Coach playbook appears after the return. Page 3 $831B and $8F22 check port 2 direction bits in $0E and require the A edge in $10. A alone left Miami on SELECT, while port 1 Down+A put Indianapolis on READY.

## Release identification for handoff

[Nintendo Life](https://www.nintendolife.com/games/nes/tecmo_bowl) lists Tecmo Bowl for the North American NES in 1989. Its [NES review](https://www.nintendolife.com/reviews/vc/tecmo_bowl_nes) and the US manual support the four play choices and defensive prediction described in the game profile. The local title, licensing screen and Coach tests agree. No exact cartridge revision claimed.
