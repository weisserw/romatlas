# Gameplay research

At initialization — No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Round 1 • Capcom’s Gold Medal Challenge ’92

[Title](../traces/r1/title.png) matches the English US NES manual NES-GM-USA, revision unverified. The [manual transcription](https://www.world-of-nintendo.com/manuals/nes/gold_medal_challenge_92.shtml) and [booklet](https://www.thegameisafootarcade.com/wp-content/uploads/2017/02/Gold-Medal-Challenge-92-Game-Manual.pdf) suggest Start, vertical menu navigation and A confirmation. Tournament asks player count, country and one of two files. Training allows independent events. Total Record is a separate menu item. Sprint controls alternate A/B with Up after the gun. Marathon uses adjustable pace. No password used.

[Scenarios](scenarios.json) confirm tournament menus and Training USA via full held arrays. Allow transitions to finish before confirming. On the relay, premature Up produced a foul. The training selector at PRG 2/3 $A90B combines page $BE times four with row $C0. Page/row 2/1 yielded high jump, 3/1 freestyle and 5/1 vault. Paired $CE65 and $E20C scene lists drive execution and setup. $D205 checks progression and $D243 chooses scene $16 after the schedule. Forced $16 reached STAFF, forced $1D reached the marathon field. No competitive results, pace setting, automatic save or natural ending verified.

The headerless image CRC32 BE250388 matches the [US cartridge entry](https://nesdir.github.io/BE250388_USA.html). The [US release listing](https://gamefaqs.gamespot.com/nes/587311-capcoms-gold-medal-challenge-92/data) confirms 1992. [Capcom’s manual](https://www.digitpress.com/library/manuals/nes/Gold%20Medal%20Challenge%20%2792.pdf) describes choosing the pace separately on six marathon legs using the elevation profile. This detail comes from the manual.

## Redirect 1

Training [$BE,$C0] = [1,1] reached [hurdles](redirect/r1-vm/event.png) and [4,2] reached [medley](redirect/r1-vm/field.png) from next.snap. Reconfirm with A after the transition, then alternate A and B. [Hurdle start](redirect/r1-vm/eventrace.png) and [medley start](redirect/r1-vm/fieldrace.png) both showed competitors. RAM scene IDs $1E and $2B, PRG 6/7 sampled. Early confirmations with a single wait caught a black screen. See [route log](redirect/r1-vm/routes.jsonl). No race result claimed.
