# Kirby's Adventure — final handoff

The five-round workflow ended at **pass-005, classification incomplete**.

ROM classification: 100.00% (786443 / 786448 bytes classified; 5 bytes unknown).

Rounding hides the five gaps. The [bank inventory](d5/counts.md) includes the 16-byte header, 64 PRG banks and 32 CHR banks. Code occupies 120,771 bytes. Observed fetches account for 29,329 of these, including artificial routes, and static analysis accounts for 91,442. Static data occupies 665,672 bytes. All 6,223 classified regions have evidence. Generic data identifies non-code without claiming a complete format or natural use.

## Five unresolved bytes

Each row covers one byte valued $60. Physical offsets include the header. CPU aliases assume the listed MMC3 bank at $A000.

|File hex|Bank|CPU hex|Reason for retaining uncertainty|
|---|---:|---|---|
|48B9C|36|AB8C|TurnBeforeScript selects a tail call or earlier return. The trailing byte has no established entry.|
|5E119|47|A109|The camera branch skips the byte after ReplaceScript. Equivalent setups can omit the suffix.|
|782AE|60|A29E|The tens transfer packet and wrapper already account for the pointer, tile pair and return path.|
|782BD|60|A2AD|The ones transfer repeats the same suffix. Both a copied spacer and a redundant return fit the two wrappers.|
|78DF7|60|ADE7|Two script loops precede the next independently selected script. An overlapping script leads to a dispatch into compressed graphics. A detached byte and a native callback still fit.|

The [rejection review](redirect/r5/handoff.md) and [coordinator assessment](progress.md) explain the limits of the comparisons. An independently supported callback calculation or a distinct template separating an exit from residue could change this result. Starting execution on a supplied return address would only test processor behavior.

## Evidence across rounds

All 18 leads were independently checked. The accepted ranges and corrections are narrower than some initial proposals. The following links preserve outcomes separately from the local lead database and exploratory files.

|Investigation|Lead IDs|Disposition|
|---|---|---|
|[Initial mapping](d1/handoff.md)|None|pass-001b replaced the empty pass-001 checkpoint.|
|[Room and script paths](redirect/r1/handoff.md)|R1-room, R1-credits, R1-vm, R1-flow, R1-audio, R1-frame|[pass-002](d2/handoff.md) resolved two false script continuations with credit traces.|
|[Bank and argument propagation](redirect/r2/handoff.md)|R2-vm, R2-native, R2-contracts, R2-data|[pass-003](d3/handoff.md) corrected eight bytes to native code.|
|[Mixed regions and tables](redirect/r3/handoff.md)|R3-native, R3-inline, R3-indexed, R3-data, R3-vm|[pass-004](d4/handoff.md) corrected instruction boundaries and left ten bytes open.|
|[Fragment comparisons](redirect/r4/handoff.md)|R4-action, R4-vector, R4-audio|[pass-005](d5/handoff.md) accepted five bytes as generic data.|
|[Return and script alternatives](redirect/r5/handoff.md)|None|No further actionable lead after review.|

[Scenarios](scenarios.json) record 42 visited and three attempted entries. Ordinary routes exercised movement, flight, contact, pause and water. Patched room selection reached later areas and King Dedede. The [credits route](gameplay.md) used RAM edits to reach seven scenes and THE END. Natural victory and a successful copied power were not demonstrated. The game description draws on the manual for the copy mechanic.

## Verification and reading

The original SHA256 is b0d74f4270ad5855f10224c460956f6dfe41d6673a38262ad0d37aa9ce103dd5. The saved state, current map, pass-005 map and both frozen commentary inputs share SHA256 60c9c81e7e1ad0c587f0bbeffcccf22707e6fdd6028e3f7e2c057bf82fa5256a. Store and map validation passed. The checkpoint and [final commentary rebuild](../commentary/verification.json) each matched the input byte for byte. The [editorial audit](../commentary/audit.json) covers 6,228 regions including the five unknowns and 7,526 units. See the [review notes](../commentary/progress.md) and [interpretation limits](../commentary/uncertainties.md). The local reading copy is commentary/reading-after.asm.

NES-01 is a nonblocking limitation of 16 execution views per region. Representative contexts retain the same CPU alias. Full observation records remain local. Earlier records may link to local traces, source and drafts. The final handoff retains the decisions independently of those files.
