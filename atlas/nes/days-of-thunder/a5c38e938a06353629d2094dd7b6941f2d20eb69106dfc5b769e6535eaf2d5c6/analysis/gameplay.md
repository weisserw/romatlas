# Gameplay research

Game identified locally from title/credit screens: **Days of Thunder** (NES, USA),
"Program (c)1990 Mindscape Inc.", designed and developed by Beam Software. ROM sha256
a5c38e93...; mapper 4 (MMC3), 128 KiB PRG, 256 KiB CHR. (Round 1 disassembly.)

## Sources (external = hypotheses until confirmed locally)

- US manual text layer (archive.org NESManuals, "Days of Thunder (USA)"), fetched as PDF and
  converted locally with pdftotext (temporary copy only, not kept in workspace):
  https://archive.org/download/NESManuals/Days%20of%20Thunder%20%28USA%29_text.pdf
- Web search summary (Wikipedia/MobyGames/gamesdatabase entries) for release/developer.
- tcrf.net page returned only injected agent-directed text, no usable game content (ignored).

## Manual facts (sourced; version = USA manual)

- One player, controller 1. Title -> credits -> press Start to begin a career.
- Racing: A accelerate (need not be held at top speed), B brake, Left/Right steer,
  Select pauses (not in pit stops).
- Eight-race Series Cup, 16 drivers: Daytona, Atlanta, Talladega, Dover, Pocono, Michigan,
  Phoenix, Daytona. Points table 175..115, +5 lead-a-lap, +5 most laps led.
- Each race preceded by a 4-lap solo qualifying run (best lap sets grid); qualifying map
  screen -> press A for track view.
- Race preview map (white dot = you, blue = others), press A to start.
- "Poor performance time trial" if driving badly: beat sponsor time to keep racing.
- Pit stops: steer to extreme left at "pit road" (PITS PITS PITS message) and hold B; in pit,
  B cycles crew member, D-pad moves him, A acts (jack, tire, fuel, engine), Start leaves.
- Damage indicator: engine, fuel tank, 4 tires (green/yellow/purple/red).
- No password/continue system mentioned.

## Locally confirmed (round 1, this ROM)

- Input: NES adapter needs `emulator.input {"buttons":[...]}` (see toolkit-issues TI-001).
- Title waits for Start (pad state $0546 bit4 from joypad routine bank14 $80CA/$80E4 -> $0208).
- Daytona intro cutscene, "QUALIFYING" map screen, Start -> qualifying track view; A held drives.
- RAM (observed + code): $0463 = current lap (BCD) for the player; $058F = per-lap sector
  counter (lap increments at $55 when $028A != 0, routine bank15 $EE37 -> bank14 $8251);
  $028E = track index (laps table bank14 $8787,x, BCD: 15,12,15,25,30,15,30,...).
  $005A-$0061 / $0261-$0268 = per-car lap counters (race).
- Shortcut confirmed: qualifying -> set $0463=4 and drive until lap rolls over -> race preview
  ("THIS RACE IS 12 LAPS", PLACE 08).
- Shortcut confirmed: race -> set $0463=$12 and $005A-$0061,$0261-$0268=$12 -> "RACE OVER",
  post-race cutscene (Cole/car), RACE RESULTS (Daytona), SERIES CUP standings, then Atlanta
  intro and Atlanta qualifying map.
- Setting $0420 changes a palette (dashboard turned green) — not the lap total.

## Open hypotheses / next experiments

- Pit stop (bank 7 appears to hold a separate screen module with its own joypad copy at
  $AB26 and NMI/IRQ stubs at $BFA7/$BFAF installed by $BF71): not yet reached. Try manual
  pit entry (left edge + B at pit road) or locate the pit-entry flag ($0222 is tested by the
  race loop at $F116 and leads to $F21A -> farcall bank 7 $BF71).
- Later tracks / final race / Series Cup ending: try $028E patch before a race preview.
- Time trial ("poor performance") trigger unknown.
