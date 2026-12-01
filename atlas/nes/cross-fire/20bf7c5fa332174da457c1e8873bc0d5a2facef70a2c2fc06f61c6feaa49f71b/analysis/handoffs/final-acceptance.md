# Coordinator final handoff — round 6 (2026-11-30)

Supersedes the status (not the content) of analysis/handoffs/final-terminal.md, which is preserved as the
round-5 terminal-incomplete record and its rejection review.

Game: Cross Fire (Kyugo, 1990), NES MMC3 (mapper 4), 128 KiB PRG + 128 KiB CHR.

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

## Proven classification vs manual fallback (reported separately)
- **Evidence-backed classification: 262159 / 262160 bytes** (unchanged since pass-002). Code 43991, Data 87096,
  Image (CHR) 131072.
- **User-authorized manual fallback: 1 byte** — physical offset 20094, length 1 (PRG bank 2, CPU $8E6E,
  context prg_banks [2,3,14,15]). Region 1709: kind Data, provenance Manual, no label; "generic data, meaning
  unknown". Applied under the user's explicit batch-only exception (at most 10 residual bytes; validated count 1).
  It is NOT an observed or statically proven data role.
- Prior ambiguity (preserved): the byte decodes as RTS immediately after SpawnForNewColumns' observed RTS at $8E6D;
  no branch, jump, word, immediate pair, computed vector, fetch or consumer reaches it (analysis/redirect/r2-a,
  analysis/redirect/r4-a, analysis/observed/roots.json); ROM fill is $FF; the Static-Code proposal L-RD4-001 was
  rejected in round 5 because the ROM's other RTS-RTS pairs are branch landings and this one is not
  (analysis/round-5/rtspair-branch.out). Code vs data remains evidentially unresolved.
- Script: analysis/round-6/apply_manual_fallback.py. Lead L-R2-001: closed-manual-fallback.

## Checkpoint and verification
- Final checkpoint **pass-006**: maps/pass-006.json == maps/current.json == analysis/state.json
  (sha256 9b15f027dc709c79cf9777691c09dd8950f741ec3bd6710c9c6b2d927c5629ca); map.validate OK;
  analysis/pass-006-verification.json ok, byte_identical=true. input/game.nes sha256 unchanged (20bf7c5f…f71b).
- Commentary: fresh baseline from pass-006 (round-5 commentary preserved at analysis/round-5/commentary/);
  1349/1349 review entries reviewed, 1334 units. Final editorial acceptance done; `commentary.py audit` **PASS**
  (commentary/audit.json: byte_identical=true, editorial_audit=true). Coordinator re-ran `commentary.py verify`:
  byte_identical=true, source sha256 21e917fb475da759fe4c09c947b42a8bc334366694f072e928d49291bd5007c1.
  Reading copy commentary/reading-after.asm refreshed. Handoff analysis/handoffs/round-006-commentary.md.

## Status
- Every byte is in the map and the final audit and byte-identical verification pass. Whole-ROM evidence-backed
  classification is NOT claimed: 1 byte is classified only by the user-directed manual fallback.
- Unresolved meanings: commentary/uncertainties.md. Reachability deferrals (L-R2-002, L-C2-001, L-R1-008) unchanged.
- Gameplay: all milestones visited or closed (analysis/scenarios.json). Toolkit: TK-001..TK-004, none blocking.
- Archive: archive-options.json updated (documents/omitted_documents, fallback record). Archive NOT executed;
  no cleanup, deletion or publication performed.
