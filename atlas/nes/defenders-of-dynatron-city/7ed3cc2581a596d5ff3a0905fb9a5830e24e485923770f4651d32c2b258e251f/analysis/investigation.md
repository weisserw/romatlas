# Investigation ledger

## Round 1 disassembly (checkpoint pass-001)

Game: Defenders of Dynatron City (title/credits on screen: JVC / Lucasfilm Games 1991), NES MMC3,
128K PRG (16 x 8K banks), 128K CHR-ROM. Reset stub $FFF2 (bank 15) writes $80 to $8000
(PRG mode 0, so $C000=bank 14 and $E000=bank 15 are fixed) then JMP $CFC9. NMI $C08E, IRQ $FE80.
Every observed context had banks 14/15 at $C000/$E000; even banks (8,10,12, also 4) appear at
$8000 and odd banks (3,5,9,11,13) at $A000.

### Methods and evidence (scripts preserved in analysis/tools/)
1. Header (16 B, Data) and CHR-ROM (0x20010-0x4000F, 131072 B, Image): iNES structure; CHR-ROM is on
   the PPU bus only (PPU-origin reads in traces resolve to rom space). Vectors $FFFA-$FFFF (Data, 6 B).
2. Observed code (10953 B): opcode fetches from four traced segments (traces/obs-seg01..04-*.json:
   coverage, contextual roots, edges). Regions carry the bank of the executing slot plus fixed 14/15;
   the other switchable slot is left null (minimal context).
3. Static code (14574 B): analysis/tools/walk2.py continues from observed instructions through
   branches, JMP abs, JSR targets and JSR return sites (only when the callee's straight-line prefix
   has no PLA/TSX), through stores below $8000; stores that could reach the mapper clear the other
   switchable slot. Rejected: unofficial opcodes, BRK, operands crossing slots, overlap with any other
   instruction, data barriers; badness propagates backward through static edges (220 nodes rejected).
   Branch directions made impossible by an immediately preceding CLC/SEC/CLV/LDx #imm are not followed.
   Reason for custom walker: toolkit discovery stops at every JSR/indexed store (TK-002).
4. Dispatch tables (labeled Data) and their targets as Static code roots:
   - B9_DispatchLo/Hi $AD47/$AD57 (bank 9), 16 entries: idx=$0600,y&$1F, cmp #$10 bcs -> bounded; JSR $AD67 = JMP ($005E).
   - B13_ObjDispatchLo/Hi $E681/$E6A1 (bank 15), 32 entries: idx & $1F; dispatcher bank 13 $A225 (observed, context 12/13/14/15).
   - B10_DispatchLo/Hi $842A/$8446 (bank 10), 28 entries: cpy #$1C bcs; dispatcher $81F1 observed (10/11/14/15).
   - ScriptCmdLo/Hi $E809/$E86B (bank 15), 98 entries: index is a script byte (unbounded); extent = lo-to-hi
     adjacency inference; dispatcher $CF73 observed only with 12/13/14/15 (14316 hits). Zero entries unused.
   Targets rejected by walker (left unknown): B13_ObjDispatchLo[11]=$A5CF, ScriptCmdLo[87]=$A046 (overlap; maybe BIT-skip).
5. Generic data (92207 B, 429 blocks before table splits): analysis/tools/noncode.py. A gap byte is
   "possibly code" if some linear decode chain covering it reaches RTS/RTI/JMP after >=3 official
   instructions, a branch after >=5, or known code. Maximal runs >=16 B not possibly-code are Data.
   Calibration: the test flags 0 of 10934 observed code bytes. No classified JSR/JMP/branch target lands
   in a flagged block. Absolute data operands from code into the block are listed in each region's evidence.
   Meaning/format of most blocks not established (generic data). Revisit if later code evidence conflicts.

