# r3-a1 (round 3 redirect) notes
Input: pass-003, maps/current.json == maps/pass-003.json (sha256 79432647612a74b5...). No experiments run (disk tight, no discriminating test).
Checks (static, from commentary/source/game.asm):
- $AEA2: other DrawOnePiece callers (game.asm ~2576, ~2979/2989) use 4-byte (dy,dx,tile,attr) records with
  stride 4 and no count/terminator; WritePiece reads exactly 4 bytes. No terminator precedent for a 5th $60.
- $F858: PlayDmcSample ends in RTS at $F857; DelayLoop at $F859 observed. Unchanged from r2-a1.
- Static-only code ($FD41/$F99A/$FA5B): already classified; r2-a1 refscan.out is whole-PRG, so it cannot
  hide an absolute/immediate-pair reference to either byte. No new evidence.
- scenarios.json: ending (crown) and post-ending visited; only remaining deferred item is full natural
  play of higher classes (data-only differences, no unknown-byte connection).
Result: no new evidence or corrected inference; round-2 rejection review stands.
