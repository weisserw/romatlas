# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Round 1 · Super Spy Hunter

The local title screen shows Sunsoft 1991, Nintendo of America licensing. US release likely, revision unknown. The [NES manual](https://www.digitpress.com/library/manuals/nes/Super%20Spy%20Hunter.pdf) describes Start/pause, manual cannon control with A and item capsules. B with Up moves and fires in our road trial. The [NES cheat guide](https://etherealgames.com/nes/s/super-spy-hunter/cheats-secrets-tips-tricks/) suggests eight A presses then Start at continue. Verified here on an artificially reached continue screen, opening Hyper Tennis versus CPU. A+B+Select with Start at title for life selection and a pause power-up code remain unverified. No password assumed.

PRG05 $BCD7 increments the stage ID $64. $BCFE checks against six and branches to the ending chain. The $C3EC loop branches on $60 bit 3 for completion or bit 2 for death. $7C negative at $C45B gates boss updates. $96F0 in PRG12 chooses by $64, then $7D. Stage 6 has a further $0166 sequence. See [scenario recipes](scenarios.json) for vehicle changes, encounters, death, continue, bonus and ending. The bonus, later roads and ending are RAM-assisted. No claim of natural completion.

### Release identification

The PRG plus CHR CRC32 AB41445E matches the [US NES-UY-USA listing](https://gamehacking.org/system/nes/s/13). [MobyGames](https://www.mobygames.com/game/30439/super-spy-hunter/releases/) and [NesCartDB](https://nescartdb.com/profile/view/405/super-spy-hunter) date the US release to February 1992. The title screen copyright year differs. The manual describes shooting weapon vehicles and collecting the capsules they release.

## Pass 002 · saved route confirmations

[Scenarios R1-reel and R1-pause](scenarios.json) confirm natural life selection by holding Start and Select for 25 frames from drive.snap, and the pause upgrade sequence from fire.snap. Reel entry did not require A or B in the tested route. R1-end confirmed the staff roll and return to driving on the assisted route. See [review](round2/method.md).