### Pointer-table scan (for lead L-004)
lo/hi load pairs found in code: bank 5 $BB80-$BBC1 (tables $BBCC..$BE68), $BE72 ($BE92/$BED8);
bank 9 $A36A/$A5BF/$B201/$B4B2/$B611 (word tables -> $D9); bank 10 $805C/$807F ($84F8/$84CE), $81F8 ($8492/$84AE);
bank 11 $BBDC ($BE00); bank 12 $8E89/$9200 ($D64F/$D695), $9090 ($EA5B/$EA69), $941E ($EA83/$EA8D);
bank 13 $AF95/$B37B ($EC19/$EC26), $B920 ($EA5B/$EA69); bank 14 $C6E1 ($B9D3/$B9DD), $CF16 ($D7B1/$D7B9),
$D015 ($D5F9/$D601); bank 15 $FD37 ($FDA4). Most feed (zp),y data reads; not used as code evidence.

### Remaining unknown (13354 B) - per bank
| bank | code | data | unknown |
|---|---|---|---|
| 0 | 0 | 7599 | 593 |
| 1 | 0 | 7398 | 794 |
| 2 | 0 | 7604 | 588 |
| 3 | 475 | 7190 | 527 |
| 4 | 0 | 7889 | 303 |
| 5 | 110 | 7719 | 363 |
| 6 | 0 | 7785 | 407 |
| 7 | 0 | 7494 | 698 |
| 8 | 2457 | 2211 | 3524 |
| 9 | 3360 | 3462 | 1370 |
| 10 | 912 | 6875 | 405 |
| 11 | 594 | 6884 | 714 |
| 12 | 5044 | 2392 | 756 |
| 13 | 6196 | 1413 | 583 |
| 14 | 4580 | 2768 | 844 |
| 15 | 1799 | 5508 | 885 |
Header 16/16 and CHR 131072/131072 classified.
Largest code-like gaps: bank 8 $840B (1220), $9A88 (1042), $9724 (535), $8B4A (301); bank 1 $9E10 region (400, code-like
bytes in a data bank - unresolved); bank 9 $8D6A-area residue. Unknown bytes in data banks are short plausible-chain residue.

### Lead outcomes
No input leads (fresh workspace). Produced L-001..L-007 (analysis/leads.json).

## Round 2 disassembly (checkpoint pass-002)

Input pass-001 (94.91%, 13354 unknown). Output pass-002: **ROM classification: 99.37% (260508 / 262160 bytes classified; 1652 bytes unknown).**
Kinds: Image 131072, Data 97732, Code 31704 (Observed 13428 / Static 18276). Verify: generated/pass-002 byte_identical=true
(analysis/pass-002-verification.json, map sha256 fa857cc2...fb66).

### Methods (scripts in analysis/tools/, evidence in analysis/round2/)
1. Redirect coverage merge (L-008/L-010..L-012): pass2.py loads round-1 traces + analysis/redirect/r1-redirect-a/evidence/cov-*.json
   + analysis/round2/evidence/cov-*.json (instruction starts with recorded cpu_context; artificial RAM-patched scenarios:
   execution observed, natural reachability not claimed) and walks statically (walk2.py). Only instructions lying entirely in
   unclassified bytes are annotated; existing regions untouched.
2. Walker refinements (all recorded in pass2.py / walk2.py): (a) bank-pair contract - every observed fetch from a switchable slot
   ran with its pair bank in the other slot (0/1, 2/3, 4/5, 8/9, 10/11, 12/13; per-bank context counts printed by the check in
   this pass), so for code running in a switchable slot the partner bank is restored after JSR returns/mapper-risky stores
   (static mapper writes in these banks select CHR registers R2-R5/$84, not PRG); (b) BIT-skip idiom ($2C/$24 whose operand
   holds a complete hidden instruction ending at the same address) is not an overlap conflict - the outer instruction is emitted;
   (c) a callee blocks its return site only if its straight-line prefix pulls below its own pushes or uses TSX (balanced
   PHA..PLA random helper $C857 unlocked $C86F-$C8BF); (d) lead seeds with explicit contracts (L-011/L-013/L-015/L-016).
