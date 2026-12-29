# Pass-002 to commentary

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

* R1-sprites verified. [6,7,14,15] $806F/$8074 and $80BF–D7 select directories at $8139 and $8674. Forward parsing matched every distinct pointer to 71 player and 164 actor records. $993B needs six tuples including Y at file $D963 before fill at $D964.
* R1-axis verified. [12,13,14,15] $855A–74 loads $8716 with X=1 and $86CA for X=0. $919F/$91AA route $17/$16 to $10/$11. $C117 resets the latch before horizontal then vertical $2005 writes. $16 wraps at 240. Swapped names on the original 76-byte columns.
* R1-spawn verified. [12,13,14,15] $AB22–AB97 handles delay, packed repeat and cap, repeat delay, variant and position. Simulating cursor progress yielded 11 lists from 12 pointers. Eight records from $AD20 require restart zero at file $1AD58. Fill begins $1AD59. [10,11,14,15] area 02 key 01 selects 11 at $9AE1–E3 and task 8 selects bank 6 $AB0F. Static case only.

Refresh all 634 entries against [pass-002](../../generated/pass-002/game.asm). New labels PlayerFrameParts, ActorFramePointers, ActorFrameParts and TimedSpawnRecords separate directories and records. Check revised SpriteTail and SceneTail extents. [Checks](verify.py), [ledger](../investigation.md), [byte-identical rebuild](../pass-002-verification.json). No toolkit issues found. Sort internal regions by offset for physical traversal as IDs 631–634 occur last in JSON.
