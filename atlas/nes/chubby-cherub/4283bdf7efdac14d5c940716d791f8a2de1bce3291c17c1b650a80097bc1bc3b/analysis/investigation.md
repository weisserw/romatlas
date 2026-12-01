# Investigation ledger

## Round 1 disassembly (2026-11-26 start, resumed 2026-11-29) -> checkpoint pass-001

Method: static traversal (analysis.discover_context, NROM prg_banks [0,1,2,3]) from RESET $8000,
NMI $82B7 (IRQ $8331 decodes as RTI path), bounded jump tables ($9703, $B2ED, $B653, $B7A5, $D744,
$B000) and observed indirect-jump edges, merged with observed fetches from scenarios SC-01..SC-08
(analysis/scenarios.json). Closure script: scratch/closure.py (constant-flag branches treated as
unconditional - audit is lead L-005). Region builders: scratch/build.py (code),
scratch/build_data.py (data gaps), scratch/ann_afe3.py ($AFE3 refinement).

Classified (internal store analysis/state.json, 360 regions): Code 15837 (Observed 9687, Static 6150),
Data 16164, Padding 783, Image 8192; Unknown 0.

### Data-region review performed this round
- $DBEB-$FCEA ScreenPageData: 33 x 256-byte pages; pointer table $BB79 lists $DBEB..$FBEB step $100,
  consumer $9115/$911C. Kept.
- $FCEB-$FFF9: verified all 783 bytes are $FF (Padding). $FFFA vectors $82B7/$8000/$8331.
- $B8BD-$C818 (3932 B), $A1C7-$A63C (1142 B), $CA07-$CF08 (MusicStreamData, 1282 B), $889A (256 B),
  $AF2F-$AFE2 (palettes + tile strings): hex inspection shows tile-id groups, 4-byte record rows,
  pointer lists and zero runs; no instruction starts reach them; no conflicting code evidence.
  Generic data accepted; semantics -> L-003, L-004.
- Static-only fragments $982A, $9899, $C9B9, $CF1D: re-disassembled; coherent and consistent with
  adjacent established code; kept as Static code (L-002).
