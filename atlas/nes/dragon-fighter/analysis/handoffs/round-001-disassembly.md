# Round001 disassembly — finished; incomplete

ROM classification: 62.95% (165020 / 262160 bytes classified; 97140 bytes unknown).

One substantive disassembly pass completed; no commentary/redirect phase run.
Input SHA-256 remains d5605b1c37273bcffc6a48b840d9624877f78f497a779b41850f66b4bec4c5f0.
Title locally confirms Dragon Fighter ©1991 Sofel/NOA; likely US, revision unconfirmed.

## Checkpoint and verification

- Internal state: [state.json](../state.json); stock [current map](../../maps/current.json).
- Final [pass-001 map](../../maps/pass-001.json), [source](../../generated/pass-001/game.asm),
  [verification](../pass-001-verification.json): validation passed; ok=true,
  byte_identical=true. Map/current SHA-256 d0adda9240fca0c71c0402afd94a898fbf51c91f33d68fe9997929d9e824414c.
- Baseline and intermediate pass-001-initial also verified, retained as history.
- Counts:11655 Code,22277 Data,131072 Image,16 Text;667 regions, all with evidence
  and structural comments;42labels. Readable routine/branch/variable editorial audit
  remains for commentary. [Per-bank code/data/unknown counts](../round-001/bank-counts.md),
  [exact unknown complement](../round-001/unknown-ranges.json),
  [complete metrics](../round-001/classification-summary.json).
- Preserved execution:4302 physical ROM opcode starts/8707instruction bytes, union
  includes artificial scenes. Natural stage1 separately1948starts. All saved
  aggregates drop0; detail intentionally capacity0. Lost startup aggregates after
  server exit143 excluded; cause unknown. This is separate from classification.

## Findings and lead outcomes

- Reset/NMI+static call-entry closures verified, context-aware exact instruction
  bounds. Final static2 review5480roots/11168bytes, no instruction overlap,
  noncode conflict or suspicious decode;641newbytes in final batch. Do not assume
  unknown post-call bank state or decode inline data as return fallthrough.
- Header/CHR pattern backing/vectors/title structurally classified.88maximal uniform
  PRG runs (22083bytes) genericData, after boundary/reference/code conflict review:
  [uniform-reviewed.json](../round-001/uniform-reviewed.json). Unknown consumer or
  fill meaning does not invalidate generic non-code classification.
- C7D2 pops JSR return address and jumps through adjacent LE words. Mode table25words,
  stages1–5 tables10words, stage6 table11words. Final stage extent corrected to22bytes
  ending at C8C3; history records earlier supported20byte prefix/end-wording error.
- Natural title+stage1 movement/sword; artificial initialized stages2–5 jump/sword,
  stage6 forced dragon flight, ending cinematic and STAFF credits all visited.
  [Scenarios](../scenarios.json) records exact routes/patches/budgets/evidence.
  No natural full-clear/final-boss-defeat claim.
- Ending entry is source-supported CD1F->$02=$18/$03=0/$09=0. Four600frame ordinary
  cinematic batches reached sunrise; source state19 predicate$3F==6 then bounded
  patch/324frame continuation reached mode24sub22 STAFF. Durable end snapshot:
  [ending-credits.json](../round-001/ending-credits.json).
- Boss world-page$12=$17 reaches mode4sub4 but does not visibly spawn guardian:
  page patch alone insufficient; missing enemy stream/cursor initialization.
  Mode10-as-ending rejected: source/screen instead viewer-like controls.
  Isolated airborne Up+A did not visibly transform; do not generalize that result.
- All lead IDs/statuses/results/retry conditions: [leads.json](../leads.json).

## Next phase/frontier

Ordinary easy-gain handoff, not terminal investigation exhaustion. Commentary should
review all current source/evidence, then redirect has concrete consumer work:
C3E0/C3F6 palette pointer+16byte copies; stage map/sprite/entity bases$22–$29;
bank8 entity control and boss cursor; MMC1 helpersC349/C362/C378/C38E/bank-restoreC38C
and bank-preserving callee-return contracts. Inspect unknown complement against these
consumers; genericData partial intervals need no recovered semantic label.
These require local consumer/extent/bank contract work, not unchanged long replay.

Resume helpers start configured /root/romatlas/target/release/romatlas inside each
batch, map.load+emulator.start+snapshot.import. Reassert buttons arrays after restore.
RPC local history:round-001/rpc.jsonl; no live server required. No toolkit issues
found; [report](../toolkit-issues.md), no blocker. No toolkit edits, publication,
archive or deletion/cleanup performed. Disk183MiB phase evidence,28GiB free.
