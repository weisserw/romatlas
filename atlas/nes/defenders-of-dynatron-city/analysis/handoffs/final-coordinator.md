# Final coordinator handoff (terminal incomplete)

Status: workflow reached its documented terminal handoff as **justified terminal incomplete**.
This is NOT whole-ROM completion; ROM classification is not complete.

- ROM classification: 100.00% (262153 / 262160 bytes classified; 7 bytes unknown) — exact 99.997%.
  Code 32209, Data 98872, CHR Image 131072.
- Final checkpoint: pass-004 (maps/pass-004.json = maps/current.json = analysis/state.json; generated/pass-004;
  analysis/pass-004-verification.json ok=true byte_identical=true, map sha256 ac3a71b1...d036ea).
- Commentary: complete current-source readability for pass-004 (analysis/handoffs/round4-commentary.md);
  commentary/verification.json ok=true byte_identical=true (game.asm 982ddf67...e3b6); reading copy
  commentary/reading-after.asm. Final editorial audit (commentary/editorial-audit.md) NOT run — reserved for
  final acceptance/archive; archive.py reports editorial status but does not require it.
- Residual unknowns (lead L-026, blocked): physical 104716 (b12 $98FC), 112686-112687 (b13 $B81E-$B81F),
  117364 (b14 $CA64), 118866 (b14 $D042), 124937-124938 (b15 $E7F9-$E7FA). Isolated unreferenced RTS/stub bytes.
- Rejection review: analysis/handoffs/round3-redirect.md ("Rejection review"), premises rechecked in
  analysis/handoffs/round4-redirect.md. Coordinator inspected it against evidence-policy.md (unreferenced return
  opcode lacks sufficient structure alone; $AC7E precedent is the RTS ending a structured caller-less routine,
  not an isolated byte) and accepted it. Reopen only with a new reference/selector/consumer or policy ruling.
- Gameplay: analysis/scenarios.json S1-S29 (many via documented RAM patches). Reached boot/title, hero select,
  newspaper pages, chapter 1 streets, interiors, sewer/factory levels, city map, blimp scene and destruction
  (artificial damage), chapter-2 card/street, ending credits (patched). Not reached: boss defeat, natural ending.
- Leads: analysis/leads.json (L-001..L-026). Toolkit issues: analysis/toolkit-issues.md (TK-001..TK-003).
- Round history: analysis/progress.md; handoffs analysis/handoffs/round{1..4}-{disassembly,commentary,redirect}.md;
  prior commentary preserved under analysis/round-{1,2,3}/commentary/; research analysis/redirect/r{1..4}-redirect-a/.
- Archive selection: archive-options.json (not executed; no archive/cleanup/publication performed).

---

# Final acceptance update (2026-12-02) — supersedes the status line above; prior text retained as history

Status: workflow finished final acceptance. Every physical byte is now classified, but NOT all with evidence:
- **Evidence-backed classification:** 262153 / 262160 bytes (Code 32209, Data 98872, CHR Image 131072).
- **User-directed manual fallback (not evidence-backed):** 7 bytes. These are generic Data with unknown meaning,
  provenance Manual, added under an explicit batch-only user authorization that covers at most 10 residual bytes.
  Physical ranges: 104716+1 (b12 $98FC), 112686+2 (b13 $B81E-$B81F), 117364+1 (b14 $CA64), 118866+1 (b14 $D042),
  124937+2 (b15 $E7F9-$E7FA). Prior ambiguity: lead L-026. Its rejection review (analysis/handoffs/round3-redirect.md,
  rechecked in round4-redirect.md) found these to be isolated, unreferenced bytes shaped like an RTS or a stub. It could
  not decide whether they are code or data, and that remains unresolved. No semantics are claimed.
  Annotation record: analysis/handoffs/final-fallback.md.
- Unknown: 0. Strict "every byte evidence-backed" completion is therefore NOT claimed. Seven bytes rest on the user fallback.
- Final checkpoint: pass-005 (maps/pass-005.json = maps/current.json = analysis/state.json, sha256 253b9938...5f2f;
  generated/pass-005; analysis/pass-005-verification.json ok=true byte_identical=true).
- Commentary: re-prepared from pass-005. Round-4 commentary is preserved under analysis/round-4/commentary/. Current-source
  readability is complete, and the final editorial review is in commentary/editorial-audit.md. The strict `commentary.py audit`
  passed: ok, byte_identical, 1571 regions, 840 units, editorial_audit=true (commentary/audit.json). Fresh verify:
  ok=true, byte_identical=true, game.asm sha256 bdf6757d...6a23. Handoff analysis/handoffs/final-commentary.md.
- Toolkit: TK-001..TK-004 (analysis/toolkit-issues.md). TK-004: the protocol.md annotate example differs from the NES
  parameters. Not blocking. The toolkit was not modified.
- Archive: archive-options.json updated. Archive not executed. No cleanup or publication was done.
