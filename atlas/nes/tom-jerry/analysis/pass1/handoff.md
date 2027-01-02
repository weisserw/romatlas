## Round 1 · pass-001 · incomplete

ROM classification: 100.00% (262151 / 262160 bytes classified; 9 bytes unknown).

23,882 Code, 238,269 other classified. All 1,050 entries have structural
evidence, 105 have labels. Commentary review pending. Of 6,288 distinct
physical ROM fetch starts, 5,680 occurred before any RAM or PC edits on their
respective routes. The union spans 13,054 opcode and operand bytes. 12,404
bytes carry Observed map provenance. Post-map spider captures add starts
inside already classified code and leave the static claims intact. Counts
use analysis/state.json and pass1/results.py. No inherited leads or failed
lead retries. No compatibility claim.

Baseline and pass-001 each validated, generated and rebuilt byte-identically.
See [baseline](baseline-verification.json), [pass-001](pass-001-verification.json),
[map](../maps/pass-001.json), [source](../generated/pass-001/game.asm).
ROM SHA-256 9557237573db52cf71aa871d39fc01b6144bac1e283f0c9f132dcf4da1eaf610.
Internal and exported map SHA-256 e858ecde40d836fac67b35b6fde8ec0b13bc091ac4396fc0d46005e87b4dae4d.
One missing feature, overlapping instruction views, [NES-01](toolkit-issues.md).

### Evidence and routes

- [Scenarios](scenarios.json), [gameplay](gameplay.md), pass1/frames,
  pass1/ready.snap, pass1/rpc.py and play.py retain the recipes and key scene
  evidence. Summary plus contextual fetch starts saved per scenario. No
  aggregate drops or budget stops in those samples. Zero detail capacity
  intentionally drops individual events. An earlier exploratory 160-frame
  traced request reached a 10 s timeout after 38 frames. Reset with shorter
  trace windows for all retained runs. The first neutral replay exposed a
  parameter mismatch, corrected with buttons arrays. Startup through pause,
  projectile and jump inputs and spider room were ordinary controller routes.
  Later environments and cheese room use $04A7 patches before $EEE0. Tom
  appears in the attic. The $C5A2 shortcut shows ending and design credits.
  Independently, changing coordinates in the final room took the real exit
  check at $C17B with computed tile ($1F,$0B) and reached the victory screen.
  Repeated web play added only 40 starts on last sample and none outside known
  code. No natural ending or unobserved mechanics claimed.
- Reset vector $E034 in [0,1,14,15] gave 18 initial static discovery candidates
  before mapper store $E059. RAM $07FA/$07FD are JMP slots set at $E0AE,
  not physical ROM. Fixed banks 14/15 remain in place under low-mode MMC3
  writes. $FF82 maps 0/1 for audio. $FC6A saves R7, reads an inline word,
  maps bank 2 via $FCBF and calls through $19. $E1EA also maps 2 for NMI.
  pass1/flow.py checks fetch address identity. pass1/build.py extends the
  accepted starts with branches, calls, vetted stack and pointer handlers.
  pass1/annotate.py records intervals, contexts and role evidence. These
  construction scripts are historical, not for reapplying to a loaded map.
- $F174 walks inline tile text until $80 and adjusts the continuation through
  $F252. $E4BA consumes one delay byte. $E659 takes a deferred handler word
  called via $04CD, and $A865/$AA8C/$AA8F take screen words. $C2DC and
  $DA16 bound stacked dispatch with $E1 and $D6 thresholds respectively.
  Bank 0 uses six pairs of 22-entry low/high tables whose valid destinations
  read stream cursors and return to the appropriate channel interpreter.
  Repeated $5006 placeholders do not establish targets. Other static slices
  include input waits preserving stack, paired dirty-bit setters beside
  matching scroll loops, and the $CB2C flag guard entering $CB40 or returning.
