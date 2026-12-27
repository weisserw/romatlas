# Round 3 disassembly · pass-003

The user authorized generic Data of unknown meaning only for the exact physical offset and length pairs `[[478,1],[8655,1]]`. The complement of the 168 classified regions in [pass-002](../maps/pass-002.json) matched exactly before annotation. The internal state and current export matched that frozen checkpoint byte for byte. Fixed CNROM PRG slots [0,1,2,3] apply.

| Lead | File interval, end excluded | Bank | CPU | Prior ambiguity |
|---|---|---:|---|---|
| append-return | [$01DE,$01DF) | 0 | $81CE | AppendRaw already returned. The next call target skips the byte. |
| pause-return | [$21CF,$21D0) | 1 | $A1BF | TogglePause branches past it or transfers to RequestSound, which returns directly. |

Both $60 bytes could be independent RTS instructions or residue. [Earlier review](redirect/r2-exits/results.md) found no discriminating entry or storage pattern. Both [leads](leads.json) remain blocked as structural questions. No additional research or gameplay. No observed entry, non-code proof or purpose inferred. Only these two singletons received map.annotate with Manual provenance, confidence 0 and no semantic label or execution view.

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

This total includes the two authorized exceptions. Structural evidence still supports 65550 bytes. Header 16, PRG banks 0 and 1 each 8191 proven plus 1 manual, PRG banks 2 and 3 and CHR banks 0–3 each 8192 proven. Zero unmapped in every bank. Code 13390, Data 19372 including 2 Manual, Text 22, Image 32768.

All 168 prior regions preserved. Internal validation passed, state saved and current map exported. [Pass-003](../maps/pass-003.json) validated and [rebuilt byte-identically](pass-003-verification.json). No toolkit issues found ([report](toolkit-issues.md)). Carry the ambiguity through commentary and check both singletons against the fresh source. No reachability change.
