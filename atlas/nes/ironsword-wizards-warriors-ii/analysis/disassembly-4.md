## Round 4 — pass-004 complete under the user’s two-byte exception

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

The user explicitly authorized generic Data for this batch only. Independent evidence still supports 262,158 bytes. The two additional bytes have Manual provenance, confidence zero and unknown meaning. Neither classification establishes execution or rules out code.

[Preflight and edit](pass4.py) matched state and current map to [pass-003](../maps/pass-003.json), verified input identity and found exactly [[12629,1],[22606,1]] uncovered, below the ten-byte limit. Both are $60 in AxROM bank 0 with effective slots [0,1,2,3]. The [terminal review](redirect-3.md) still applies.

- File $03155 (12629), CPU $B145, R1-COLOR. The stepped pairs end at $B144. A separate field or RTS could precede the selectors at $B146.
- File $0584E (22606), CPU $D83E, R1-WAIT. The self-loop has no fallthrough or established bypass preserving a caller frame. A spare RTS or scalar could precede the independent entry at $D83F.

Both [lead hypotheses](leads.json) remain blocked pending new evidence. No ready leads, new research or gameplay. Execution totals remain 4,364 sampled starts and 9,159 Observed bytes. All prior regions preserved. Internal validation and export passed, [pass-004 rebuild](pass-004-verification.json) byte-identical. Map SHA256 1cf2584dd065da4a933f219a0a61b6dba76ae2e1affe010dc1b585a0ff8e38d6. [NES-1](toolkit-issues.md) remains nonblocking. Ready for commentary.

Physical bank counts include both Manual bytes in bank 0. Total 54,771 code and 207,389 data including header and padding.

```
Bank     Code   Data   Classified Unknown
header      0     16      16       0
0       27252   5516   32768       0
1        4338  28430   32768       0
2        4096  28672   32768       0
3        1564  31204   32768       0
4        2760  30008   32768       0
5         896  31872   32768       0
6         499  32269   32768       0
7       13366  19402   32768       0
```