- Stage bank pairs come from bank 2 $BD5B. $EF4C descriptors consume 58-byte
  headers, +50 supplies $48, +52 supplies $4A. The first points at 14-byte
  bounds and transfer records, FF terminated. $C1A1 reads predicate at +4,
  $FCA0 calls it, carry blocks transfer, $C59C reads the destination at +6.
  The $834D predicate in bank 12 was fetched on the stage 34 decimal test.
  Matched CLC/RTS and $048A carry tests and two extra checks in bank 12
  were isolated across the record domain. Inspected indexed references,
  data-like low-valued arrays, coordinate triples, palette groups, run
  repetitions, bank tails, possible RAM-access and RTS signatures, and
  accepted fetches. No remaining fetched code within data. Generic regions
  make no fine layout or exhaustive consumer claim. Revisit if contradicted.
- Exact residuals, file offset / CPU hex. PRG0 00A9A/8A8A and 00C20/8C10
  contain $2C after loads, immediately before observed three-byte LDA
  alternatives. Unlike BIT overlaps at $9144 and $927A these do not skip a
  whole load. Investigate channel $07D9/DA selection and the unaligned path
  including unofficial $07 before choosing a spanning view. $927A and
  $927B were fetched in pause and artificial art20 respectively. PRG2
  04BDB/ABCB and PRG15 1E913/E903, 1E9DD/E9CD, 1EA8C/EA7C, 1EB58/EB48,
  1F0BE/F0AE, 1FF1C/FF0C are isolated $60 bytes after transfers or returns.
  No direct call targets in decoded code. Check indirect handlers and
  parallel scroll epilogues for alternate entry contracts. An isolated
  opcode and adjacency alone are insufficient. These require further
  redirect investigation after commentary. This is not terminal exhaustion.

| 8 KiB bank | Code | Data incl. header/images | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| PRG 0 | 5121 | 3069 | 8190 | 2 |
| PRG 1 | 0 | 8192 | 8192 | 0 |
| PRG 2 | 4467 | 3724 | 8191 | 1 |
| PRG 3 | 0 | 8192 | 8192 | 0 |
| PRG 4 | 2 | 8190 | 8192 | 0 |
| PRG 5 | 0 | 8192 | 8192 | 0 |
| PRG 6 | 9 | 8183 | 8192 | 0 |
| PRG 7 | 0 | 8192 | 8192 | 0 |
| PRG 8 | 9 | 8183 | 8192 | 0 |
| PRG 9 | 0 | 8192 | 8192 | 0 |
| PRG 10 | 9 | 8183 | 8192 | 0 |
| PRG 11 | 0 | 8192 | 8192 | 0 |
| PRG 12 | 34 | 8158 | 8192 | 0 |
| PRG 13 | 0 | 8192 | 8192 | 0 |
| PRG 14 | 6685 | 1507 | 8192 | 0 |
| PRG 15 | 7546 | 640 | 8186 | 6 |
| CHR 0 | 0 | 8192 | 8192 | 0 |
| CHR 1 | 0 | 8192 | 8192 | 0 |
| CHR 2 | 0 | 8192 | 8192 | 0 |
| CHR 3 | 0 | 8192 | 8192 | 0 |
| CHR 4 | 0 | 8192 | 8192 | 0 |
| CHR 5 | 0 | 8192 | 8192 | 0 |
| CHR 6 | 0 | 8192 | 8192 | 0 |
| CHR 7 | 0 | 8192 | 8192 | 0 |
| CHR 8 | 0 | 8192 | 8192 | 0 |
| CHR 9 | 0 | 8192 | 8192 | 0 |
| CHR 10 | 0 | 8192 | 8192 | 0 |
| CHR 11 | 0 | 8192 | 8192 | 0 |
| CHR 12 | 0 | 8192 | 8192 | 0 |
| CHR 13 | 0 | 8192 | 8192 | 0 |
| CHR 14 | 0 | 8192 | 8192 | 0 |
| CHR 15 | 0 | 8192 | 8192 | 0 |
