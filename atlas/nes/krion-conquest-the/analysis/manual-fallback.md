# Pass-003 classification exception

The user explicitly authorized generic Data with Manual provenance for the entire pass-002 unknown complement, limited to decimal physical [offset,length] pairs [[46658,1],[73742,1]] including the iNES header. Both bytes are $60. The [rejection review](redirect/r2-tails/review.md) still applies.

|File interval|PRG bank and CPU view|Why the role remains unknown|
|---|---|---|
|[46658,46659)|5 at $9632|The preceding jump transfers control to DrawBouncers without pushing a return address. The next routine has a separate entry.|
|[73742,73743)|8 at $BFFE|The station selector wraps after twelve coordinate pairs, before this byte. The terminal $FF follows it.|

Either byte could be a separate RTS or residual data. The exception supplies no evidence of execution, reachability, or data format. The map records each as one byte with confidence 0.5 and no semantic label. The 1,444 previous regions remain unchanged.

The resulting 262,160 mapped bytes comprise 47,409 code bytes, 214,749 other bytes classified from evidence and two manual assignments. The [progress record](progress.md) describes verification and the [commentary notes](../commentary/uncertainties.md) preserve the remaining questions. The pass-003 map SHA-256 is `42aad6070195bf77042c9476fc73c66927dc6d44c977f9a2dbce41d3e2cb19c1`.