3. L-009 bank-boundary instruction: region 73685..73786 (Observed, view $9FC5, context [8,9,14,15]) contains LDA $0123 whose
   bytes are $9FFF (bank 8) + $A000-$A001 (bank 9). Generator emits it in the single IMAGE segment; verify byte-identical
   (scratch test then pass-002). No toolkit issue. Round-1 noncode test bug (decode chains discarded at bank end) fixed in
   noncode2.py; rerun on remaining gaps found no further non-code runs.
4. Manual lead annotations (manual2.py): L-013 data $C48B (HeroMaxHealth, 6 heroes), $E9D8; L-014 bank-5 per-level table
   interiors (70-entry stride from LevelInfoTable) and AnimEndVectorHi; L-015 B1_DirTable $BEBD (11 entries: index = $DE in
   {0,4,8} | {0,1,2}) and B1_AnimTable $BF1C (6 entries), code $BEC8-$BF1B with recorded anomaly (branches $BF00/$BF0C/$BF10
   target the $BF1C table - unexecutable as code; latent original bug or impossible $070B values); L-016 B11_SpriteScreenRecs
   $BAEE (168 B = 56 x 3, cpx #$A8 bound; replaced overlapping generic data), $AE53 data. ScriptCmdLo/Hi evidence now carries the
   independent 98-entry extent proof.
5. Generic data, island test (island2.py, 115+10 blocks, 2703 B incl. second iteration): unknown gap flanked by Data, no classified
   control-flow target inside (switchable targets resolved to caller bank/pair; fixed-bank calls into $8000-$BFFF counted against
   every bank unless the address is a code start elsewhere), no embedded JSR/JMP to known fixed-bank code, and either 4-gram
   continuity with same-bank Data (len>=16 & cover>=0.4 or len>=8 & cover>=0.6; calibration 0/12189 16-byte and 10/13920 8-byte
   code windows) or repetition/alphabet/monotonic pattern (len>=12). All flagged blocks were listed and inspected
   (attribute tables $55/$50 in bank 15 $ED3C-$F5BD, metasprite records, text-like data). Iteration stopped after 2 rounds to avoid
   self-reinforcement.
6. Consumer check (dref2.py, 511 B): gaps read by classified code as abs/abs,x/abs,y tables (base in or just before the gap), no
   control-flow target; mixed gap bank 12 $8D2B left unknown; leading bytes before referenced bases trimmed ($E7F9, $D042, $F869).
7. Pure data banks 0/2/4/6/7 (1382 B) and data-only zones of banks 1 ($A000-$BE0F), 3 ($A000-$BCBA), 5 ($A000-$BB7F) (716 B):
   residual islands with no Code in the bank/zone, no instruction fetch in any of ~25 traced scenarios, no resolved entry, flanked
   by Data -> generic data (confidence 0.7). Samples inspected: record streams, ASCII source-like text in bank 7 ("nop\r\n\t...").
8. Consistency checks after all edits: 0 observed instruction starts in Data or Unknown; only classified control-flow targets landing
   in Data are the 3 documented L-015 anomaly branches.

### Per-bank after pass-002 (code / data / unknown)
| bank | code | data | unknown |
|---|---|---|---|
| 0 | 0 | 8181 | 11 |
| 1 | 444 | 7740 | 8 |
| 2 | 0 | 8192 | 0 |
| 3 | 475 | 7667 | 50 |
| 4 | 0 | 8174 | 18 |
| 5 | 110 | 8028 | 54 |
| 6 | 0 | 8192 | 0 |
| 7 | 0 | 8192 | 0 |
| 8 | 5712 | 2441 | 39 |
| 9 | 4200 | 3689 | 303 |
| 10 | 912 | 7093 | 187 |
| 11 | 821 | 7234 | 137 |
| 12 | 5581 | 2435 | 176 |
| 13 | 6536 | 1448 | 208 |
| 14 | 5078 | 2861 | 253 |
| 15 | 1835 | 6149 | 208 |
Header 16/16, CHR 131072/131072. Residual runs: analysis/round2/unknown-runs-pass002.txt (126 runs).

### Gameplay (scenarios.json S18-S24)
Seven traced artificial scenarios (pages $82/$87, levels $3D, $45, $07 roster, $25, blimp attempt) executed 0 new unknown bytes:
gameplay easy gains exhausted at this map. Blimp fight/bosses still not reached (S24 attempted; camera did not reach 0).

### Lead outcomes
L-008..L-016 verified; L-002 superseded; L-003, L-007 verified-partial; new L-017 (unreferenced code-like routines), L-018 (residue).

## Round 3 disassembly (checkpoint pass-003)
Input pass-002 (1652 unknown). Consumed ready leads L-017, L-019..L-023 from analysis/handoffs/round2-redirect.md using the
redirect evidence (analysis/redirect/r2-redirect-a/: strict-candidates.json, triage-gaps.json, unknown-dispositions.json,
cov-T3/T4/T5). Scripts: analysis/round3/apply3.py (annotations; log apply3-log.json), upgrade3.py (provenance; log
upgrade3-log.json), ctx.py (review aid). No new gameplay (reason in scenarios.json R3-no-new-gameplay).

### Decisions
- L-019: region 72788..72834 split (generic 8 B / Mode1ColorCycle 8 B by index domain / Code Static $9C54-$9C71 30 B).
- L-020: MapLevelList 20 entries (73883..73903); bank 12 $8D2B/$8D2F two 4-entry tables.
- L-021: $8009, $8026-$802F (bank 10, ctx from $CE42 = LDX #$0A/JSR $C34F), $CE77-$CE81: Code Static.
- L-022: $C26F, $C926, $C93D continuations Code Observed (artificial S25/S26). Provenance upgrade: 28 Static regions
  (912 B) fully fetched in cov-T3..T5 -> Observed; 33 partially covered regions kept Static (not split).
- L-017: 21/26 ranges (428 B) Code Static on the strict contract check; reachability unresolved (not "dead").
  Kept unknown (7 B): $98FC/$CA64/$D042 lone RTS after JMP, $B81E `a9 f4` stub, $E7F9 `18 60` - decode-only evidence,
  no reference/consumer; data vs code materially ambiguous.
- L-023: 95 ranges (1155 B) generic Data after per-range review (record continuity, e.g. bank 9 5-byte `lo hi vlo vhi len`
  records ending `.. 00`; monotonic sequences e.g. b15 $E5DD continues 3d 63 -> 91 c3; uniform runs; BRK/end-of-bank
  $BFF8). JSR refs inside gaps ($8173 from $D423, $BE70 from $D001) resolve to banks 8 and 5, not the gap banks.
  $C8C0 table extended to 17 entries (consumer X <= $10). Kept unknown: $C8D1 `18` (outside the table domain, could be CLC
  before JSR-target $C8D2) and $E764-$E765 `b6 15` (could be LDX $15,Y before JSR-target $E766, which reads X).
- L-004/L-006 superseded (no unknown bytes depend on them; semantic value only).
- Check: 0 observed instruction starts (traces/obs-*, all redirect/round2 cov files: 69424+14771 entries) outside Code.

### Per-bank after pass-003 (code / data / unknown)
| bank | code | data | unknown |
|---|---|---|---|
| 0 | 0 | 8192 | 0 |
| 1 | 452 | 7740 | 0 |
| 2 | 0 | 8192 | 0 |
| 3 | 475 | 7717 | 0 |
| 4 | 0 | 8192 | 0 |
| 5 | 164 | 8028 | 0 |
| 6 | 0 | 8192 | 0 |
| 7 | 0 | 8192 | 0 |
| 8 | 5757 | 2435 | 0 |
| 9 | 4257 | 3935 | 0 |
| 10 | 925 | 7267 | 0 |
| 11 | 821 | 7371 | 0 |
| 12 | 5655 | 2536 | 1 |
| 13 | 6649 | 1541 | 2 |
| 14 | 5193 | 2996 | 3 |
| 15 | 1861 | 6327 | 4 |
Header 16/16, CHR 131072/131072. Code 32209 (Observed 14363 / Static 17846), Data 98869, Image 131072.

### Residual unknown (10 B, 7 runs)
104716 b12 $98FC `60`; 112686-112687 b13 $B81E `a9 f4`; 116961 b14 $C8D1 `18`; 117364 b14 $CA64 `60`;
118866 b14 $D042 `60`; 124788-124789 b15 $E764 `b6 15`; 124937-124938 b15 $E7F9 `18 60`.
Missing fact for each: a reference/entry, consumer read or execution that decides code vs data.

## Round 4 disassembly (checkpoint pass-004)
Input pass-003 (10 unknown). Consumed ready leads L-024, L-025 (analysis/handoffs/round3-redirect.md, evidence in
analysis/redirect/r3-redirect-a/evidence/). Script analysis/round4/apply4.py (asserts primary bytes before editing; log
apply4.log; pre-edit state copy analysis/round4/state.before.json). No gameplay (scenarios.json R4-gameplay-status).

### Decisions
- L-024 verified: input bytes $C8AA `a9 11 d0 0b` (LDA #$11 / BNE $C8B9, always taken) and $C8B9 `aa bd c0 c8`
  (TAX / LDA $C8C0,X) inside classified Code Static; second index path gives X=$11. Region $C8C0-$C8D0 (17 B) replaced
  by Data Static 116944..116962 = $C8C0-$C8D1, 18 entries (index domain 0..$11). Round-3 premise (single path, X<=$10)
  corrected. CLC-prefix reading of $C8D1 has no reference.
- L-025 verified: record 1 ($E5F2-$E665) ends `e8 15`, record 2 ($E6F2-$E765) ends `b6 15` at the same +$72/+$73
  offsets (stride $100; 23 shared marker bytes). Region $E754-$E763 (16 B) replaced by generic Data Static
  124772..124790 = $E754-$E765. LDX $15,Y prefix reading rejected ($B6 absent from classified code, zp $15 never
  indexed, $E766 takes X from caller). Record format/consumer still unresolved.
- L-026 (7 B) not reattempted: blocked with accepted rejection review, no new evidence.

### Per-bank after pass-004 (code / data / unknown)
Unchanged from pass-003 except bank 14: 5193 / 2997 / 2 and bank 15: 1861 / 6329 / 2.
Banks 12: 5655/2536/1, 13: 6649/1541/2; banks 0-11 have 0 unknown. Header 16/16, CHR 131072/131072.
Totals: Code 32209, Data 98872, Image 131072; classified 262153 / 262160; unknown 7.

### Residual unknown (7 B, 5 runs; all L-026, blocked)
104716 b12 $98FC `60`; 112686-112687 b13 $B81E `a9 f4`; 117364 b14 $CA64 `60`; 118866 b14 $D042 `60`;
124937-124938 b15 $E7F9 `18 60`. Missing fact: a reference/entry, consumer read or execution deciding code vs data.

## F1 user-directed residual fallback (checkpoint pass-005)
On explicit user batch authorization (2026-12-02), the 7 B residual complement (all L-026) was annotated as generic
Data with provenance Manual, confidence 1, no label: 104716 b12 $98FC (id 3454); 112686-112687 b13 $B81E-$B81F
(3455); 117364 b14 $CA64 (3456); 118866 b14 $D042 (3457); 124937-124938 b15 $E7F9-$E7FA (3458).
This is NOT evidence-backed: the code-vs-data ambiguity in the L-026 rejection review
(analysis/handoffs/round3-redirect.md) is unresolved and the bytes' meaning is unknown.
Totals: Code 32209, Data 98879 (7 Manual fallback), Image 131072; unknown 0. Evidence-classified 262153 / 262160.
pass-005 verification ok=true, byte_identical=true, map sha256 253b9938f6ac04f4ee006c2e56f874600169591c13181227720c848c59795f2f.
Details: analysis/handoffs/final-fallback.md. Commentary must be re-prepared from pass-005.
