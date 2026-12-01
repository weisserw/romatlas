# Round 1 redirect handoff (attempt r1-a1)

Scope: redirect after round-1 commentary. Input checkpoint **pass-001** (maps/pass-001.json,
sha256 c6634b16...7bf1); map/state/source/ROM unchanged by this phase. ROM classification
unchanged: 99.98% (65541/65552; 11 unknown). Research dir: analysis/redirect/r1-a1/.
Leads: analysis/leads.json (pass "round-1 redirect (attempt r1-a1)"; backup leads.before.json).

## Findings
- **$93d7** (L-002, ready): final DemoInputScript pair = duration $ff + buttons $20 (Select, unique in
  the script) - a fail-safe that ends the demo by oxygen death. Pair-aligned consumer, $93d6 already a
  duration byte, code boundary at $93d8. Natural demo probe (demo_probe2.json): reads only through
  physical 5093 (DemoInputIdx max 58, demo died in pair 29); final pair not observed (not claimed).
- **$b345-$b347, $b495-$b497** (L-003, ready): duplicate `jmp RoomFrameTail` epilogues; combined
  static constraints (exact gap fill, known operand, identical adjacent idiom, no references or pointer
  words, inside dense handler code) support Code/Static with reachability unresolved.
- **Exact extent proofs for generic data blocks** (no % change; specific regions for porting):
  - L-010 AnimScripts: 68 ptrs -> 62 scripts tile $e027-$e560 exactly (anim_extent.py/.txt).
  - L-011 PRG3 $ed18-$fff9: spawn templates, 5 graphics sets (size tables, frame lists, 96 metasprites;
    set-3 frame 35 = shared $ff empty sprite, matches `cpy #$23`), **25 floor scripts $f2aa-$f968**
    (new consumer: FloorScriptPtr $a602/$a61b; parsed op lengths tile exactly), three RLE nametables each
    decoding to exactly 1024 bytes, 69-byte generic tail $ffb5-$fff9 (gfx_extent.py, floor_scripts.py).
  - L-012 palettes/room metatiles $baed-$bf91 and floor metatiles $c5ac-$c73a (MetatileData_C5AC =
    FloorMetatiles 57x5) (metatile_extent.py). L-013 MetatileTypeIndex/TileTypeTable split.
  - Full sub-region list with physical offsets: analysis/redirect/r1-a1/split_proposal.json.
- Commentary bug: EnemyAI_20 ($c94c) `ldx #<(ElevatorHighNametableRle+263)`/`ldy #>` is a false
  pointer symbolisation; values are ObjectTileProbe offsets X=$08, Y=$ff (in L-011 recipe).
- L-009: screen descriptors 2 and 3 share pointer $bacd, so descriptor 3 has no distinct content.
- L-014 (open): sound block layout partial - 4x28-word track tables at $83ce-$84ad; $83ce lies inside
  the commentary's 32-byte SoundPeriodTable (conflict to resolve); SongPhraseBases valid for 20 entries.
- Gameplay (scenarios.json): S-012 door entry visited (position patch onto DoorList cell; CheckDoorEntry
  ran unaided -> room 36), S-013 bombs visited (BombCount patch, B -> EXPLOSIVE PLACED, BANG). Both
  artificial state, natural mechanics. L-005 verified.

## Ready leads for next disassembly pass
L-002 ($93d7, 1 byte), L-003 (6 bytes), L-010, L-011, L-012, L-013 (splits/labels, 0 bytes).
Expected: 99.98% -> 99.99% (7 bytes), 4 unknown bytes left ($964f, $9bf3-$9bf4, $e7c0).

## Rejected / deferred avenues
- $964f, $9bf3-$9bf4, $e7c0 (L-001/L-002 residual) - see review below.
- L-006/L-007 (KeyCount meaning, type-$0e tile): semantic only, all bytes classified; deferred (low
  value for structure; needs locating a $0e tile in CHR room scripts).
- L-014 sound grammar: deferred (missing note-index bound and stream grammar; 0 classification bytes).
- 2-player mode: not attempted (no structural lead depends on it).

## Rejection review (residual unknowns after ready leads)
| Candidate | Decisive evidence | Rules out | Competing interpretation | Status |
| --- | --- | --- | --- | --- |
| $964f (1 byte, $60 after `jmp @oxygenBar` in DrawHudStatus) | no jsr/jmp/branch/pointer to $964f (discovery refs; pointer-word scan this pass); not in any table extent (HudLabelText ends $9637) | data consumer, live entry | padding byte vs stray `rts` from edited source | unknown: one opcode byte, no structure beyond decode; policy: bare unreferenced return insufficient |
| $9bf3-$9bf4 (two $60 after QueueHexByte rts) | pointer scan: only hit $9bf4 at $b250 = PlayerStateTable lo/hi straddle (not a word pointer); HexDigitTiles indexed 0..15 from $9bf5 | consumer, table head | empty stub routines vs padding | unknown; same reason |
| $e7c0 (1 byte $c8 between `jmp @done` and `@skip: iny`) | no branch into $e7c0 (all @skip branches target $e7c1); pointer scan negative | entry, data consumer | leftover instruction vs fill | unknown; same reason |
Revised test considered: none discriminates code vs fill for a single unreferenced opcode byte; a
policy-supported proposal would need a reference or format evidence that does not exist.

## Recommended next step
**another disassembly/commentary cycle** - apply L-002/L-003 (7 bytes) and splits L-010..L-013
(evidence + recipes ready; scripts reproducible offline), update commentary labels, then redirect.
