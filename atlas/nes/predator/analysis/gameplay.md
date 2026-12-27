# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Round 1 • Predator NES

[Cartridge record](https://nescartdb.com/profile/view/845/predator) matches PRG/CHR CRC32 47ED7979/E220308A per coordinator, NES-PL-USA April 1989. The fixed bank also says PREDATOR. [GameFAQs](https://gamefaqs.gamespot.com/nes/587526-predator/cheats) suggests a Big Mode skip requiring a Famicom accessory. US applicability unconfirmed. Used the local record selector instead.

On this image, story waits include A acknowledgement ($847E checks bit 7) and other states test Start. Repeated A with releases advanced the cutscenes into the forest. Right+A+B produced airborne movement, Start led to a polling loop at C5AD. Punch and life appear in HUD. Stage records lead through 30 numbered small stages, branching successors, transitions and six Big Mode encounters. Only representative routes were exercised. The ordinary route reaches jungle play. Stage 30, final Big Mode boss and final narrative were tested separately by debugger, without demonstrating a natural win. See [scenarios](scenarios.json), especially d1/boss.py for a shortcut past preceding waves.

Redirect 001 confirmed both stage 30 exits target FEA4. [Extended artificial ending](redirect/001/end.png) reached the congratulations message with repeated A presses. [Details](redirect/001/review.md).

### US release and Big Mode

The local 128 KiB program and pattern chips also match the [US catalog entry](https://nescartdb.com/profile/view/845/predator) together (CRC32 A7DE65E4 without the header). Use Predator and 1989 for the US NES release. [MobyGames](https://www.mobygames.com/game/20611/predator/) describes the larger sprites and shooting colored bubbles. Compare the [jungle](d1/natural.png) with [Big Mode](d1/bigfe9d.png) and the [boss encounter](d1/boss.png). The [ending screen](redirect/001/end.png) comes from a separate debugger-assisted route.
