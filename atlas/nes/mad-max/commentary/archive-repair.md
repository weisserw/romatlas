# Mad Max archive repair

The recipe builder could not reference the quoted starting-level prompt in the generated baseline. The same spelling occurred in 33 other ASCII records. The original annotated assembly and pre-repair verification records are preserved locally in analysis/archive-repair-backups/.

In game.asm, 34 single-line byte directives now express the characters in hex. Short comments identify the menu, defeat, shop, arena and password records. The coordinate directives retain their column and row annotations. No labels, instructions, line numbers, review entries, assets or frozen inputs changed. The document selection adds this report and retains the existing game profile and prior findings.

## Verification

Compared every changed directive with its original ASCII encoding. All 756 bytes match, including spacing, punctuation, 33 zero terminators and the unterminated five-record password table. All other lines match the backup. The strict commentary audit accepted 1,220 regions and 1,694 units, refreshed the reading copy and rebuilt all 262,160 bytes identically. The audited game.asm SHA-256 is 107585ef8e6697587aca1faa6482510a80b8f3f508413dcc18eaa2d390f3bc75. Earlier handoffs describe the pre-repair source.

The disposable archive probe passed. It restored the edited source tree exactly, rebuilt the ROM byte-identically and confirmed complete editorial review. These checks establish fidelity only. The four zero-confidence Manual Data assignments and other limits in uncertainties.md remain unresolved.
