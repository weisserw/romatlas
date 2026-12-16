# Editorial review of pass-001

The prior review covered all current PRG instructions and data, including the controller, display, gameplay, roster and audio paths. I retained valid reviews and checked them against the redirect findings and the edited source. Each review link resolves to the corresponding comment or label. The physical inventory still has 158 entries. Its 441 units cover all 65,552 bytes without gaps or overlap. The 155 mapped regions account for 64,652 bytes.

## Corrections and evidence

The bank-one program storage now separates the two shared helpers, title loop, frame poll, heading setup, player choice and three later menu pages. The row helper starts at RAM $0356. The previous byte returns from the cursor routine. The heading and game selector both start at $0370 in different loads. The last load reads eleven bytes from nametable space beyond the CHR window. Its executable portion ends before three zeros at file $C00D. The independent walk found 428 instruction starts over 900 bytes. See [redirect evidence](../analysis/redirect/r1-overlay/review.md).

The four pointer lists select eleven fixed-width strings. The source now names each string group and shows its bounds. The observed title chord unlocks both preset choices. Confirming the fourth row with A and B on the second pad produced $3C. Setup uses the preset bit, then clears it. The remaining control bits select both simulated pads. The [short trace](../analysis/redirect/r1-overlay/short/trace.log) verifies the hidden choices through the next menu. Continued play here follows the static control path.

The boundary routine's surprising Y accesses match the literal instructions. Some statistics and motion ratings retain tentative names. The three unknown inventory entries remain explained and unmapped because the adapter cannot represent uploaded code. This review accepts current-source readability only. The machine-readable final rebuild and reading-copy result is in audit.json.
