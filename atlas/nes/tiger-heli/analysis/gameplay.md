# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Pass 1 · Tiger-Heli

[Title](p1/title.png) identifies the NES Acclaim North American release, exact revision unconfirmed. [NES manual](https://www.gamingalexandria.com/NES/Tiger%20Heli/Tiger%20Heli%20Manual%20-%20Cleartype.pdf#page=6) suggests directional steering, A bomb and B shot. [Two-loop run description](https://www.youtube.com/watch?v=yALIt1G2z4I) suggests four stages, then stages 2–4 repeat, with a bonus per bomb or helper. These informed the [local routes](scenarios.json). No password needed.

Select before Start selects the alternating mode, Start alone begins solo, Start pauses and resumes. Controller state at $4C, filtered copy $4D. Use complete buttons arrays, see [NES-01](toolkit-issues.md). The sortie route steers and uses B and A, then [bonus](p1/stage2.png) shows one bomb, no Little Helis and 5000 points. No separate test for helper pickup or automatic bomb activation. Later screens show the airfield, spawn cursor and page advance per area. The repeated second-stage page after four agrees with the external description, subject to the scroll edits recorded in scenarios. Game Over verified separately. No distinct boss or credits target identified.

## Publication details

The [US manual](https://www.gamingalexandria.com/NES/Tiger%20Heli/Tiger%20Heli%20Manual%20-%20Cleartype.pdf) confirms Tiger-Heli spelling. [NesCartDB](https://nescartdb.com/profile/view/33/tiger-heli) dates the US NES release to 1987. The title screen's 1986 notice is not the US release year. [Computer Gaming World, September 1988](https://mirrors.apple2.org.za/ftp/apple.asimov.net/documentation/magazines/computer_gaming_world/Computer%20Gaming%20World-1988_09_issue51.pdf#page=51) describes two support helicopters. This feature is sourced separately from the local gameplay trials.

## Pass-003 profile check

The [US Acclaim cartridge listing](https://nescartdb.com/profile/view/641/tiger-heli) confirms Tiger-Heli and September 1987. [OpenRetro](https://openretro.org/game/c3a85e8c-9aba-477f-96b6-d1483eefcbe0) describes the forward and sideways fire options. This corroborates the profile independently of the local routes.
