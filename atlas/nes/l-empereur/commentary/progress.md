# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 completed on pass-001

Prepared with the toolkit commentary.py command. The workspace run.py only exposes inspection, baseline, serve and checkpoint. Preserved the frozen map, state, before tree and reading-before copy. The local source is [game.asm](source/game.asm) with the accompanying image. [Reading copy](reading-after.asm) refreshed and checked against the full source.

Reviewed all 3,323 scaffold regions and 3,655 physical unit segments, including the header, PRG 0–31 and CHR blocks 0–15. Every unit segment has a summary and source location. Inventory verification found 393,232 bytes covered exactly once in the current unit partition. No outstanding classified ranges or unknown bytes. Editorial audit remains pending for final acceptance.

The 917 entries use the interpreter's split vectors. Traced 57,718 static operations including 507 calls with explicit temporary PRG bindings. A return is present on a decoded path in 914 streams after joining PRG 17 and 18. Startup and two looping paths have no decoded return. Native review includes 56 native frames, both bridge forms, arithmetic and linked lists, save trailer and record fields, text composition, sound channels, interrupt and service dispatch. The source identifies stack roles, state bytes, mapper and I/O registers and branch effects. Examples include ChooseDrawLimit, CheckAllRecordsEmpty, DispatchCampaignOutcome, TickAudio and RenderEncodedText. Branch polarity derives from the interpreter's primary-word test. D7 transfers on nonzero and D8 on zero.

[Fresh verification](../analysis/c1/handoff.json) returned byte_identical true for the original SHA-256 89fbeb3e9720bf5b48e07271a601d195e089f82cadf866472f7e749ce1379223. Consolidated superseded review segments after line changes and preserved their local history in analysis/c1/incremental-review-history.json.gz. [Uncertainties](uncertainties.md) records bounded redirect questions. No map changes or new toolkit issues. Scope covers current-source readability, with no claim of exhaustive behavioral or runtime proof.

## Final acceptance after R1

[Editorial findings](editorial-audit.md) cover the corrected selector tables, overlay entry references, retained-bank calls, reused flag and ending evidence. [Final audit](audit.json) passed for 3,323 regions and 3,670 reviewed segments with no deferred ranges. The fresh rebuild matched the original SHA-256 89fbeb3e9720bf5b48e07271a601d195e089f82cadf866472f7e749ce1379223. The refreshed reading copy contains the entire source byte for byte between the toolkit's opening and closing comments. No classification or map changes.
