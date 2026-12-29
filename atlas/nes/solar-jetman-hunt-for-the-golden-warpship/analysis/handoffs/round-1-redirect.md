# Round 1 redirect → disassembly

Input pass-001, [commentary gate](round-1-commentary.md). Unchanged internal store and checkpoint SHA-256 2a4c3cc2183f54a03fec02bbbd00a2726291b8a30295539a1bf7b48cef1b4180. [Verification](../pass-001-verification.json) and [per-bank counts](../d1/counts.md) unchanged. 57,760 code, 204,378 data, 22 unknown. No map changes. [Exact complement](../redirect/r1-switch/audit.txt) first eight lines. [Review](../redirect/r1-switch/review.md) and [leads](../leads.json).

- C1-NMI ready for independent review. Propose 21 Static Code bytes, W1–7:$FFE9..FFEB, shadow JMP $FFFF. Compare parallel fixed-switch reset and sound instructions with W0's vector slot. No target discovery or claim of execution.
- C1-RTS blocked. W4:$8056 file $020066 is the sole remaining byte if accepted above. All 29 other JMP then RTS pairs have incoming return edges. Neither abandoned epilogue nor spare data established. See linked review before revisiting.

[Assisted encounter and victory](../scenarios.json) added 576 unique sampled ROM starts, all mapped code. No further productive independent route identified. [NES-001](../toolkit-issues.md) remains one confirmed nonblocking API/documentation issue. No terminal determination. Editorial acceptance pending.
