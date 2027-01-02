# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly active

Input is the initialized workspace. No checkpoint or incoming leads.

## Round 1 disassembly — pass-001

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

|Physical section|Code|Noncode|Classified|Unknown|Observed code bytes|
|---|---:|---:|---:|---:|---:|
|Header|0|16|16|0|0|
|PRG 0|887|7305|8192|0|481|
|PRG 1|646|7546|8192|0|64|
|PRG 2|526|7666|8192|0|253|
|PRG 3|7577|615|8192|0|3798|
|CHR 0|0|8192|8192|0|0|
|CHR 1|0|8192|8192|0|0|
|CHR 2|0|8192|8192|0|0|
|CHR 3|0|8192|8192|0|0|
|Total|9636|55916|65552|0|4596|
Natural observed code bytes 2548 Sampled unique PRG starts 2189

337 regions have structural evidence. Header and CHR follow inspection, including 16-byte tile storage and MMC3 CHR selection. Static PRG view is CPU $8000..FFFF in physical slots [0,1,2,3], file offset CPU minus $7FF0. Reset programs registers 6/7 with $1C/$1D masked to banks 0/1, mode zero. NMI E32F and E534, IRQ 9F62 select CHR registers 0..5 only. Observed ROM contexts checked against the same identity. No RAM PC mapped as ROM.

[Walker](walk1.py) used 77 initial static candidates from validated E306/E144/9EC1 vectors, then bounded decode traversal with calls and continuations under the above bank contract. [Annotation plan](map1.py) records exact ranges, roles and provenance relative to the initial empty store. The walker seeds IRQ continuations from E49C/E4B3/E586 and handlers via 8100, 8200, D16D, F47B and F99A. Handler evidence includes matching script cursors and shared continuations, object slot updates, motion helpers, common display queue submission, or sound-channel pointer and return conventions. F020 has no fallthrough as DEY exits negative at F00D. All 4520 starts fit official, nonoverlapping instruction boundaries. Reviewed references, command repetition, control delimiters and adjacent code for noncode spans. Large mixed blocks have strong structural patterns, with individual internal stream boundaries and meanings still partial. The terminal FF runs stop at bank or vector boundaries.

[Scenarios](scenarios.json) include evidence, artificial status, gains and snapshot recipes. Run start1.py before demo1.py, route1.py and late1.py, then branch1.py and finish1.py only if independent replay needed, using fresh local output paths to preserve the evidence. Snapshot import restores the named parent file and step reapplies buttons. Budgets 100M ticks and 20 s per step, raised to 60 s on demo retry after timeout. Only selected frame intervals traced. Capacity zero intentionally discards detail, aggregate drops zero, summaries and ROM PCs retained. Traces clear between samples. The final letter continuation after the first line remains unverified. No incoming leads. No residual classification gaps. Carry forward to full-source commentary and independent review, including dispatch contracts and mixed-data boundaries. Editorial review pending.

Internal validation and export succeeded, [baseline](baseline-verification.json) and [pass-001 verification](pass-001-verification.json) byte-identical. [Map](../maps/pass-001.json) SHA-256 11ad1a37507663ae82f5828914b97bf8ac91fc29c850a1fce73499d86ac334b4. [Source](../generated/pass-001/game.asm). [Toolkit report](toolkit-issues.md) NES-001 records missing light gun support.

## Round 1 — commentary active

Input pass-001. No incoming leads. Full current-source review required.

[Commentary](../commentary/progress.md) on unchanged pass-001 reviewed 337 regions and verified byte-identically. No leads produced. Coordinator followed target ranking and probe, slanted orbit and screen descriptor logic in the reading copy and checked the corrected probe bounds and contextual aliases.

## Round 1 — redirect active

Input pass-001 and reviewed commentary. No incoming lead IDs. Check structural boundaries and outstanding behavioral questions.

## Round 1 redirect — pass-001

[Review and evidence](redirect/r1-static/review.md) confirmed zero residual intervals. Scene walk resolved the two fade subprograms and found $66 only as operands. Shortening delays reached the signed letter after the prior timeout. No structural proposals. Carry the scene corrections into editorial review.

## Round 1 terminal handoff — whole-ROM classification complete

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

Final checkpoint [pass-001](pass-001-verification.json), unchanged [portable map](../maps/current.json) and [state](state.json). Both validated with the configured release. [Bank counts](round1-counts.md) include 9,636 code and 55,916 noncode bytes. Pass-001 sampled 4,596 code bytes, 2,548 on unmodified routes. Redirect introduced no new starts. [Scenarios](scenarios.json) distinguish assisted missions and signed finale from natural play. Missing Zapper support [NES-001](toolkit-issues.md) limits aimed input. No blocking toolkit finding.

[Redirect](redirect/r1-static/review.md) consumed and produced no lead IDs, leaving [no ready batch](leads.json). It supersedes the earlier F020 explanation. DEY at F01D leaves N set on exit from F01E, forcing F020 to branch over palette bytes. The two scene fade programs and operand-only $66 occurrences are reflected in the [commentary](../commentary/progress.md). [Editorial review](../commentary/editorial-audit.md) and [final audit](../commentary/audit.json) passed with a byte-identical rebuild and refreshed reading copy. [Document choices](../archive-options.json) preserve both supporting handoffs and redirect records. No scratch Markdown required omission. No archive or publication performed.
