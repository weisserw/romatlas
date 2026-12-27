# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 complete for pass-001

Reviewed 1,189 regions with 1,780 units across the entire 262,160-byte image. These include 23,904 instructions in 52,146 bytes of code, 192,447 classified non-code bytes and 16 explained unknown intervals totaling 17,567 bytes. No classified range deferred. The unit inventory splits routines at the original physical region boundaries. Editorial acceptance is pending.

The source now names controller, mapper, IRQ, audio, scene, actor, scroll and display state. It exposes all 26 inline handler arrays as words. Examples include LoadRoom and its thirteen-byte records, ExpandMapCell and its two-row cache writes, SuspendScene and RestoreContinuation, and the four directional spawn scans. Mechanical names cover the less certain actor kinds, cutscene phases and palette fields. See [uncertainties](uncertainties.md) and [redirect questions](../analysis/c1/handoff.md).

The first annotated build exposed a relocatable address for a skipped sprite pair. Adding its bank 6 CPU origin resolved the discrepancy. Subsequent fresh toolkit verification succeeded byte-identically, including the final [verification](verification.json). The reading copy was refreshed. All review locations and unit extents were checked against the edited source and region scaffold. The map and input hashes remained unchanged. No toolkit issue identified, no editorial audit performed.
