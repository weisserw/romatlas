# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Round 1 · Mechanized Attack, US NES

Coordinator verified PRG and CHR CRC32 9EEF47AA and F50AE4EB, combined 5EE6008E, against [NES Cart Database](https://nescartdb.com/profile/view/1218/mechanized-attack), NES-A6-USA, June 1990. SNK Corp. of America and 1990 appear on screen. No separate revision inference.

[NEStalgia, episode 324](https://nestalgiacast.com/episodes/324-mechanized-attack/) suggests an area selector including the ending, controller play, alternative light gun and branching stages. The local handlers and experiments below independently confirm the controller menu and ending. Light gun play is unavailable in the baseline debugger.

At frame 258 press Start to enter controller mode. B fires at the cursor and selects an area, A triggers the alternate effect, D-pad moves, Start pauses during active play. Initial choice is centered. The title checks pad 1 held bits $66 and pad 2 pressed bits $C1 at $E6B8–C5. Hold B+Select+Down+Left on port 1 and A+B+Right on port 2 together, then release both. Settings use Up/Down and A/B, Start leaves. The low nibble of $07AB selects the route when bit 7 is set. $EA00 contains four-byte records with stage number, packed outgoing routes, image selectors and graphics bank. Route F enters the ending via $EAA8. At a loaded single-choice screen, editing $11 before firing changes the selected route while preserving the normal initialization path. See [tested routes](scenarios.json). No external claim supplies classification evidence.

## Round 2 clarification

The [route check](redirect/r2-selectors/handoff.md) distinguishes entering the choice screen with route F already set from selecting F on that screen. The former starts the ending. The latter first installs stage 12. The RAM-assisted run established scrolling mission text and advancing cursors. It did not demonstrate natural stage completion or the full staff roll.
