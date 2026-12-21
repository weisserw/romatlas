# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Pass 001 · Knight Rider on NES

English Acclaim title and license screens match likely US version, revision unknown. https://gamefaqs.gamespot.com/nes/587392-knight-rider/cheats suggests B on reset for stage select, Select on reset for ending, and pause then Up+Left+A+B+Select and Start to skip to a boss. Select on reset confirmed scene 19 and Devon's congratulations. The pause sequence did not immediately produce a visible boss. B path supported at $C73D..49 but setting $0676 after startup did not give a usable selector on this route. Use $0498 instead.

On title wait through scroll ($0516 reaches $80), press Start twice separately for Mission then use Start to advance briefing and A and Start at upgrades. Drive alternative indicated on menu. Up+A during driving increases displayed speed, Select chord changed weapon to Laser. Fifteen indexed courses ($0498, zero based), shared initializer then traffic and stage-dependent encounters. See scenarios.json for tested transitions, substitutions and timing. No claim of playing through unaided.
Fresh emulator.start route in scenarios.json confirms ordinary title to mission, upgrades and scene 4 without edits.

The [US manual](https://www.digitpress.com/library/manuals/nes/Knight%20Rider.pdf) describes Turbo Boost over traffic above 150 mph with B. This threshold is from the manual. [Nintendo’s stage select guide](https://db.hfsplay.fr/files/2020/07/03/Nintendo_Players_Guide_-_Top_Secret_Passwords_1992-compress%C3%A9_HHyRub4.pdf#page=106) and [release listing](https://www.mobygames.com/game/12191/knight-rider/releases/) support the 1989 US NES release.
