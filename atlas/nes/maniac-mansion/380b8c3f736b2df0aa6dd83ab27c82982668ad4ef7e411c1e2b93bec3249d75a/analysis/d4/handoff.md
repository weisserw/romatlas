# Round 4 disassembly · pass-004

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

The [precondition check](apply.py) matched the internal store, current export and pass-003, verified the input hash and found exactly one uncovered byte. The user authorized generic Data for at most ten remaining bytes in this batch only. Region 956 covers file [$3C140, $3C141), offset 246080, length 1, value $60, fixed PRG bank 30, CPU $C130 with [null, null, 30, 31]. Manual provenance, confidence 0.0, no label or execution view. Its meaning is unknown.

[R1-LOOP](../redirect/r3-detached/review.md) remains unresolved. The loop has no return contract and the next entry at $C131 supplies no evidence distinguishing a literal from a detached RTS. The exception settles map coverage only. It adds no structural proof, observed use or reachability claim. No gameplay, lead retries or new research.

[RPC validation, save and export](results.txt) succeeded. The [count check](summary.txt) retained all 955 prior regions and found 21,398 code and 240,762 non-code bytes including this manual byte. [Pass-004 verification](../pass-004-verification.json) was byte-identical. The only source change from pass-003 is a blank line and the Manual Data header above the existing one-byte incbin. Refresh commentary and editorial verification for the new map. [No toolkit issues found](../toolkit-issues.md).
