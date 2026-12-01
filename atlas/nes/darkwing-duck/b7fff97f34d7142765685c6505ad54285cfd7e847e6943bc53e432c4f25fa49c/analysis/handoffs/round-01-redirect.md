# Round 1 - redirect handoff (attempt r01-redirect-a)

- Scope: one redirect pass after the complete round-1 commentary. Triaged the whole exact
  unknown complement (89 ranges / 8000 bytes), commentary Q1-Q7 and leads L-001..L-010.
  Ran bounded artificial-state experiments for stage clear, ending and door transition.
- Input checkpoint: pass-001 (maps/current.json identical to maps/pass-001.json). Map,
  ROM, source, state and toolkit were not changed; toolkit report TK-004 added.
- Records: analysis/redirect/r01-redirect-a/proposals.json (exact physical ranges per lead,
  kind, confidence, rationale); findings.json (methods, evidence, experiment log).
  analysis/leads.json updated (pass entry with produced/updated/ready IDs).

## Findings (summary)

1. The fixed-bank "islands" (L-002) are fall-through continuations after JSRs into the
   switchable window; the bank-2 callees return. They are the final-stage ending path
   ($D86C), stage-clear scene loop ($D8F2), return-to-map tail ($D972), door-transition
   text ($D9DE), plus $CAD4/$C267 after JSR $9800.
2. The bank-4 (8K) unknown blocks (L-003) are 16K bank 2 page-aligned scene routines
   $9280 (ending scene), $9A00 (stage-clear scene), $9B00 (score -> lives bonus tally),
   $A900 (ending setup), each with 16-byte zero/FF margin and 16-byte palette.
3. $9800 in 16K bank 4 (Q7/L-004) is an alternate sprite drawer: called from $C264, $CAD1,
   $F8C2 with bank 4 selected. Its first 8 bytes are wrongly inside generic data 0x111bf.
4. Sound driver (Q6/L-005): all four inline JSR $8023 tables bounded; handlers $821E-$8251 and
   $8515-$851A are table targets.
5. All remaining data gaps resolved by structure: nametable scripts (6 scripts tile
   $8049-$8BAE), stage map data (screen records $7FC0+64*id, blocks $B6E0+4*id, metatile
   tables $BAE0-$BFDF in MetatileBank 0-6; covers L-006/L-007), spawn arrays (35 pointers,
   equal per-stage lengths) + 4-byte record run, consumer-anchored short tables, sprite and
   sound data in banks 7/9/10/11.
6. Q1: "Observed code" $A4EE (0x124fe-0x1250f) lies inside sprite-offset records reached
   from tables $AF27/$AFAF - runaway fetch; reclassify as data (L-020).
7. Runtime (artificial, PlayerState $50 patch from a loaded stage; see findings.json):
   - E2 stage 0, $50=$11: $D8D1 -> $9A00 -> $D8F2 loop -> $9B00 tally -> $D95D executed
     (fetches in 0x1d902.., 0x9a10.., 0x9b10..; ctx [4,5,14,15]).
   - E2b stage 6, $50=$11 (+Start taps): $D86C -> $A900 -> LoadStage $0B -> $9280 ending
     scene executed (fetches 0x1d87c.., 0xa910.., 0x9290..); the scene then idles in its
     object-wait loop ($D8C5-$D8D0 not reached within ~1000 traced frames).
   - E2c stage 0, $50=$14 (+Start taps): $D9DE..$DA03 executed (ctx [4,5,14,15]).
   - E3 stage 0, $5B=$11/$9C=$12/$66=$F0 (boss-door index 1): boss section loaded; bank-1
     types $5D/$5E/$69 ran (126 Static instruction starts now fetched, artificial).
   - All fetches inside unknown ranges fall in proposed Code ranges; none in any Data or
     proposed Data (analysis/redirect/r01-redirect-a/observed-new.json).

## Leads

- Consumed/updated: L-001 (in-progress), L-002/L-003/L-006/L-007 (superseded by the new
  leads), L-004 and L-005 (now ready), L-008 (counterexample recorded), L-009 (format known).
- Produced: L-011..L-018 (ready), L-019 (in-progress, boss RAM contract works), L-020 (ready correction).

### Ready-lead list for the next disassembly pass (bytes are unknown-complement bytes)

| lead | role | bytes | confidence |
|---|---|---|---|
| L-011 | fixed-bank continuation code | 287 code | high ($D86C/$D8F2/$D9DE fetched in E2/E2b/E2c) |
| L-012 | bank-2 scene routines + margins/palettes | 1188 code + 128 data | high (3 of 4 routines Observed) |
| L-004 | $9800 drawer (+ 8-byte data->code fix) | 481 code + 8 data | high ($988B sub-piece medium) |
| L-005 | sound inline tables/handlers | 58 code + 70 data | high |
| L-013 | nametable script data | 193 data | high |
| L-014 | stage map data | 2957 data | high |
| L-015 | spawn arrays / record run | 795 data | high (106 B record run medium) |
| L-016 | consumer-anchored short tables | 266 data | high |
| L-017 | sprite/sound data | 1343 data | high |
| L-018 | unreferenced library routines | 220 code | medium (reviewer may reject per routine) |
| L-020 | $A4EE Observed code -> data | 18 (correction) | high |

Total proposed: 7994 of 8000 unknown bytes (6 bytes $F68F kept unknown, low): 7,668 high
(2,014 code + 5,654 data), 326 medium (L-018 220 code, L-015 record run 106 data).
High + record run alone = 7,774 bytes (~99.9% ROM classified).

## Deferred avenues (with reasons)

- L-019 bosses: section warp works (E3). Not done: identify each stage's boss object,
  fight/defeat and exit ($50=$15 -> $11). No unknown bytes depend on it; it adds Observed
  evidence for Static bank-1 handlers. Deferred for budget (traced emulation ~3 fps).
- Ending completion: the $9280 scene waits for object states that did not advance in
  ~1000 traced frames; next try is untraced stepping (33 fps) for ~3000 frames, then trace.
- Q2 (SndReadByte $8000/$8001 writes): semantic only, no bytes; deferred.
- $F68F (6 B): code-like but no reference and branches into the middle of the preceding
  routine's tail; no discriminating evidence - stays unknown.

## Recommendation

Another disassembly -> commentary -> redirect cycle: disassembly should validate and
annotate the ready leads from proposals.json (no experiment replay needed; E2 logs give
Observed fetch ranges for L-011/L-012), apply the two corrections, label the stage-clear/
ending routines, nametable scripts and stage tables, and re-verify. Redirect then follows
L-019 (bosses) and the ending completion.
