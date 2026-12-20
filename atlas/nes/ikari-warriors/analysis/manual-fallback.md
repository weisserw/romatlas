# Ikari Warriors manual classification exception

Pass-002 left exactly two one-byte gaps in the physical file including the 16-byte header. The user explicitly authorized a batch exception to structural proof only for decimal [offset, length] pairs `[[116952,1],[126132,1]]`. Pass-003 records both via `map.annotate` as unlabeled generic Data with Manual provenance and confidence 0. Meaning remains unknown.

|Physical byte|PRG bank|CPU|Why the neighboring structure does not settle the role|
|---|---|---|---|
|116952 (0x1C8D8)|14|$C8C8|The heading mask limits the eight direction pairs to $C8B8 through $C8C7. The next routine begins at $C8C9.|
|126132 (0x1ECB4)|15|$ECA4|The map row loop branches to its return at $ECA3. The lookup words start at $ECA5.|

Both bytes are $60. Spare data and a retained RTS remain plausible at each site. The [fixed-bank review](redirect/r2-fixed/handoff.md) explains why the known readers and control flow do not distinguish them. No execution, reachability or padding claim follows.

The [current map](../maps/current.json) preserves all 499 earlier regions covering 131086 bytes with structural evidence. The two Manual entries bring mapped coverage to 131088 bytes. See the [final handoff](progress.md), [redirect closure](redirect/r3-closure/handoff.md) and [editorial review](../commentary/editorial-audit.md).
