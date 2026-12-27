# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 in progress
Prepared from verified pass-001. Source still frozen at this point. Reviewed the instruction streams by switched page and fixed bank using analysis/edit/view.py. Working notes for each page are in analysis/edit/0 through 7 and repeated sequences matched with match.py. Direct subroutine targets covered. Pending source application, data and branch naming, operand aliases, review and fresh verification across the entire scaffold. Remain in commentary until complete.

## Round 1 current-source review complete
Pass-001 baseline retained. All 238 classified entries and four unknown intervals reviewed, with 946 units in review.json. The 21,171 instructions use 2,804 location labels across the listing including data, aliases for ports, mode-dependent RAM, actor arrays and preset fields, and symbolic branch targets. Direct and indirect calls, fall-through paths, actor dispatch, audio commands, tile transfer formats and score and bonus logic are explained in source/game.asm. The frame-dependent mapper split and synthesized return use their local mapped views. See uncertainties.md for the unresolved interpretations. No classified ranges deferred.

Each of sixteen stage presets selects a physical column list. From the preset's pointer to the next list or helper boundary, the bytes divide into five-byte records in nondecreasing column order followed by a single zero. A zero in the first column can also begin a real record. The linked map width gives seven rows and bounds the maximum metatile referenced by each set. Specific field meanings and limits are noted beside the relevant structures. These are static observations only. No new classification or gameplay replay.

Final verification via the configured commentary command succeeded, source SHA-256 4be95eb906189a40df89340aa56793329c96b9018b77ada9eefe28f3e42cb518. The output matches the complete input ROM, SHA-256 823e1cecdeb1255d939873958c430fef155dfa2fd8869aed44d89e02a8c8ab48. Refreshed reading-after.asm, SHA-256 8c996760e04a0677cfae7a0e1fdf3a9579bef9075da065ad50edbcdaae54c752. Checked every unit's source line against the corresponding name and the scaffold against the frozen inventory. No toolkit issues found. Final editorial audit remains pending.

The maintained source and review are authoritative. analysis/edit contains round-specific editing notes, matching and application scripts and a source-location check. These scripts are tied to the frozen input. Do not regenerate over future edits. Redirect should address R1-RTS and R1-reset before any further structural changes.
