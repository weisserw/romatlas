# Round 1 redirect handoff (attempt r1-a)

**Status:** complete (not interrupted, not terminal).  Ready leads: **L002, L007, L008**.
**Input checkpoint:** pass-001 (maps/pass-001.json, map sha256 7e4beed1...588a, verification ok,
byte-identical) plus the round-1 commentary source (commentary/source/game.asm sha256 328b7d8d...).
ROM classification is unchanged: 100.00% (524304 / 524304 bytes classified, 0 unknown).
Redirect changed only research and lead records.  The ROM, map, state, source and binary were not
touched.

**Research directory:** analysis/redirect/r1-a/
- experiments.json: every run with its start snapshot, RAM patches, inputs, frames and result.
- exp_*.json: coverage and contexts.
- snaps/: snapshots.
- shots/: screenshots.
- newcov_all.txt: Static code regions that received opcode fetches.
- ptrscan.py / ptrscan.txt: immediate-pointer scan.
- password.py: password codec.
- readtrace_horizon.json: horizon-art read trace.

Helper scripts: daemon.py, c.py, h.py, run_exp.py, newcov.py.

## Unknown complement ledger
There are no unknown bytes.  The residuals are soundness questions about classified bytes; they are
covered below.

## Questions investigated, methods and results

### 1. Classification soundness audit (static, with runtime checks)

**Data banks 0/2/4: role found.**  These banks hold the horizon art.
- How the bank is selected: UpdateHorizon (bank 3) sets CurBank8000 from byte 3 of an 8-byte record
  at 31:$EEE6 + HorizonView.  HorizonView comes from 3:$B71A and takes the values 0..$B8 in steps of 8.
  That gives 24 records, which exactly fill the existing 192-byte region $EEE6-$EFA5.
- Record layout: bytes 0-1 are the art pointer, byte 2 is the slope class, byte 3 is the bank
  (0, 2 or 4).
- Runtime evidence:
  - Contexts prg_banks [0|2|4,3,30,31] were seen while the bank-3 horizon routines ran.
  - A bounded Read trace shows CPU reads of bank 0 $8400.. and bank 2 $95A0.. on the frames where the
    horizon is rebuilt.
- The disassembly ledger said no selector existed; that statement was wrong.  The banks were
  correctly classified as Data, so only the role and label change.

**Bank 31 $FADB-$FAFF and $FF5B-$FFF0: no change.**
- $FADB-$FAFF is an 8-byte alternating $41/$0F pattern.
- $FF5B-$FFF0 is a $BE/$F0 pattern with isolated bit differences; the same pattern appears in the
  bank tails 17:$BF87 and 18:$9F75.
- No references, no plausible instruction stream and no conflicting code evidence.  Generic data
  remains sound.

**Bank 30 $C000-$C34F: Data confirmed, extents computed.**
- StartDmcSound's ROL sequence is deterministic.  It gives:
  - sample A at $C000, length $2D → 721 bytes, ending at $C2D0;
  - sample B at $C140, length $20 → 513 bytes, ending at $C340.  It overlaps sample A.
- $C341-$C34F is zero fill.
- These extents are proposed in L007.  They are computed, not runtime-verified.

**Bank 5 entries and the bank 18 $8000 table: the map agrees.**
- $A27E starts an Observed bank-5 region.
- $A37A and $A396 lie inside the Observed region $A36B-$A41D.
- Bank 18 $8000-$8011 is an Observed code region of six JMPs.  It matches the commentary's corrected
  vector table.

**Static-only code (L002).**
- 106 of the 382 Code/Static regions (5711 of 13951 bytes) were fetched as opcodes in the r1-a runs.
- 15 of the 29 confidence-0.75 roots were observed:
  - bank 3: $A292
  - bank 5: $A000, $A01D, $A059, $A183
  - bank 17: $B4AF, $B4EC, $B910, $BF27
  - bank 18: $8619, $8695, $8973, $89C1, $8A64, $9575
- Most of the other 14 now have structural support:
  - 1:$B317-$B3D2: the RTS table entries at $B3D5.
  - 5:$A0DD: 8 JSR sites in Cutscene_Rearm.
  - 17:$B62C: JSR from 18:$95EE.
  - 18:$93B2/$93B7/$93BC/$93C1: SetScreenContinuation targets chosen by GameMode at 17:$BBEE-$BC35.
- No caller was found for 17:$B462, 17:$BE6B or 30:$CB25.  Their existing static decode evidence
  stands.

**Static scan for data readers.**
- ptrscan found consumers and exact extents for several blocks whose notes say "no reader found":
  - 18:$8BF6 credits records
  - 18:$9F1D rank names, read by Debrief_Promotion with bank 18 at $8000
  - 17:$B586 password keys "Ray"/"White"
  - 17:$B86A/$B886/$B8A0/$B8B8 fixed-text records (9/7/5/3 bytes = 2X-1)
  - 17:$BE2F/$BE4D promoted/demoted text (2 x 30 bytes)
- These are listed in L007.

### 2. Commentary redirect questions
1. **Is bank 5 mapped when $A27E/$A396 run?**  Yes, observed.
   - $A27E ran with [22|24,5,30,31].
   - $A396 ran with [16,5,30,31].
