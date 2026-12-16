# Commentary questions for pass-002

The [previous four questions](../analysis/round-1/commentary/uncertainties.md) now have structural answers. R1-03 accounts for demo timing and the complete bank 17 replica routines. R1-04 supplies the bank 12 secondary actor lists. R1-06 identifies the area selector. R1-07 accounts for the world handlers. The [redirect handoff](../analysis/redirect/r01a/handoff.md) records the controls, artificial probes and boundaries. The appearance of a selector in a directory alone does not prove natural use.

## R1-09

File offsets include the header. Ends are exclusive. The [seven intervals](../analysis/pass2-gaps.json) remain unknown. No changes to the map are proposed here.

* **Bank 9, $13E21–$13E27.** The end of the fourth demo fixes the near boundary. The six bytes match two partial branch paths at bank 17 $DE11. Their relative destinations fall in controller records in the bank 9 view. Compare the full bank 17 flow with any independent evidence of a different mapping or an explicit copied region boundary. Matching the six bytes establishes neither a callable local routine nor an unrelated data record.
* **$007F0, $1C07D, $20C03, $21231, $23B18 and $3D00B, one byte each.** Each follows an unconditional transfer. At $0076F a similar return has a supporting branch. The six unresolved cases lack that edge. Check for independently indexed targets or a consistently delimited sequence of such endings before extending the preceding routine. The nearby data at $21232 and $23B19 constrains the far boundary without determining the role of the isolated byte.

## Limits on names

Repeated state handlers are named for one representative type and state. Animation, collision, camera and timing operations are often clearer than the depicted character or scene. In particular the actor families do not identify a named boss. The view tasks reuse object arrays and many other modes reuse the same workspace. The bank 9 suffix can be read as a copy of bank 17 without assuming equivalent companion pages. Selected arena and ending observations followed RAM edits.

Direct indexed reads, displaced bases, repeated cells and surrounding transitions are documented in the [physical ledger](../analysis/redirect/r01a/ledger.json) and [review](../analysis/review2.py). Some display, sprite, text, sound and map records still have uncertain internal subdivisions. Indexed operand aliases identify the use visible in that calling bank. They do not establish a maximum valid index or an exact physical extent.
