# Investigation ledger

The initial pass and redirect outcomes follow in chronological order.

### Pass 001 · incomplete

No incoming lead IDs. [Baseline](baseline-verification.json) and [checkpoint](pass-001-verification.json) both verified byte-identical. Internal state validated and saved to [state.json](state.json), exported to [current](../maps/current.json), checkpoint [pass-001](../maps/pass-001.json) SHA256 1c92ae721f6a0c1e5f68edb744505642940599323d6c098f568323b83f3abd7c. [Source](../generated/pass-001/game.asm). Evidence on all 1970 regions. 63014 code bytes, 199142 non-code, including header and CHR. Commentary still pending. No blockers from toolkit, no toolkit issues found, see [report](toolkit-issues.md).

ROM classification: 100.00% (262156 / 262160 bytes classified; 4 bytes unknown).

|Physical unit|Code|Data incl. images and text|Unknown|
|---|---:|---:|---:|
|Header|0|16|0|
|PRG 00|6715|1476|1|
|PRG 01|5625|2566|1|
|PRG 02|5144|3048|0|
|PRG 03|5973|2219|0|
|PRG 04|5306|2885|1|
|PRG 05|3000|5192|0|
|PRG 06|6121|2071|0|
|PRG 07|3525|4667|0|
|PRG 08|5284|2907|1|
|PRG 09|0|8192|0|
|PRG 0A|0|8192|0|
|PRG 0B|2342|5850|0|
|PRG 0C|43|8149|0|
|PRG 0D|907|7285|0|
|PRG 0E|7578|614|0|
|PRG 0F|5451|2741|0|
|CHR 00|0|8192|0|
|CHR 01|0|8192|0|
|CHR 02|0|8192|0|
|CHR 03|0|8192|0|
|CHR 04|0|8192|0|
|CHR 05|0|8192|0|
|CHR 06|0|8192|0|
|CHR 07|0|8192|0|
|CHR 08|0|8192|0|
|CHR 09|0|8192|0|
|CHR 0A|0|8192|0|
|CHR 0B|0|8192|0|
|CHR 0C|0|8192|0|
|CHR 0D|0|8192|0|
|CHR 0E|0|8192|0|
|CHR 0F|0|8192|0|

Rounded percentage does not resolve four singleton gaps. Physical offsets 0064E, 03579, 091C8 and 10261 (bank 0:A63E, 1:B569, 4:B1B8, 8:A251) each contain 60. Three follow RTS and the last follows a JMP over it. No independent entry established. Plausible extra returns, alignment or marker bytes remain ambiguous. Redirect should inspect synthetic return addresses, pointer and branch aliases and compare common tail structures across object handlers. No broad input replay needed unless a selector emerges.

[Scenarios](scenarios.json), [route notation](p1/README.md), [gameplay](gameplay.md). Sampled 6418 ROM opcode positions covering 12876 bytes, including 1955 positions without edits. Map Observed covers 11717 bytes before additional terminal checks. Garden, password diary, Fruit Land, Special Game, Wizard King battle, aftermath dialogue and all-clear score/thank-you sampled. Later visits use artificial state. Sound test and full credits not verified. Title edits overwritten, mid-scene skip lacked dependent state, fresh object-list variant verified terminal. Additional captures confirmed code already structurally mapped.

[Scan](p1/scan.py), [contracts](p1/more.py), [annotation logic](p1/build.py). MMC3 [0,1,14,15] reset FFD0 and IRQ same, NMI C190. Reset analysis.discover_context static-only returned 15 candidates through 8000 store. FFF0 jumps C111. Expanded direct paths from fixed service jumps, samples and contract roots. F200/F203 select 8000/A000 with register 6/7. Views witness instruction storage, unrelated slot values are not guaranteed across calls. FA8E stacks bank and target-minus-one triples. D84B masks selector to eight and consumes 16 inline bytes. D155 consumes object IDs and D22F pairs into A000 vectors with synthetic D181 return. ID 3E special case uses 84BB in bank 11 with object setup at 84AC. F750/F764/F8FB use DE25/DE37 variable screen parameters. F939/F977/F993/F9C3 use counted or terminated inline operands. Bank 6 8797 clear dispatch and 9873 ending text. Conflicts from naive fallthrough removed before annotation. No remaining odd opcodes or overlaps. Static contracts do not assert natural entry.

Reviewed [gaps](p1/gaps.py), indexed references and [candidate runs](p1/runs.py) for embedded instructions and repeated structures. Split out code including 7:8B81 scroll writer and 11:84BB state graph. Repeating object records, packed board streams, pointer runs, audio periods, screen resources, uniform zeros and bounded operands classified as data without inferring complete schemas. F1A0 addresses FBC8 records. FA83 template copied to RAM is stored data, RAM execution kept separate. CHR Image reflects physical PPU storage. Recheck if new control evidence conflicts. Toolkit and input untouched.

### Round 1 · redirect r01-tails · incomplete

Pass-001, revised commentary e281a42c. [Rejection review and exact complement](redirect/r01-tails/review.md), [results](redirect/r01-tails/results.txt), [leads](leads.json). No incoming IDs. Added four blocked IDs r01-tail-0064e, -03579, -091c8 and -10261, none ready. No proposal or accepted change. 262156/262160 classified. Four isolated $60 bytes remain ambiguous after bank, synthetic return and comparison checks. Added [ceremony and dialogue visits](scenarios.json), final optional capture interrupted. No further structural experiment supported. No toolkit issues found, see [report](toolkit-issues.md). Existing checkpoint and commentary verification unchanged. Coordinator review pending.

Coordinator accepted the [rejection review](redirect/r01-tails/review.md) after independent inspection. See [final decision and handoff](progress.md). No ready leads. Four structural ambiguities remain on pass-001. Final editorial review corrected the interpretation of $010E without changing the map.

### Round 2 · pass-002 · authorized fallback

[Disassembly handoff and counts](progress.md#round-2--disassembly-pass-002--handoff-to-commentary). Four blocked r01-tail questions remain unresolved. The user authorized Manual Data at physical offsets 1614, 13689, 37320 and 66145 only, one byte each. No new investigation or execution. [Verification](pass-002-verification.json) passed byte-identically with zero unknowns under this exception.