- $AFE3-$B0C6 group (applied in-session before interruption but missing from the old state.json):
  reviewed (jsr $AFE9 dispatcher on $07 with cmp #$06 clamp, table $B000) and saved. No caller (L-001).
- $833A-$8341 upgraded Static -> Observed (artificial time-out scenario SC-07 only).

### Lead outcomes this round
| Lead | Status | Result |
|---|---|---|
| L-001..L-006 | open (produced) | see analysis/leads.json |

Remaining unknowns: none by byte count. Remaining uncertainty: reachability of 6150 bytes of
static-only code; constant-branch boundary audit (L-005); data semantics (L-003, L-004).

## Round 2 - disassembly pass (checkpoint pass-002)

Input pass-001 (map sha256 cb1f7eef…3dc). Server session: live daemon scratch/rpcd.py
(/tmp/ra4283.sock); map.load analysis/state.json (360 regions, identical to pass-001).

### L-007 applied (provenance only)
- Re-checked: all 1781 redirect starts present in the live serve coverage (analysis.coverage)
  and on the linear-decode boundaries of their Static Code regions; each region's decode ends
  exactly at its end. Script analysis/disasm-r2/apply_l007.py; pieces in l007_pieces.json.
- 3658 bytes Static -> Observed; 27 partially observed regions split at instruction boundaries
  (unexecuted remainders stay Static with original evidence + split note). Evidence names the
  experiments; natural unpatched attract demo (E2/E2b) vs artificial/patched (E1/E3/E4b/E4c/E5/E6),
  attribution from the cumulative e*_new.json sets in run (mtime) order (a start first seen in
  an artificial run but also executed later by the demo is conservatively called artificial).
- Byte-kind map identical to pass-001 (verified per byte) -> no kind/boundary change.

### L-002 correction recorded
$982A-$983E (Static, unreferenced) / $983F-$986D (Observed, live); $C9B9-$C9D2 (Static,
unreferenced) / $C9D3-$C9F9 (Observed, called); notes on $9899-$98B2 and $CF1D-$CF20.

### R2-E7/E7b last-page goal boxes (redirect deferred avenue, SC-15 -> SC-17)
- Missing fact resolved statically: ItemTouchesPlayer compares PlayerX/PlayerY with the item's
  OAM sprite (OamBuffer+4+ITEM_OAM): |PlayerY+12-(OAMY+4)|<4 and |PlayerX+8-(OAMX+4)|<8; round-1
  E6c failed because it placed the player at Items X/Y.
- Artificial run from r1_s0p11: slot 10 -> LastPageItemIndex 0 (erase only); slot 14 (index 4 =
  $0603) -> goal, EventFlags $10 then $50; slot 13/12 -> $AA02/$A9FF object-spawn paths.
  125 new starts; 232 Static code bytes -> Observed ($885C-$8873, $8ED3-$8EDB, $976D-$977A,
  $A97B-$A99B, $A99D-$AA34). Remainders $977B-$9788, $AA35-$AA4C stay Static.
- $AA01 skip byte: $AC (ldy $18A2) executed after $A9FF; its operands are the executed entry
  $AA02 ldx #$18. A Data split (split_aa01.py) was tried in-session and reverted (fix_aa01.py)
  in favour of the pass-001 convention for $8613/$861E (linear decode, mid-instruction entry).
  1-byte Code region is rejected by the toolkit (TK-004).
- Global check after edits: of 6608 observed ROM starts (live coverage + pre-redirect set),
  only $8614, $861F, $AA02 are off linear-decode boundaries (all skip-byte entries); 0 observed
  starts inside Static code.

### Lead outcomes
| Lead | Status | Result |
|---|---|---|
| L-007 | verified (consumed) | applied, 3658 B -> Observed, no kind/boundary change |
| L-002 | resolved (evidence updated) | scope correction in region evidence + splits |
| L-009 | produced (ready) | commentary refresh vs pass-002 + last-page box semantics |
| L-008 | ready (unchanged) | commentary corrections from redirect |
| L-003/L-004 | open/deferred | data semantics only |

Remaining Static code 2260 bytes (ordinary-gameplay branches not exercised, orphans of L-001/L-002).
Classification does not depend on executing them.

## Round 3 - disassembly pass (checkpoint pass-003)

Input pass-002 (map sha256 93eae6b1…34c3). Live daemon scratch/rpcd.py (/tmp/ra4283.sock);
map.load analysis/state.json (433 regions, identical to pass-002).

### L-010 applied (provenance only)
- Re-checked: all 619 r2-a1 starts (static_observed_r2.json) are present in the live serve
  coverage (5223 starts, unchanged since r2-a1), all with natural hit count 0, and lie on the
  linear-decode boundaries of their pass-002 Static Code regions (check_bounds.py: 0 off-boundary).
- 1300 bytes Static -> Observed in 58 runs; 49 existing regions edited, 23 new regions created by
  splitting partially observed regions at instruction boundaries; unexecuted remainders keep their
  Static evidence plus a split note. Evidence wording: "observed in round-2 redirect r2-a1
  artificial scenarios ... natural reachability not claimed", experiment group attributed via
  static_observed_after_e2.json (E1/E2 vs E4/E5/E6). Script analysis/disasm-r3/apply_l010.py,
  pieces analysis/disasm-r3/l010_pieces.json.
- Verification: byte-kind map identical to pass-002 (only provenance of exactly the 1300 run bytes
  changed); pass-002 region starts are a subset of pass-003 starts; 14 labels unchanged.

### Not pursued this pass
- Residual 960 Static code bytes (ledger in analysis/handoffs/round-002-redirect.md): orphans and
  never-produced-value gates cannot be observed naturally; group-3 branch arms remain deferred as
  provenance-only polishing (recipe: patch the named RAM precondition from scratch/s1start.snap,
  trace <=120 frames). No classification depends on them; gameplay not rerun.

| Lead | Status | Result |
|---|---|---|
| L-010 | verified (consumed) | 1300 B Static->Observed (artificial), no kind/boundary change |
| L-011 | ready (unchanged) | commentary edits for next phase |
