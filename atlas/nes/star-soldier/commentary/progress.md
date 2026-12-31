# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 · pass-001 commentary complete

All 191 entries and 304 units in [review.json](review.json) reviewed, including
one explained unknown. The physical inventory covers 65,552 bytes. The current
source includes 6,443 instructions (13,143 bytes), 52,408 classified non-code
bytes and the one-byte gap. No classified readability ranges deferred.
Fixed 8 KiB PRG views [0,1,2,3] and four selectable CHR banks preserved. The
map and analysis state still match the frozen inputs. Final editorial audit
remains pending.

Replaced generated region names and numeric branch destinations throughout,
named parallel object fields and handler-specific aliases, and decoded the
address directories for the indirect dispatchers and vectors. Documented all
binary regions beside their references. The [reading copy](reading-after.asm)
was checked for long paths, sibling handlers, field reuse and compressed
formats. Representative locations in [source/game.asm](source/game.asm)
are two lines earlier than in the reading copy.

- [Enemy script](source/game.asm#L2157) and [wave selection](source/game.asm#L4065)
  show flag expansion, the command cursor, rank tests, barriers, header fields
  and timed versus grouped allocation. [Fire gate](source/game.asm#L4516)
  explains the extra stack unwind.
- [Queued update](source/game.asm#L5256) and [attribute merge](source/game.asm#L6430)
  follow a shot's cell to the ring and two-bit palette replacement. Review
  exposed the conditional transfer that always continues into the tile writer.
  Updated that path and [its sibling](source/game.asm#L6702).
- [Row expansion](source/game.asm#L7398) explains each repeat range,
  exact-width contract and the saved input cursor. [Sprite expansion](source/game.asm#L7711)
  follows the layout word and column ordering through OAM cursor wrap.
- [Music dispatch](source/game.asm#L9304) and [period conversion](source/game.asm#L9428)
  explain synthetic return addresses, voice state and pitch arithmetic.

[Verification](verification.json) succeeded with a byte-identical rebuild,
SHA-256 6fd48101b3aa4b5968922a9638eb4d77fd461c5e172fa74aac0b0de48ab57ff4.
An intermediate duplicate alias and conflicting scratch assignment were
corrected before this fresh verification and reading-copy refresh. No toolkit
issues found. Local annotation records under analysis/c1 describe this pass
only. Preserve the maintained assembly as the authoritative source.

**Redirect handoff** — [C1-return](uncertainties.md) adds a comparison at
file $1AB6–$1ABC for the sole unknown at $2A35 ($AA25, PRG 1).
Investigate the transfer pattern and synthesized returns. The earlier
[D1-Return](../analysis/investigation.md) already tested contiguous pointers
and sampled execution. No ready classification proposed and no other
unresolved structural ranges. [Lead history](../analysis/leads.json) remains
with redirect. This phase used static source review and prior gameplay
evidence, with no new gameplay claims.

## Final acceptance · pass-001

[Editorial review](editorial-audit.md) and [audit](audit.json) passed, including all 191 entries, 304 units, refreshed reading copy and identical rebuild. One byte remains unknown. See the [redirect conclusion](../analysis/redirect/r1-return/handoff.md).

## Round 2 · pass-002 final acceptance

Saved the complete [pass-001 commentary](../analysis/round-1/commentary/) before preparing pass-002. Frozen inputs match the current map and analysis state. Reused 190 unchanged regions after comparing spans, evidence, generated source and assets. Reviewed region 191 as [unlabeled Manual Data](source/game.asm#L7674) under the user exception for [[10805,1]] alone. The possible RTS remains unresolved. [R1-return](../analysis/redirect/r1-return/handoff.md) exhausted C1-return. No new leads or deferred readability work.

[Audit](audit.json) passed for all 191 regions and 304 units. All 65,552 bytes covered, including 13,143 code, 52,408 Static non-code and one Manual byte. [Verification](verification.json) was byte-identical. The refreshed [reading copy](reading-after.asm) explains the ship palette and cover masks (7594), frame expansion and OAM wrap (7711), row decoding (7398) and music dispatch (9304). See [editorial checks](editorial-audit.md) and [remaining semantic limits](uncertainties.md). No toolkit issues.
