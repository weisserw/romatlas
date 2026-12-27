# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Round 1 · Raid on Bungeling Bay, NES

Title, licensing line and vertical NROM image agree with a North American release. Exact revision unknown. [NES-BU-USA manual transcription](https://www.world-of-nintendo.com/manuals/nes/raid_on_bungeling_bay.shtml) and [manual scan](https://www.retrogames.cz/manualy/NES/Raid_on_Bungeling_Bay_-_NES_-_Manual.pdf) suggest Select cycles A, B and competitive two-player, Start plays or pauses, A fires, B bombs and either handles landing and launch. Up accelerates, left/right steer. Six factories lead to a new round. Ship expected in A from round two, B from round one. Carrier replenishes bombs, and a second controller can operate defenses. Pause, two-player, alternate landing sites and replenishment not tested. No password used.

[Recorded routes](scenarios.json) establish an ordinary A start with 145 idle frames and 20 Start frames, then 80 released. Carrier initialization takes several hundred frames. Holding Up+A and then steering and dropping B after flight worked. Flight phase $AD reached zero. [Title](d1/menu.png), [status](d1/begin.png), [takeoff](d1/ready.png), [flight](d1/attack.png). Use held Start from menu rather than short pulses.

For later exploration use snapshot import and explicit inputs as in [play.py](d1/play.py). $D3 controls round digit and difficulty, $C9 selects mode, $0262 counts factories as a tile offset from $23. $D5 is decremented during initialization. $024C at $24 initiates lethal damage during ordinary flight. Slots 13–14 represent the battleship, 15–20 factories. [Position correction](d1/revised.py) uses EE79 world biases in addition to the helicopter position. Moving only world coordinates leaves previously rendered background tiles, so the sprite contact and slot changes in [factory](d1/works.png) are stronger evidence than the water under it. [Ship](d1/sail.png), [SPECIAL](d1/coast.png), [completion](d1/done.png), [rollover](d1/wrap.png) and [game over](d1/terminal.png) are artificial routes. Rollover shows continued rounds at ten. No separate credits encountered.

## Round 1 redirect · competitive controls

[Menu and pause routes](redirect/r1/notes.md) confirm two Select pulses with release between, Start and ordinary launch into 2 PLAY. To resume, wait out the first cue before pressing Start again. In the [controlled comparison](redirect/r1/site.py) after a camera edit, P2 right+A increased the heading index and fired a shell, left+B moved the index in reverse and fired a guided shot. The index changed only on every fourth turret update. Both tests used the same starting snapshot. No change of auxiliary bit observed. [Scenarios](scenarios.json) include exact input durations. No new external version evidence.

## US edition and release

The 24 KiB payload excluding the 16-byte header has CRC32 D308D52C, matching the [NesCartDB US cartridge record](https://nescartdb.com/profile/view/314/raid-on-bungeling-bay) for NES-BU-USA. The [US instruction booklet](https://www.nesfiles.com/NES/Raid_on_Bungeling_Bay/Raid_on_Bungeling_Bay.pdf) gives the English title Raid on Bungeling Bay. [GameFAQs](https://gamefaqs.gamespot.com/nes/587554-raid-on-bungeling-bay) and [VGCollect's US release record](https://dev2.vgcollect.com/item/5949) agree on 1987. The six factories and carrier-based helicopter flight in the manual match the local route evidence. The competitive controls above supersede the initial testing gaps.
