# Archive repair after pass 003

The archive recipe could not reference ten quoted staff credits because the
generated baseline did not contain those string tokens. Each line now uses
one local image slice including its terminator. The ten labels, page order,
pointer expressions, and source line numbers are unchanged. The original
assembly, reading copy, verification records and archive options are preserved
locally under analysis/archive-repair-backups/. The options add this report
and retain the game profile and all previous document selections.

## Range review

Only the ten directives on alternate lines from 10824 through 10842 in
game.asm changed. I checked all ten slice starts against the split pointers
in PRG banks 10 and 11 and compared each slice with its previous ASCII text
and final delimiter. Together they cover file offsets $15C49 through $15CDB
inclusive, exactly the 147 bytes of Text in region 1043. The printer begins
immediately afterward. The review inventory and frozen baselines are unchanged.

The new game.asm SHA-256 is
ce5ab968d9dfa62de6c1d5dcdbde47d246f1685681634f1d83b3e0d45fe307a7.
Earlier progress entries describe the pre-repair assembly.

## Verification and limits

The strict commentary audit passed for 1,054 regions and 1,503 units,
refreshed the reading copy and rebuilt all 393,232 bytes identically.
The disposable archive passed exact source restoration and a second
byte comparison against the original ROM. It reported editorial completion
with no pending reviews. Reading the credit text now
requires the local image. This repair adds no gameplay observations.
Only the first page and skip were observed on the title route, and
season entry remains based on static analysis as recorded in uncertainties.md.
