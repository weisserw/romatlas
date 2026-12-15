# Round 1 / redirect handoff

Status: **FINISHED** (research complete for this cycle; next disassembly cycle warranted).

## Scope
Input checkpoint pass-002 (99.54%, 1,206 unknown bytes in 45 pieces) + commentary round 1
(FINISHED). Attempt directory: `analysis/redirect/r1-a1/` (scripts, results, captures).
No map/state/source/ROM changes; research and lead records only. Leads file updated
(analysis/leads.json pass entry "round 1 redirect").

## Findings
1. **Root cause of the bank-6 fragments (L-002):** tools/sdis.py treated GetMapMetatileAt
   ($D1C3) and CallObjMoveByDelta ($C18A) as bank-changing calls, so their callers' return
   continuations were never decoded. Both save PrgBankShadow in SavedPrgBank ($C7) and restore
   it via SetPrgBank before returning (the NMI uses its own $C3). sdis also propagated
   "changer" status from a preserving trampoline to its callers ($E840/$E871). Rerun with the
   correction (`r1-a1/rerun_sdis.py`): +207 instructions / 464 bytes, exactly the six bank-6
   unknown pieces, 0 lost, 0 overlaps, 0 new bad decodes. Artificial spawns of object types
   $03/$09/$0A/$0B/$0F/$10 fetched opcodes in all six pieces (`rt_objects*.json`).
2. **Bank 4 L-001 ($8631-$8702, $9272-$92A7, 264 B):** coherent unreferenced routine + callee.
   Its operands land exactly on independently format-bounded tables ($9947 3-frame pointer
   table, 28-byte frame sequence at $9974 guarded by `cpx #$1C` with values 0-2 and ending at
   $9990, 1-word table $9990 -> $9992 ending at $9997). No reference found; not executed
   during bosses 1-5. Proposed Static code, reachability unknown.
3. **Bank 3 L-003 (22 pieces, 307 B):** an independent stream walker (`r1-a1/sndwalk.py`,
   parsers $81D6/$8817, 52 headers, 89 track + 10 DMC streams) consumes 20 pieces fully, with
   0 stream bytes on code; $BA60 is inside UnusedStreamB ($BA59-$BA73, ends $FA), a near-copy
   of UnusedStreamA; $BEC9 is inside DMC sample records pointed to by DmcSampleTable entries 43-48.
4. **Data extents (`r1-a1/verify_data.py`):** boss images/pointer tail and title nametable
   (L-008), whip sound ids (L-009), PlayerFramesGun tail, Palette20/21, DMC sample $F800 641 B
   (L-010), bank-4 metasprite frames and EndingScreenB (new L-012): every piece lies inside a
   consumer-bounded object.
5. **Gameplay:** house bosses 1-5 visited (artificial: $CA=n, $C5=2 like BuildingMaze $8961);
   capture `r1-a1/captures/bosses-1-5.png`. House-interior entry contract found statically
   (UseKey $CF93), not attempted.

## Ready leads for the next disassembly pass (1,205 of 1,206 unknown bytes)
| Lead | Ranges (physical) | Role / provenance | Bytes | Recipe |
|---|---|---|---|---|
| L-002 | b6 0x18BDD-0x18C1E, 0x18C8D-0x18CFE, 0x18D78-0x18DC6, 0x19045-0x1906E, 0x190C1-0x190F2, 0x199CE-0x19A3E; banks [12,13,14,15] | Code, Static (fetched in artificial spawns) | 464 | In tools/sdis.py add 0xC18A, 0xD1C3 to PRESERVING and skip preserving entries in bank_changing_routines propagation (see `bcr_preserving` in rerun_sdis.py); rebuild with tools/build_map.py; verify the +207 instructions only fill these gaps |
| L-001 | b4 0x10641-0x10712, 0x11282-0x112B7; banks [8,9,14,15] | Code, Static, unreferenced | 264 | Add extra static roots $8631 (bank 4) in build_map; label as unreached boss-part routine + slot-4 spawner; note no known caller |
| L-003 | b3 22 pieces (r1-a1/sndwalk_result.json) | Data (sound streams, DMC records) | 307 | Merge into neighbouring sound data regions |
| L-008 | b6 0x1B121-0x1B12E, 0x1B145-0x1B14C, 0x1B1BA-0x1B1C4, 0x1B867-0x1B87A | Data (pointer tail, boss images, title nametable) | 53 | Merge with neighbours |
| L-012 | b4 0x119F8-0x11A02, 0x11ECB-0x11ED9, 0x12D72-0x12D7B, 0x139F6-0x13A02 | Data (metasprite frames, ending nametable) | 49 | Merge with neighbours |
| L-010 | fixed 0x1D459-0x1D467, 0x1C717-0x1C724, 0x1F8DA-0x1F8E6 | Data (frame table tail, palettes, DMC sample) | 42 | Merge with neighbours |
| L-009 | fixed 0x1CEAA-0x1CEAD | Data (whip sound ids, Y=1..4) | 4 | Data, label WhipSwingSounds |
| L-004 | fixed 0x1C01D-0x1C024 | Code, Static, unreferenced (single-read joypad entry falling into $C015) | 8 | Static root $C00D |
| L-005 | fixed 0x1C101-0x1C10E | Code, Static, unreferenced delay loop (medium confidence) | 14 | Static root $C0F1, or keep unknown if review rejects |

Expected result if all accepted: 262,159 / 262,160 classified (only bank 5 $8244 left).
Then commentary must cover the new code (notes already describe each piece in 30-b4a,
50-b6a, 51-b6b, 20-b7a, 21-b7b) and replace the "unknown" notes.

## Deferred / rejected
- **bank 5 0x14254 ($8244, 1 B, $60):** unreachable RTS after `JMP $817C` before entry $8245;
  an unreferenced return opcode alone has no discriminating structure (code remnant vs. filler).
  Missing fact: any caller/branch to $8244. Kept unknown.
- **House interiors / item use (L-006):** contract known (UseKey $CF93: street, keys >= 2,
  door metatile $6B/$09, BuildingDoorYHi/XHi); not attempted because no unknown byte depends on
  it. Next step: set PlayerWorld* to a door block, give keys, use key item.
- **L-007 data semantics:** unchanged; documentation-depth only, not a classification blocker.
- **L-011:** superseded (split into L-001/L-002/L-003).

## Rejection review
Not a terminal handoff (ready proposals exist), so the full review is not required. The single
residual ($8244) is a 1-byte unreferenced RTS; the decisive missing fact is a reference.

## Toolkit
No new toolkit issues (TK-001..TK-003 unchanged; the sdis.py defect is a workspace tool, fixed
by the recipe above in the disassembly phase).

## Resume point
None. Next phase: disassembly (apply ready leads), then commentary, then redirect.
