# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Round 1

Kirby's Adventure USA NES. Coordinator matched headerless SHA1 32473799f96406d73aa37d5cf66e0e27f1f339da and CRC D7794AFC to https://nesdir.github.io/D7794AFC_USA.html and checked https://kirby.nintendo.com/about/ . Local title shows HAL and Nintendo 1993. No finer revision assumed. Manual transcription https://www.world-of-nintendo.com/manuals/nes/kirbys_adventure.shtml suggests seven levels, double tap direction for run, Up for doors or flight, Down to swallow, B inhale/puff, A jump/swim, Select discard power and Start pause. Confirmed Start through title/file, left to align and Up through first door, right movement, flight and puff. Other actions remain hypotheses. Data Crystal RAM page unavailable via web. Room shortcut derived locally.

See scenarios.json for exact routes. Comma-separated inputs give frame count followed by entire held button set, bare count releases all. Each named start uses d1/<name>.snap or preceding route. Frame calls chunk at 20, 1.5M operation budget and 20s timeout each. Probe branches independently start emulator and import snapshot (boot uses fresh reset), reassert buttons and trace 1 frame per call up to 40000 operations and 10s each. d1/probe.py and r.py retain aggregate context with no rolling detail. d1/*.json gives summary and [physical offset, PC, effective four banks, hits] per ROM root. For warp see d1/catch.py and boss.py. Clean warp snapshot at instruction boundary supported early selector injection, overriding late edits. Input attempts with larger frame chunks hit time or operation limits in preliminary timing, excluded. No verified credits shortcut. Artificial room selection alone may omit flags for cutscenes, bosses and abilities.

## R1 ending

[Artificial credits and end route](redirect/r1/handoff.md#r1-credits). From b11.snap patch $056A=8. First credit at 120 neutral frames. [Sequence](redirect/r1/sequence.py) then sets $056A=1 after each 120-frame clip, final 300 frames neutral reach THE END. Special thanks and end screen in redirect/r1/seq6.png and seq7.png. No evidence of natural completion.

## Final route assessment

[Scenario records](scenarios.json) include ordinary pause, flight, contact, water and title narrative. No successful ability copy was confirmed. The [US manual transcription](https://www.world-of-nintendo.com/manuals/nes/kirbys_adventure.shtml) documents spitting inhaled enemies as stars and copying abilities by swallowing certain enemies. [Nintendo's chronology](https://kirby.nintendo.com/about/) and the [US cartridge record](https://nesdir.github.io/D7794AFC_USA.html) agree on the 1993 NES release. The credits shortcut above supersedes the first unsuccessful room-only attempts. The room probe names are snapshot identifiers. Use the recorded results for the scene actually reached.

## Round 6 README check

[Nintendo Life's NES listing](https://www.nintendolife.com/games/nes/kirbys_adventure) confirms the US release year 1993, platform genre and copy mechanic for Kirby's Adventure. The [instruction manual](https://www.world-of-nintendo.com/manuals/nes/kirbys_adventure.shtml) describes the choice between spitting out enemies as stars and swallowing them. This supports the existing public description. The local scenario evidence remains unchanged.
