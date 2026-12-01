# Gameplay research

Game: Power Pad "Dance Aerobics" (title screen reads "(c) 1988 Nintendo", "SIDE B").
NES, MMC1, 64 KiB PRG / 32 KiB CHR. Requires the Power Pad (side B, 12 buttons) on port 2.

## External source (hypotheses until confirmed locally)

- https://en.wikipedia.org/wiki/Dance_Aerobics (fetched round 1). Japanese original Bandai
  "Aerobics Studio" (Family Trainer). Normal mode: four classes initially, four more unlock by
  playing through; follow instructor's steps (some levels add hand moves); score starts 100,
  -10 per mistake; song failed at zero. Pad Antics: Tune Up (free composition on 10 outer pads),
  Mat Melodies (repeat melody), Ditto (Twister-like). Aerobics mode = Studio 5/10/15/20, no
  progression. GameFAQs/StrategyWiki returned HTTP 403; Pass Stamp/ending not covered by sources.

## Local findings (confirmed against this ROM, round 1)

- Controller 1 (standard pad) is read every frame (routine $F870/$F8B0, state $030B/$030C).
  Start on the title advances to the mode menu (title state `$25`=1 -> 2). In play, Start = pause
  ($B23E), Select = abort/return checks ($B0F7, $B0BB).
- The Power Pad is read at $F93F ($4017 bits 3-4, 8 x 2 bits) and decoded by $F967 using the
  16-byte table $F98A into `$10/$11/$12` (low nibbles = 12 buttons). Newly-pressed bits go to
  `$0312/$0313/$0314`. The debugger has no Power Pad device, so pad presses are injected
  artificially: run_until PC=$F906 (just after decode), write `$10-$12`, continue
  (analysis/tools/ses.py `pad`). Button n mapping: byte x=(n-1)//4, bit = 8 >> ((n-1)%4).
- Mode menu (state `$25`=2, handler $AFA9): pad $10 bit 8/4/2/1 -> Dance Aerobics / Pass Stamp /
  Pad Antics / Aerobic Studios. Mode stored in `$26` (from table $B492), level in `$29`, scene
  index `$4F` (5-byte records at $B32E).
- Pass Stamp (handler $B00B/$B028): up to 7 stamps compared with the fixed sequence at $B3CD
  (05 03 09 07 04 08 0A); stamp value = button number. Pad button 6 (`$0313`&4) confirms. If every
  entered stamp matched, level `$29` = number of stamps. This is a built-in level shortcut.

## Round-1 progression results (local)

- Stand on pad buttons 6+7 (`$11`=$06) to start a Dance Aerobics session; warm-up, then the
  judged "FOLLOW ME" phase (~2400 frames in). Judge at $ADB4 compares `$030F-$0311` with the pose
  from table $9B82 indexed by `$49` (bit 7 = mirrored). Injecting that pose (autoplay) keeps
  mistakes-remaining `$2A` at 10; no input drops it (10 -> 6 in 900 frames).
- `$28` = routines remaining (4 at level 1, 64 at level 8); `$29` = level-1.
- Pass Stamp 5,3,9,7,4,8,10 + button 6 => LEVEL 8 (`$29`=7), night studio.
- Artificial: `$28`=1 at level 8 then autoplay => "RELAX AND ENJOY." end sequence. What follows was not
  observed (lead L006).
