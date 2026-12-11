# Game familiarization — round 1

ROM title screen confirms Fist of the North Star, 1989 Taxan / Shouei; likely USA version, revision not independently established. Mapper2, 128 KiB PRG, CHR RAM.

Manual transcription: https://www.world-of-nintendo.com/manuals/nes/fist_of_the_north_star.shtml (NES-HO-USA). Hypotheses: eight stages; up jumps, down crouches, A punches/B kicks, A+B shoots, Select chooses VS training, Start begins/pauses. Room transitions use A+B then right. VS practices first four stage opponents; A+Start continues at Time Over. Confirmed title Start enters stage1 introduction; combat controls pending observation.

TAS mechanics: https://tasvideos.org/GameResources/NES/FistOfTheNorthStar . Enemy IDs at RAM $0398 and $03AA; powerup ID5 reportedly advances level. This is an actionable shortcut hypothesis, not confirmed structure. Claims US/Japan differences (US missing interstage NPC cutscenes); source's punch button attribution conflicts manual, so test both. Need enemy record/collection contract before trying ID edits; arbitrary ID writes alone would not prove stage progression.

NES input API requires `buttons:[...]` full current set, release `buttons:[]`; shared button/pressed documentation did not apply. Initial invalid-shape attempts silently no-op; do not replay them as gameplay.

## Round2 redirect progression completion
Known initialized title shortcut $FF=2/5 now tested for stages3/6 from clean title snapshot. Both distinct scenes/HUDs and RAM$EE/$EF=2/5 confirmed, with9frames movement/attack/jump input sets and actual instruction aggregates, effective PRG[0,1,14,15]. All8initial stage areas now visited; no natural boss defeat claim. Route/captures/snapshots in scenarios.json and redirect/r2-stale-layout/progression-results.json. No new external factual claim or web research required.
