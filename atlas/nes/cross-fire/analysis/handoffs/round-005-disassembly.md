# Round 5 disassembly handoff

Input: checkpoint pass-004 (analysis/state.json restored via map.load). Output: **pass-005**
(maps/pass-005.json, generated/pass-005, analysis/pass-005-verification.json). input/game.nes sha256 unchanged
(20bf7c5f...f71b). Toolkit binary unchanged (configured /root/romatlas/target/release/romatlas).

ROM classification: 100.00% (262159 / 262160 bytes classified; 1 bytes unknown).

Status: pass complete, ROM **incomplete** (terminal 1-byte residual: bank 2 CPU $8E6E, physical 20094).

## Per-bank counts (classified / unknown)
- iNES header: 16 / 0
- PRG banks 0, 1, 3-15: 8192 / 0 each
- PRG bank 2: 8191 / 1 ($8E6E, physical 20094)
- CHR ROM: 131072 / 0
- Kinds: Code 43991, Data 87096, Image 131072. No region change (maps/pass-005.json is byte-identical to pass-004).

## Review decision: L-RD4-001 REJECTED
Claim reviewed: physical 20094 len 1 is Code (a duplicate RTS), Static, CPU $8E6E, prg_banks [2,3,14,15].
Reachability is not claimed.

Discriminating check (new and narrow; no r2-a/r4-a scan repeated): `analysis/round-5/rtspair-branch.py` and its
output `rtspair-branch.out`.
- In all four other RTS-RTS pairs, a relative branch targets the **second** RTS:
  - bank 1: $AAE4 -> $AAEA
  - bank 7: $AF94 -> $AFE4
  - bank 15: $EC65 -> $EC6C and $EC7E -> $EC85

  That branch is why the duplicate exists in those pairs.
- At $8E6D/$8E6E, the only local branch is BNE $8E5F (D0 0C). It targets **$8E6D, the first RTS**. The fall-through
  path also ends at $8E6D. Nothing targets $8E6E.

Rationale:
1. The "in-ROM RTS-RTS idiom" premise does not hold. Here the idiom's defining feature, a branch landing on the second
   RTS, is missing. That makes the comparison a counter-indication rather than support.
2. The remaining constraints only rule out competitors:
   - exact bounds;
   - the $FF fill convention;
   - no 1-byte or uniform inter-routine islands;
   - 0 NOPs.

   Together they exclude padding in this ROM's style and visible patch residue. They do not exclude an orphan or
   leftover non-code byte. One byte has no pattern to test, and having no analogue elsewhere is not a
   counterexample. None of them positively ties the byte into control flow or any routine contract.
3. What is left is the case named at evidence-policy.md:77: an unreferenced return opcode that lacks sufficient
   structure on its own. Code versus data remains materially ambiguous, so unknown is the policy outcome.
   evidence-policy.md also says that neither review nor pressure to progress authorizes speculative classification.
4. Generic Data is unsupported as well. The byte is a single value that decodes as an instruction, with no pattern
   and no uniform run.

Leads (analysis/leads.json; pre-edit copy at analysis/round-5/leads.before.json):
- L-RD4-001: **rejected**. Do not retry it on unchanged evidence.
- L-R2-001: **blocked** (terminal residual).

Reopen either lead only with a new evidence class:
- an observed fetch at physical 20094 (an analysis/observed/roots.json key starting with `20094:`);
- a real reference or consumer of the byte;
- positive structure that ties $8E6E into control flow.

## Verification
- map.validate OK (live store); map.save -> analysis/state.json; map.export -> maps/current.json.
- `python3 run.py checkpoint pass-005`: ok=true, byte_identical=true, map sha256
  5a370167afac5766c7530f4d66f7ce9c8d46a78bde978b36904a794bbc0d63b9 (same as pass-004).

## Gameplay / static
No gameplay or static discovery run this pass. The only unknown byte is the reviewed residual. All gameplay
milestones are visited or closed, per round-004-redirect.md and analysis/scenarios.json.

## Next
Terminal **incomplete**, with the exact residual of 1 B at bank 2 $8E6E (physical 20094). No redirect method remains
short of a fetch or a consumer. The final editorial audit and acceptance should treat this byte as Unknown.

## Toolkit
No new toolkit issues. TK-001..TK-004 are unchanged (analysis/toolkit-issues.md). Disk: about 1.9 GB free. Round-5
artifacts are under 10 KB.
