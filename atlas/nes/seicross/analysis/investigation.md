# Investigation ledger (pass-001, updated at final acceptance)

All bytes have a structural classification. Method: recursive traversal from reset, NMI and IRQ vectors, then four consumer-proven dispatch tables:
- $95EB ObjectHandlerPtrs (97 words; types < $60 accepted, last word $FFFF), return address $970C pushed at $9703 before jmp ($0093).
- $9C6F RivalStateHandlers (4) and $AFC7 ShotStateHandlers (2), via jmp ($008F).
- IRQ/BRK vector $FD0E is a single RTI ($40).

Independent extent checks: spawn scripts are whole 4-byte records from $D482 to $E7DE; metasprites $E89E-$F104 parse exactly into terminated lists that contain
every pointer target; 16 sound-effect lists end at $F1BD; 7 songs each end on their terminator; each stage map is 432 cells ($6C00 >> 6) x 3 bytes and the three
abut exactly; metatile counts agree between the tile and attribute tables: 63 full metatiles ($C0E6 tiles, $D2A6 attributes) and 16 half-height bottom
strips ($D0A6 tiles, $D3A2 attributes).

Static-only code with no known caller (complete, RTS-terminated, uses the same variables as siblings; not claimed dead):
- $928D-$92A3 writes $5C..$59 to PPU $209B. $9F6E-$9F94 distance test. $9F95-$9FC1 homing step.

Table meanings corrected after the first pass: $868F is the gate wall. $E7DE holds full collision-box width and height, extending right and up from the
object position. $9FC5 holds score-caption pointers. Types $59-$5F are invisible item spots.

Generic / partly understood data:
- $FD0F-$FFF9 (747 bytes): leftover build-machine memory (symbol records CP_TAG_DATA, WIN_DATA, PPR_DATA..., tokenised source lines with ASCII/Shift-JIS comments).
  They concern another program (tag-match modes), have no reference from code, and are clearly non-code. Five symbol names are 59 bytes apart. From $FE63,
  source lines are linked by $FE, previous length, own length. The other fields are not decoded.
- $9FC3-$9FC4: two bytes between a state byte and a pointer table. No operand or pointer was found that reaches them.
- $F0BB/$F0C7 metasprites have no terminator, so drawing continues to the end of $F0D3: seven and four sprites.

Behaviour confirmed in the emulator, mostly from patched RAM states. Scripts and results: analysis/redirect/r1-behaviour/ and analysis/redirect/final-checks/.
- $96BD: the limit index is not halved. 8-15 cleared stages give a shot limit of 2-3 and no practical tank limit; 16 returns to normal.
- $9F15: a clear path returns X = 0, so a driving rival obeys object 0's avoidance bit.
- $AD5F/$AD9B/$ADD0: a failed shot can leave a state byte that delays a later rival by about 256 frames.
- $9803: the type is stored before the rival and tank limits are checked. A skipped fifth rival explodes and adds 300 points; a skipped tank lingers at the top edge.
- $A903: the raptor's attack test holds for two frames, giving up to two shots.
- $9B24: hitting a wall costs two energy per hit, every two or three frames while steering into it.
- $81DB: a warm reset keeps the last scores.

Nothing is open for classification. Names and explanations are in commentary/source/game.asm; remaining questions are in commentary/uncertainties.md.
