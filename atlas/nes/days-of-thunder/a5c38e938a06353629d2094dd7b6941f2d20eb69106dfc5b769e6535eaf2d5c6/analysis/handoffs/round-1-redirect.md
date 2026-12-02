# Round 1 — redirect handoff (attempt r1-a1)

Status: **COMPLETE — proposals ready.** Recommendation: **run another disassembly + commentary cycle**
to apply the batch (not terminal; no terminal rejection review needed).

- Input checkpoint: **pass-001** (maps/current.json == pass-001; 99.25%, 2962 B unknown). No map,
  state, source, ROM or toolkit changes were made in this phase (research/lead records only).
- Attempt directory: [analysis/redirect/r1-a1/](../redirect/r1-a1/) — `proposal.json` (exact physical
  ranges, kind, role, basis), `observed_pit.json` (artificial pit-stop contexts), `bank_sample.json`,
  `bank_hits.json`, `tools/` (rd.py, check.py, verify_prop.py, refs.py, xref.py, carved.py,
  obs_cov.py, proposal.py, pit_stop.py, pit_crew.py, bank_sample.py, bank_hit.py, bank_stream.py).
- Leads: analysis/leads.json (pass entry "redirect r1-a1"); progress: analysis/progress.md.

## Scope
Started from the commentary handoff's structural questions (bank-7 handler table, bank-10 IRQ/attract
pointers, palette/DMC consumers) and L-001..L-007. Method: bank-aware recursive descent from
supported entries (handler table words, IRQ stage pointer, attract script words), consumer/index-domain
analysis for every data piece, plus one bounded artificial runtime test (pit stop with low speed) and
bounded bank-read sampling for L-004.

## Findings (proposed vs accepted: 0 accepted; proposed 2961 of 2962 unknown + 26 B corrections)

### Bank 7 (pit module, $A000, context [14,7,-,15]) — L-001 + L-008 (2517 B)
- Descent from the 13 `PitObjectHandlers` words ($B42E,$B43A,$B4AA,$B4FA,$B542,$B5E8,$B69A,$B6DA,
  $B752,$B7AD,$B80E,$B8A2,$B8C6) together with existing code starts: 0 overlaps, 0 unofficial opcodes;
  every proposed Code byte is tiled by instructions, no proposed Data byte is touched.
- Runtime (ARTIFICIAL): pit entry `PitStopLoop` drives through when `PlayerSpeed ($0201) >= $96`.
  Recipe: race_run.json, write $0222=1, write $0201=$80 every 5 frames while holding B (200 frames)
  -> car stops; crew then serviced the car with B/D-pad/A, Start left, race resumed (S-008 now visited).
  561 instruction starts observed in the gaps, **all inside proposed Code**; also observed starts at
  $B33A and $BB0E-$BB25 which are currently mapped Data (L-008).
- Code (2337 B): $ADC5-$ADEC, $B2FC-$B33A (incl. 2 B now Data), $B414-$B41D, $B42E-$B7DE, $B80E-$B911,
  $B913-$BAFD, $BB0E-$BB25 (24 B now Data), $BC8B-$BCCE, $BCE5-$BD6F, $BD80-$BEBD, $BFB8-$BFBC.
