# Residual bytes: user-authorized fallback (retained conclusions)

Two bytes are classified by user authorization, not by evidence.

| [offset,length] | Bank:address | Value | Region id | Lead | Place |
|---|---|---|---|---|---|
| [128622,1] | 15:$F65E | $60 | 1193 | L-002d | between DeathWaitForSound and MovePlayerSpriteDown |
| [131052,1] | 15:$FFDC | $60 | 1194 | L-002b | after FixedBankNull, before the $FF padding |

## What is applied
- Kind Data (generic), provenance Manual, confidence 0.1, no label, no role. Meaning is unknown.
- Checkpoint: pass-006 (maps/pass-006.json, generated/pass-006), map sha256
  9258a530d354bea6137656383a6f16ef52f54f736b11a70ab701208a202e66e4. The rebuild is byte-identical
  (analysis/pass-006-verification.json).

## Prior ambiguity (still unresolved)
- Each byte is either a stray RTS opcode or a data byte. No word, immediate-pair, indexed, relative-branch or RAM-code
  reference to either was found; the only observed read of 15:$F65E is the dummy fetch after the preceding RTS.
- No test is known that could separate the two readings, so both were kept unknown through pass-005.
- Evidence: analysis/handoffs/round-005-redirect.md (Rejection review); analysis/redirect/r001-a/findings.txt,
  r002-a/idxscan.txt, r003-a/ramexec.txt, r005-a/checks.txt; leads L-002b and L-002d in analysis/leads.json.

## Authorization
- The user authorized a batch exception to structural proof: mark residual unknown bytes as generic Data with Manual
  provenance and unknown meaning. The coordinator recorded it in analysis/progress.md ("Authorized residual fallback round").
- It covers these two bytes only. It is not evidence, does not change evidence-policy.md and is not a precedent for other ranges.
- New evidence for either reading should replace the fallback region.

## Metrics (report separately)
- Evidence-backed: 262158 / 262160 bytes.
- User-authorized Manual fallback: 2 bytes.
- Unknown: 0 bytes.
