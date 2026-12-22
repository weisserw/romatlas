# Gameplay research

The headerless payload CRC32 B0480AE9 matches [Laser Invasion, NES-8G-USA](https://gamehacking.org/game/30088). [Arcade History](https://www.arcade-history.com/game/55285/) identifies the North American cartridge and year. [MobyGames](https://www.mobygames.com/game/31697/laser-invasion/) describes the shooter and its three gameplay styles. These checks support the US 1991 title and description. The experiments below use the local image only.

## R1 • Laser Invasion, NES, probable USA

ASCII footer, English title and Konami 1991 match [GameFAQs](https://gamefaqs.gamespot.com/nes/587399-laser-invasion/cheats) and [US code list](https://gamehacking.org/game/30088). Exact revision unconfirmed. Option/Players trick (left then B 25 times) and $40 lives, $6B health and $068C ammo are external hints only. Japanese passwords do not imply a US password menu. No ROM downloads. Start-level hint ??STZAAA suggested $E052, locally confirmed as the immediate before STA $1A and $E660 copies $1A to $4D. Used RAM only. See scenarios.json.

Start skips intro then selects Game Start. Pulses through briefing, A presses advance missile and equipment selection. Repeated directional and A/B inputs produced takeoff, steering and an airborne encounter. At $D1B1, $066B=$80 enters the maze and $81 the shooting gallery, both controllable with standard pad. $34/$3C select flight routines. $4D=4 produced a fortress encounter under a state shortcut. $1A=5 leads to congratulations/final score, distinct from mode 7 escape animation. No natural completion, peripheral or credits claim.

## R2 review of the artificial ending route

The earlier credits deferral is superseded. [Credits replay](redirect/001/credits.py) starts from r1/l6.snap. Set $D9 to decimal 14, release controls four frames, then repeat $06D3=0, $0606=$AC, $061C=0 and two frames of A+Up+Left seventeen times. Force $BF=2, hold three frames then Select+A for ten. [Staff tiles](redirect/001/roll3.ppm), [control screen](redirect/001/bonus.ppm) and [log](redirect/001/credits.log) document steps 16 through 18 in the finale with [10,5,14,15]. Forced timing causes display artifacts. Natural conditions for these steps remain unresolved. The visited row in [scenarios](scenarios.json) records this separately from the historical deferral.
