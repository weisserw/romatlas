# Round 3 · disassembly · pass-003 · complete under user exception

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

262,158 evidence-backed bytes (30,467 code and 231,691 other) plus 2 user-authorized Manual Data bytes. The new total includes the two exceptions to structural proof. Their meaning and code versus data status remain unknown. The first-round fetched span stays at 11,001 bytes.

[Preflight and validation](checks.txt) via [one-time procedure](verify.py) confirmed identical pass-002 e1f2921e, live state and current map, with physical unknown complement exactly `[[576,1],[126917,1]]` in decimal offset/length pairs. Two bytes met the user’s ten-byte ceiling. The user authorized generic Data only for those exact gaps. Both annotations used map.annotate with Manual provenance, confidence 0, no label and no execution view. No previous region changed.

* pulse-return ID 1130, file [$00240,$00241), P0, CPU $8230 [0,1,14,15]. RestorePulse exits at $822F, ServiceFade starts at $8231. Both word matches occur inside repeated music records.
* round-return ID 1131, file [$1EFC5,$1EFC6), P15, CPU $EFB5 [10,11,14,15]. The jump to DrawSnowPanel already handles the outer return. The next phase starts at $EFB6.

The [terminal review](../redirect/r2-returns/review.md) favored RTS by placement but established neither a separate exit nor a data use. Both $60 bytes could be literals or spacers. The [lead history](../leads.json) remains accurate for structural proof. No new reachability claim. Reused [scenarios](../scenarios.json) through all events and competition finish with artificial progression recorded separately.

The configured binary validated the saved state and exported map on reload. [Checkpoint](../../maps/pass-003.json) 8cf26a30 and [source](../../generated/pass-003/game.asm) passed [byte comparison](../pass-003-verification.json) against the unchanged input. [Bank counts](banks.md) were [recomputed](banks.py) and checked against round 2. [NES-001](../toolkit-issues.md) remains nonblocking. No new toolkit issues. Disk free 20 GiB and scratch 616 KiB before and after. Editorial review of pass-003 is separate.
