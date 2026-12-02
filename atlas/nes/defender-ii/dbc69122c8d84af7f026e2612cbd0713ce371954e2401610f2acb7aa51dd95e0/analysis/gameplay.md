# Gameplay research

## Identification (local, confirmed)

- Title screen (frame ~60 after power-on) reads "DEFENDER II", "(C)1981 Williams
  Electronics Games, Inc.", "Sublicensed from Atari Corp. by HAL Laboratory",
  "(C)1988 HAL America, Inc.", "Licensed by Nintendo of America Inc." -> NES
  Defender II (HAL America, 1988, North American release). NROM-128 (mapper 0),
  16 KiB PRG mirrored at $8000/$C000, 8 KiB CHR ROM, vertical mirroring.
- PRG contains an ASCII developer string ("DEBUGED BY TOSHIO SENGOKU ( Intelligent
  Systems ) 1987/07/31 15:00") at CPU $C647; it is not displayed in observed play.

## External sources

None consulted in round 1 (no browsing performed; local evidence sufficed for
the first pass). Any future web notes must record URLs and version caveats here.

## Controls and RAM contracts (locally observed; round 1)

Sourced instructions: none. All items below are local observations/hypotheses.

- Joypad read at $C434 (strobe $4016, 8 reads per port). Held buttons in $19/$1A,
  new presses in $1B/$1C. Bit order observed: $10 = Start, $20 = Select,
  $08 = Up, $04 = Down, $01 = Right; A/B in the high bits.
- Start on the title begins a 1-player game (hold ~10 frames). Start in game
  toggles pause ($3B).
- Title idle for ~900 frames enters an attract/demo game driven by an input
  script read from $C903,y (routine $CEF4) — observed visually (demo ship and
  enemy on screen in shots/t2 of round 1 scratch).
- $3E = lives remaining for the current player (observed 4 -> 3 -> 2 on deaths).
  Writing $3E=0 before the next death produces game over and return to title
  (artificial; round 1).
- $32 = current player index; per-player arrays at $5A/$5C/$5E (x=$32):
  $5A = enemies left to spawn in the wave (starts $0F wave 1), $5C = 8 at wave
  start (humanoid/lander related, decremented at $E138), $5E = wave number
  (incremented at $CF71).
- Enemy object slots: $0400 + n*$20 (10 slots, $D6ED counts them) and
  $0560 + n*$20 (4 slots, $D6FB); byte 0 = $F4 means empty. Wave-complete
  check at $CF11 sets $EE = $20 when $5A=0 and no enemies remain.
- Wave shortcut (artificial): $5A=0 and $F4 in byte 0 of every slot above sets
  $EE=$20, but in round 1 the wave-complete sequence did not advance past
  $EE=$20 within 720 frames (see scenarios.json). The countdown mechanism of
  $EE is unresolved.

## Corrections from round-1 commentary (static code reading)

- $3E is not the lives counter: it is only touched by PlaySound ($CE5B) as a
  divider for sound $13 (every 5th request sounds), which explains why it changed
  on deaths. Reserve ships are Lives $54,x (decremented at $CFE0, bonus at $CE38,
  game over when 0 at $D139); smart bombs are $56,x.
- $EE, $E9, $EB, $EC, $ED lie in the slow-timer block $E0-$EF, decremented every
  11th frame by $C3CC (skipped while paused); the wave-end sequence acts at
  $EE = $1F/$1E/$03/$01 (WaveEndSequence $CCBF). Untested at runtime.
- Object status byte: $F4 = free, 0-4 = horizontal world sector relative to the
  camera (0 = on screen); the stargate warp moves all enemies two sectors.

## Round-1 redirect corrections (analysis/redirect/r1-a/, tested locally)

- Round-1 disassembly scenarios received NO controller input (toolkit TI-3: the NES
  emulator.input ignores button/pressed; it needs `{"port":1,"buttons":[...]}` with
  the full held set). Everything labelled "1-player game" in round 1 was the attract
  demo (GameActive $35 stayed 0; Lives/score changes came from the demo player).
- Tested route to a real game: power-on, 120 frames, hold Start 6 frames (title ->
  menu, Var0104=1), release 60 frames, hold Start 6 frames -> GameActive=1,
  StartNewWave runs when StateTimer $E9 reaches 1 (~300 frames later). Select taps on
  the menu step MenuCursor (bit 1 = two players, bit 0 = game B; static reading).
- Controls confirmed in play: A fires, B smart bomb ($56,x decrements), d-pad
  thrust/vertical, Start pauses ($3B). Reserve ships $54,x start at 3 and the first
  is spent at wave start (shows 2). Natural game over observed after ~5400 frames of
  random play; title returns.
- Wave complete (artificial: EnemiesToSpawn $5A,x=0 and every enemy record byte 0 =
  $F4 after the wave is initialised) now works in a real game: WaveEndStep $EE
  $20 -> 0 at one step per 11 frames, "ATTACK WAVE n COMPLETED / BONUS x m" screen
  with humanoid icons, then StartNewWave with Var37=3 (wave+1, tier+1 up to 3,
  EnemiesToSpawn = 2*tier+15). The slow-timer reading of the commentary is confirmed.
- No ending exists in code: waves repeat with tier capped at 3; game over is the only
  terminal state (static reading, analysis/redirect/r1-a/static-findings.md SF-6).

## Round 2 (disassembly, tested locally)

- Natural wave completion is practical with an input-only aiming bot that reads RAM:
  ship PlayerShip $03C0 (+1 Y, +3 screen X, +8 bit $10 = facing left), enemy records
  $0400+$20n / $0540 / $0560+$20n (+0 sector, 0 = on screen; +1 Y; +3 screen X), enemy
  bullets $0680+$20n. Align Y, face the target, tap A every other 2-frame step; B when an
  enemy is within ~24 px or 5+ are on screen. Waves 1-6 cleared in ~15000 frames
  (analysis/round2/natural-1p-bot-inputs.json). ShipDeathTimer $D5 != 0 marks a hit.
- Obj0540 did not spawn in fast natural play; passive play lowers WaveClock $EC but the
  test ran on the last reserve ship and died (scenario S13).

## Round 2 commentary (static reading)

- Song 0 is the game-start tune: MusicUpdate resets triangle/pulse 2 for song 0 and then
  loads its header like the others (corrects redirect SF-5 "song 0 never loaded").
  Songs: 0 game start ($10), 1 wave complete ($11), 2 pause ($12), 3 title ($13, at
  power-on and every 5th game over).
- Sound effects by requester: 0 warp, 2 enemy destroyed, 3 materialise, 4 humanoid lifted,
  5/6/7 enemy shots (wanderer / mutant / lander or Obj0540), 8 bonus ship or humanoid
  caught, 9 ship hit, $0A laser, $0B background hum (every play frame), $0C turn,
  $0D humanoid lost, $0E smart bomb, $0F ship explosion; sound 1 has no requester.