2. **Does `jsr $800F` at $E2C5 run with bank 24 mapped?**  No.
   - On the mission-over path, the FrameSyncFlag wait loop at $E2BF ran 7510 times with bank 24
     mapped.
   - The sortie-over branch of FlightNmi_Frame then mapped bank 18.
   - $E2C5 and $800F then executed with [18,5,30,31].
   - The bank 24 → $800F hazard does not occur on this path.
3. **Do the decoy and gun readings hold?**  Both confirmed.
   - A is the gun: GunAmmo $19 went 235 → 233.
   - Start is the decoy, released after a hold of at least ~8 frames: DecoyStock $47 went 24 → 23 and
     both timers $77/$78 were set to 112.
   - The "pause" milestone was really this decoy button.
4. **Naming correction.**  The routine named "PromotionScreen" (18:$89C1) is the pilot-code display.
   - It calls BuildPassword and PasswordToText.
   - It shows "YOUR PILOT CODE / WRITE IT DOWN".
   - The promotion text is shown by Debrief_Promotion.
   - Listed in L008.

### 3. Broad progression (all artificial, RAM-patched; see analysis/scenarios.json)
Shortcut contract (L001 is now verified):
- **Landing:** set Heading $21 = 0 and PlayerZ high $29 = base Z + 3.  The base position is
  TargetCoords+6/7.  Use a low altitude ($1A = $0190).
- **Mission success:** set TargetCoords primary $06E0/$06E1 = 0.
- **Promotion:** set Score $0170 above the 17:$B3B9 thresholds before the debrief.
- **Later missions:** set PilotRank $0115 >= MissionId $0111 at mission select.
- **Passwords:** password.py encodes them.  It reproduces the game's own code 1A0D3765113B155D
  exactly.

Reached:
- Carrier landing with refit and a new take-off.
- Carrier landing that ends the mission, followed by the deck scene and the debrief LANDING SCORE.
- Land-runway landing (mission 2), which runs Cutscene_ClimbStep $A000.
- Sortie score, then promotion ("YOU ARE PROMOTED TO MAJOR"), then the medal ceremony.
- Pilot code, then HIGH SCORE OF THE DAY with the staff credits, then the rank screen.
- Saved-pilot password entry: code 200D141B11441545 gives GENERAL, skill 3.
- Briefings and flights for bonus missions 6-11.
- Success in the final mission 11, followed by all medals and the "ACE" rank screen.

**No separate ending exists.** After mission 11 the game returns to mission select.  A static check of
the MissionId comparisons in the post-sortie flow shows no ending branch.  The terminal content is the
credits roll on the high-score screen.

## Proposed classification corrections
- **Byte kinds:** none.  Code and Data stay as they are; no unknown bytes are created or removed.
- **Provenance and evidence (L002):** the listed Static code regions now have observed opcode fetches
  in artificial scenarios.
  - Recipe: replay the experiments.json runs in the toolkit session (traced runs of 120-1500 frames,
    about 0.4 s per frame).
  - Merge the analysis.contexts results.
  - Record "artificial RAM-patched scenario" in the evidence.
  - Add the static-caller facts for the remaining roots.
- **Data labels/roles (L007):** exact physical ranges are in analysis/leads.json L007.  Where wanted,
  split three regions at the given boundaries:
  - 155437+227: rank pointer table / names / residue / fill
  - 144790+8: key A / key B
  - 147007+60: promoted / demoted text
  Kind stays Data with Static provenance.
- **Commentary (L008):** fix the PilotCode screen name, the screen-7 layout note, the InfoScreen
  callers, the resolved banking uncertainties, the decoy/gun readings, and the "no ending" fact.

**Do these justify another disassembly round?**  Yes, a small one: map label/evidence/provenance
updates plus commentary note fixes.  There is no byte gain, because classification is already 100%.

## Deferred avenues and reasons
- **L004 (bank 14 / PCM tails).**  No new evidence: only one $4011 writer is known, and banks 6/14 are
  already tied to SelectEnemyChr.  A Read trace while bank 14 is mapped would only refine semantics of
  bytes already classified as Data.
- **L005 (sound data).**  The stream format was documented by commentary, and the DMC extents were
  computed in this pass.  What remains is semantic.
- **L003, other generic banks (6, 14, 15, 19-25; bank 16 map tables).**  Their consumers are known
  from commentary notes.  Exact record extents would be semantic refinement with no classification
  impact.  Not pursued, because the prospect of changing classification is low.
- **17:$B462, 17:$BE6B, 30:$CB25.**  A search of the whole PRG for JSR/JMP words and immediate
  pointer pairs found no caller.  Their structural decode evidence stands.  No further method is
  available short of an arbitrary state sweep.
- **Two-player alternation and the true pause screen.**  Not retried.  They are reachable via options
  GameMode 2/3/6.  These are representative mechanics only, with low structural value.
- **Not covered in this pass (bounded effort):** a Read trace of horizon bank 4, and a runtime check
  of the DMC extents.  Both have cheap recipes: a horizon roll of about $C0, and a trace of $4012/$4013
  writes after sound command $1A or $0C.

## Toolkit
New issue TK-004: NES `emulator.framebuffer` is empty right after a snapshot import, and the protocol
doc gives the Game Boy 160x144 size.  See analysis/toolkit-issues.md.  TK-001 (lowercase `buttons`
array) and TK-003 (slow tracing) were seen again and are unchanged.  The live server started in this
pass has been stopped.
