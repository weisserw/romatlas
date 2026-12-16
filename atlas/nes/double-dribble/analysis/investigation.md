# Investigation ledger

## Round 1 disassembly (2026-12-06) - checkpoint maps/pass-001.json

Method summary (details: analysis/handoffs/round-1-disassembly.md):

- Toolkit static discovery is unusable on this mapper (TK-003: stops at every JSR), so
  code was found with a local recursive-descent analyzer (analysis/tools-round1/sa.py,
  analyze.py): roots = RESET/NMI/IRQ vectors + every observed opcode fetch (7792 ROM
  addresses from traced scenarios S01-S12); successors = branches (with known-flag
  always-taken detection incl. complementary branch pairs), JMP/JSR within the same
  16 KiB bank or the fixed bank, `ldy #n; jsr $C159` bank selection for fixed->banked
  calls, and inline word tables after `jsr $C41C` (dispatcher: pla/pla return address,
  asl index, jmp ($0000)). Tables are accepted when closed (end at first handler) or
  bounded by an invalid word (one case: 1:$A4D5, 4 entries). Result: 21126 code bytes
  (16818 observed, 4308 static), 0 boundary conflicts, 0 illegal/BRK hits; every
  observed fetch lies inside the code set. Every region was re-validated by
  map.annotate/map.validate decoding in its bank context.
- Data with exact structural proofs:
  - VRAM RLE streams: loader $C547 (observed) uses bank table $C5C9 (50) + pointer
    table $C5FB (50 words); parsing all 50 streams to their $FF terminator tiles banks
    3-6 completely from $8001 to the fill, plus parts of banks 1, 2 and stream 0 at $C65F.
  - Bank-2 metasprites: table-of-tables $81C3 -> $828D/$8BCB/$8EAA, plus $90C4 used by
    renderer $801A; simulating the renderer over every entry covers $8383-$A7C2
    contiguously (except 3 x 144-byte same-format blocks, kept as generic data in that
    region). Corroborated: 1121 distinct ROM data reads observed in bank 2 during
    attract/intro all fell in these regions.
  - DPCM: table $CBC4 (5 x 4 bytes -> $4010-$4013 by $CD85) gives sample ranges
    $DA40-$FFC0; the gaps between 64-byte-aligned samples are uniform $FF.
  - Bank 1 sound header table $84CC (68 x 3 bytes, closed at $8598) and sound data
    $8598-$92E6 (all pointers land inside; ends with $FF before code).
  - Bank ID byte at the first byte of every bank (read by $C159/$C16D), bank-select
    table $FFD0, trailer title text $FFE2, vectors, iNES header, $FF bank tails.
- Generic data rule (R1, analysis/tools-round1/datacls.py): gap whose start (+-3) is
  read by an absolute/indexed operand of classified code, linear decode from the start
  hits illegal/BRK, and no JSR/JMP to known entries inside. Up to 3 trailing bytes are
  left unknown when the following code start is not a known entry (3 cases).
- Code-likeness scan of large data blocks (codelike.py) found only nonsense sequences
  (e.g. repeated `ldy #imm / bvs`), supporting non-code.

Leads produced: L-001..L-007 (analysis/leads.json). Unknown remainder 1768 bytes:
fixed-bank and bank-0 code-like fragments without callers (L-001, L-002), bank 0
$B5B1-$BAF1 1344-byte unreferenced block (L-003), small data-like gaps (L-004, L-006).

Rejected/limited claims this round:
- `budget`-based discovery runs: superseded by local analyzer (TK-002/TK-003).
- Range-filtered Read streaming over code ranges is impractical (Read events include
  operand fetches; 64 MiB fills in ~10 frames). Only data-only ranges are usable.
- Tie-score overtime (S11): no visual confirmation; retry with a screen check.

## Round 2 disassembly (2026-12-06) - checkpoint maps/pass-002.json

Input: maps/pass-001.json state; ready leads from redirect r1-a1. Each lead was re-verified
independently (tools: analysis/tools-round2/refs.py operand scan, show.py decoder, gaps.py;
annotations applied by analysis/tools-round2/apply_r2.py through the live server on
analysis/state.json).

- L-003 verified: StreamCourtEdge $B530 re-read: col=$06BD in 0,2..40 (cmp #$2A), offset col*16,
  32-byte records to PPU $1B00+col*16, base words $B529+y (y=2,4). Extent 2x672 from $B5B1/$B851
  ending at $BAF1. Annotated CourtEdgeTilesLeft/Right (Data, Observed via E1 reads).
- L-004 verified: readers $843F, $AC54 (zones 0..6 from $AC25, or constant 2), $D9D6 (ObjDir*4,
  4 bytes), $9EA7 (x=2..11), $990B/$9913, $BB4F, $C102 (x=3..0), $C3AC (TitleChoice) checked;
  FoulTextTiles and the team table extended over their tails; $8BE8-$8BF7 generic data (JAM in
  every alignment).
- L-006 verified: VramStringPtrs[$21]=$AE48, [$36]=$AE99 parse to $FE at $AE6F/$AEAB with the
  $C724 format ($FD next record, $FE/$FF end); both ids queued by bank-1 code $AD19/$AD7C.
  Menu time table region now $A364-$A38B (40 B); MenuLevelCursorX $A58F (4 B).
- L-008 verified: BMI $B16C / BPL $B43D fall-throughs. Fixed analysis/tools-round1/sa.py
  (complementary-branch rule now requires the previous instruction of the same walk at a-2;
  workspace-root lookup). Re-run: 21146 code bytes, 0 conflicts; the only new bytes are these 20.
- L-009 reviewed per fragment: 19 accepted as Static code (reachability unknown) on idiom/contract
  evidence (e.g. $C4B3 STX $00/LDX #0 feeding BCD add that reads $00,x; $C71B queuing two strings
  via $C724/$C72F; $A004 = the $91FB/$A431 JSR $B448/BCS/JSR $A347 idiom; dead JMPs $8B57/$D85F
  target branch joins in parallel routines, confidence 0.6). Rejected 7:$C261-$C262 (single
  LDA #$80 before shared tail $C263; not discriminating) -> L-011 blocked.
- L-010 unchanged (blocked). Gameplay L-005 deferred (no unknown byte depends on it).
