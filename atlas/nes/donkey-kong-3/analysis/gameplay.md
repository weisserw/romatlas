# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Round 001 familiarization
ROM title framebuffer identifies DONKEY KONG 3, copyright 1984 Nintendo; exact region/revision not independently identified. Mapper 0, 16 KiB PRG, 8 KiB CHR. Local title and natural round 01 confirmed.

NES instruction booklet (primary publication mirrored locally by website, not downloaded): https://www.nesfiles.com/NES/Donkey_Kong_3/Donkey_Kong_3.pdf . Search-indexed booklet says controller 1 Start/Select only and three rounds repeat after round three. Nintendo Japanese booklet: https://www.nintendo.co.jp/data/software/manual/WUP-N-FBRJ-JPN.pdf . Treat version applicability as a hypothesis; CPU stage script supports cyclic progression but no credits have been observed. No ROM/assets downloaded.

Local tests: NES API input is `{buttons:["start"]}` and release `{buttons:[]}`; generic protocol `{button,pressed}` is silently ignored and early such requests did not test a press. Corrected Start at frame 161 for 3 frames enters game. Frame 284 displays round01 blue arena; A+up for 60-frame request exercises spray and Donkey Kong response. Timeouts preserve partial progress; exact accepted frame budgets and state are in round-001/rpc.jsonl.

RAM mechanics from inspected code: $3B is main handler selector, $3C menu handler selector, $60 stage-script byte cursor, $61 displayed round counter, $62 arena type, $63 and $68-$6E enemy parameters. At CPU $C710, nine bytes from $EC69+cursor initialize arena/enemies and advance cursor. $AA sentinel loops cursor to $7E. Stage state3 performs prerequisites before state4; direct state4 entry corrupts graphics and is not a verified visit. Corrected shortcut must preserve state3 and patch only cursor/round before consumption.