- Data (180 B), each with consumer: $A9EB-$AA2A pit palettes (2x32 B; FadeIn/Out at $A9EB+8*PitVariant,
  PitVariant = RaceParam*4, RaceParamTable values only 0/1 -> exact 64 B); $ADA5-$ADC4 16-word table
  and $ADED-$ADF4 4-word table (routine $ADC5, index domains A&1, PitVariant, Y=0..3);
  $B022-$B026 and $B809-$B80D 5-byte DMC descriptors (LDX/LDY + JSR PlayDmcSample $AB8A, reads Y=0..4);
  $B41E-$B42D (AND #$0F index); $BCCF-$BCE4 (two 11-B columns); $BD70-$BD7F (4x4 records);
  $BEBE-$BEC9 (three readers).
- $BFB8-$BFBC: `ORA #0/PHA/LDA #$47` falling into the shared write_mmc3 tail $BFBD; siblings $BFC5/$BFCD
  `JMP $BFBD` with the same stack contract; follows an RTI. Structural (Static) only, **no caller**
  (raw-word search of all PRG) — reachability unknown. Same for bank 10 $B81E.
- Boundary corrections (L-008): Data $B339(1)+$B33A(29) -> Code $B339-$B33A + table $B33B-$B356
  (index = state*2, state 1..14); Data $BB06(32) -> table $BB06-$BB0D (Y&7 at $BF04) + Code $BB0E-$BB25
  (JSR from $B8D7/$BA0D).
- Residual: **$B912 (1 B, lone $60 after RTS $B911)** — unreferenced; left unknown (L-009, blocked).

### Bank 10 ($A000) — L-002 (422 B, Static)
- Code: $ABC1-$ABDA (secret IRQ stage, installed by SecretNmiStage `#$C1`, ends JMP $B818),
  $B210-$B22E and $B2A0-$B2A3 and $B63B-$B65B (AttractScript steps), $B81E-$B822 (helper prolog, as $BFB8).
- Data: $ABDB-$ACFA 9x32-B secret-page palettes (ShowSecretPages: $ABDB+32*page, page 0..8, CPY #$09);
  $B1ED-$B20F AttractScript tail (RunAttractScript stops on hi byte 0 at $B20F).

### Small fragments — L-003 (22 B)
- 12:$A402-$A405 empty actor shape (DrawActor format rows,cols,(tile,attr)*: 1x1 tile $FF = skipped).
- 15:$F3A9-$F3BA generic data: after RTS $F3A8, 18 values 2..$0C, unofficial-opcode content, no
  operand/word reference anywhere in PRG. Meaning unresolved (no label beyond generic).

### Other leads
- L-004 (no byte change): during the Daytona race (race_run.json, A held) bank 8 is mapped at $A000 in 40%
  of samples (SceneryStepLatch<$49); SceneryBank takes 3/4/5/11/12; restricted read streams observed CPU
  reads from bank 3 (655 offsets), bank 5 (817) and bank 8 (12). Upgrade evidence/provenance of
  Bank03/05/08_Data; banks 0/1 consumer = PlayScenePcm (commentary). Bank 6: a bounded bank-6-restricted
  read stream from race_over.json (A every 100 frames) saw 0 reads before being stopped for cost (~1 fps);
  bank 6 stays static-consumer evidence (DrawCockpitScreens/MapScreenBank/TrackMapBank); recipe in L-004.
- L-005: with the new code, 7:$B7DF (BEQ $B7BE, also observed), 7:$BF37 (JSR $BAFA), 10:$B751 (JSR $B63F),
  10:$B82B (JSR $B771) gain entries. Still caller-less: 10:$AB70, 12:$A253, 14:$8016/$8056 (far-call
  $C000 siblings), 14:$806D, 14:$80FC.
- L-006 verified: $A851/$AA2B are bank 7 (RunPitStop only under PitStopMain); $B75A is bank 2
  (CallSoundDriver writes R7=2 just before). No byte change.

## Ready leads (next disassembly)
| ID | Expected bytes | Recipe |
|---|---|---|
| L-001 | 2337 Code + 180 Data (bank 7) | apply proposal.json rows lead=L-001; validate with tools/verify_prop.py + toolkit decode prg_banks [14,7,null,15]; upgrade starts in observed_pit.json to Observed (artificial scenario) |
| L-008 | 26 B Data->Code (no unknown change) | split $B339/$B33A and $BB06 regions as above |
| L-002 | 99 Code + 323 Data (bank 10) | apply proposal.json rows lead=L-002 (Static) |
| L-003 | 22 Data | 12:$A402-$A405, 15:$F3A9-$F3BA |
| L-004 | 0 (evidence upgrade) | cite bank_hits.json / bank_sample.json |
| L-005 | 0 | record new entries for 4 carved regions |
Expected after applying: 2961 B newly classified -> 1 B unknown ($B912), i.e. 99.9997%.

## Rejected / deferred avenues
- $B912: no reference, single RTS byte; code vs data genuinely ambiguous -> blocked (L-009). A disassembler
  may choose to leave it; no further method credible beyond finding a reference.
- Runtime confirmation of bank-10 attract steps/secret pages: deferred, static evidence (finite page
  domain, explicit terminator, installed IRQ pointer) suffices for structural claims; would only add
  reachability (attract needs long title idle; secret pages need the DAZE code).
- L-007 time trial / later tracks (S-010/S-011): no unknown bytes depend on them; trigger unknown.
- Commentary carry-over: labels for the new code (handler names, PitPalettes, SecretPagePalettes,
  DMC descriptors) belong to the next commentary pass; notes.txt untouched here.

## Toolkit
No new toolkit issues. Note: an interrupted client left a trace stream open in the daemon
(`trace.stream.stop` fixed it) — workflow hygiene, not a toolkit bug.

## Replay notes
- Daemon: `python3 tools/daemon.py &` then `tools/cli.py emulator.start '{}'` before importing snapshots.
- pit_crew.py imports scratch/r1a1/pit_stopped.json, which was exported (emulator.snapshot.export) after
  the stop phase of pit_stop.py (race_run.json + 40x[$0201=$80, hold B, 5 frames] + 120 idle frames) and
  then deleted for disk; regenerate it that way if a replay is needed. Scratch is clean; daemon stopped.
