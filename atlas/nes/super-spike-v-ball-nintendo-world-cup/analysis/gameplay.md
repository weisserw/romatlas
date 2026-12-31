# Gameplay research

The US compilation contains two sports games. See [tested routes](scenarios.json) and the cartridge identification below.

## Round 1 • NTSC mapper 47 double cart

Game Select locally identifies Super Spike V'Ball and Nintendo World Cup. US NES instructions are hypotheses until tested on this compilation. The exact revision is undetermined. [V'Ball manual](https://www.world-of-nintendo.com/manuals/nes/super_spike_v_ball.shtml) suggests tournament singles, directional course selection, Start to advance, A for toss and hit and B for jump. Configuration offers rally points. Confirmed menu progression to World Cup vs Japan, play screen, USSR special match and champion screen by the routes in [scenarios](scenarios.json). No inference of successful special attacks from button attempts alone.

[World Cup manual](https://www.digitpress.com/library/manuals/nes/Nintendo%20World%20Cup.pdf#page=9) describes tournament password digits with Up/Down and Left/Right. [NES password list](https://www.gamemite.com/games/nintendo-world-cup/cheats/) suggests 12811 against West Germany. Try this to identify the final match, then locate clock and scores. [Controls](https://www.notice-facile.com/en/manual/1331038/nintendo%2Bworld-cup-nes) suggest A to call for passes. Four-player modes require hardware beyond the standard two-port setup.

Confirmed 12811 with Down increasing each digit and Up decreasing. The first team screen highlighted Argentina. Match and terminal score screens confirmed West Germany and World Champion. Two-player Match allows surface selection, including Ice. See [route and artificial clock skips](scenarios.json).

## Cartridge identification and public description

The combined PRG and CHR CRC32 of 407D6FFD and mapper 47 match [NesCartDB's US NES-QJ-USA entry](https://nescartdb.com/profile/view/767/super-spike-vball-nintendo-world-cup). It dates the compilation to 1990. [MobyGames](https://www.mobygames.com/game/27055/super-spike-vball-nintendo-world-cup/) corroborates the year and describes Four Score support in both sports. Four-player support is sourced externally. Local tests used the standard ports. See [scenarios](scenarios.json) for controller inputs and edited championship routes.
