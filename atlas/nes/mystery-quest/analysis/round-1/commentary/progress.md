# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 completed on pass-001

Review covers physical [0,65552) including a note for the one unresolved byte. All 532 scaffold entries and 1007 units have source references in review.json. Units split across observed/static boundaries retain their common names. The 8169 primary instructions and 50 supported overlapping starts are covered. No classified interval deferred. Header, PRG, vectors and all four CHR banks are included. The editorial audit remains pending.

The source names shared RAM, hardware, frame phases, actor fields, control-flow targets and constants. Examples in source/game.asm include StoreInlineWord at line 1495, signed movement at 2375, direction selection at 6582, column dispatch at 9934 and world data at 13095. Dispatch tables use symbolic words and BIT operands retain alternate labels. Local binary slices preserve graphics and grouped records with explanations beside them. The assembly and review inventory are authoritative. The round-one scripts and notes under analysis are historical construction aids and should not be rerun over subsequent work.

Verification and reading copy refreshed after the edits. [Report](verification.json) confirms a byte-identical build against ROM SHA-256 36dc0c95e7330728476d4a5b41bce76d813e3293e4612fcbb19c0ae3136a6968. Source SHA-256 66d86a7d89180f6f3e0897f662357a8005e3db4f85688c985da58289a2cbc006. Frozen references and current state/map all hash to 420ba9cd83ed18d2e538d9dd9ffecc357e133cf4337944105431a3e11afd398a. [Reading copy](reading-after.asm) and [uncertainties](uncertainties.md). No toolkit issues found.

## Final editorial acceptance after r1-column

Unchanged pass-001. [Audit](audit.json) passed, with 532 regions, 1007 units, byte-identical verification and refreshed [reading copy](reading-after.asm). Final game.asm SHA-256 6101e073aa6025da31e64a07a7216bb23d4faf0a702634945ef710c21af52b45. Source line numbers retained for existing references. Checked numeric suffixes, which describe phase moduli and CHR banks. Clarified split timing, edge probes, palette packing and the different exit tests for drawing and removing linked pieces. Added shared root and shot type constants and scoped the winged figure to the edited area-nine run. No deferred editorial ranges or toolkit issues found. Classification remains incomplete at file [15087,15088), PRG1 CPU $BADF. See [redirect evidence](../analysis/redirect/r1-column/review.md).
