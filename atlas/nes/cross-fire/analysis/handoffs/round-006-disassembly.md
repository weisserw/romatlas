# Round 6 disassembly handoff — user-authorized manual fallback (2026-11-30)

Scope: batch-only exception explicitly authorized by the user for at most 10 residual bytes. No new
structural evidence was gathered and no open-ended redirect research was done (as instructed).

- Input: pass-005 (map sha256 5a370167…63b9). Live-map complement verified before editing: exactly one gap,
  physical offset 20094, length 1 (PRG bank 2, CPU $8E6E, context prg_banks [2,3,14,15]); no Unknown-kind regions.
- Action: map.annotate region id 1709 — kind Data, provenance **Manual**, confidence 1.0, no label; comment and
  evidence state "generic data, meaning unknown; user-directed fallback, not an observed or statically proven
  data role". Script: analysis/round-6/apply_manual_fallback.py. ROM bytes unchanged (input/game.nes sha256 verified by run.py).
- Prior ambiguity (preserved, not overridden as evidence): the byte decodes as RTS directly after the observed RTS at
  $8E6D; no reference, fetch or consumer (analysis/redirect/r2-a/refscan-8e6e.out, analysis/observed/roots.json);
  ROM fill is $FF, so not padding-shaped (analysis/redirect/r4-a/padcheck.out); the Static-Code proposal L-RD4-001
  was rejected in round 5 (analysis/round-5/rtspair-branch.out). Code-vs-data remains evidentially unresolved.
- Output checkpoint **pass-006**: maps/pass-006.json == maps/current.json == analysis/state.json (sha256 9b15f027…29ca);
  map.validate OK (API and CLI); analysis/pass-006-verification.json ok, byte_identical=true; generated/pass-006.

ROM classification (map coverage): 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).
- Evidence-backed classification: 262159 / 262160 (unchanged since pass-002).
- Manual user-directed fallback: 1 byte (physical 20094), generic Data of unknown meaning — reported separately,
  NOT an evidence-backed classification.
- Kinds: Code 43991, Data 87097 (incl. the 1 Manual byte), Image 131072.

Leads: L-R2-001 -> closed-manual-fallback (attempt recorded). No other leads changed; deferred reachability leads
(L-R2-002, L-C2-001, L-R1-008) remain deferred.

Next: commentary (update the bank-2 $8E6E note to describe the Manual Data fallback, refresh inventory/review for
the changed map, preserve the round-4/5 commentary), then final review and strict editorial audit.
