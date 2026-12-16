# Reviewed meanings and remaining limits

Current-source readability covers all classified pass002 source. These are reviewed limits, not omitted naming/commentary work. Pass001 meanings/history remain intact at `analysis/round-02/commentary-pass001-preserved/uncertainties.md`; its old structural-format leads were reconciled by the round-two disassembly review and this source pass.

The five former residual Unknown fragments are now user-directed Manual generic Data of unknown meaning at exactly [5729,5730), [12737,12740), [13158,13161), [74366,74367) and [114130,114131). Their respective CPU aliases are B0:$9651, B0:$B1B1, B0:$B356, B2:$A26E and B3:$BDC2. B0/B1/B2/B3 are 32 KiB views with effective physical 8 KiB slots [0,1,2,3], [4,5,6,7], [8,9,10,11], [12,13,14,15]. Legal opcode-shaped bytes and adjacent routines do not resolve ownership. The prior exact-byte/entry/producer/format review supplies no independent discriminator; no dead/unused claim or arbitrary-PC experiment is proposed. See `analysis/disassembly/round-02/review.md` and the residual primary/rejection records linked there.

CPU aliases, physical storage and runtime RAM/PPU addresses remain distinct. The explicit 23-byte upload origin at [223,246) is explained as stored program Data; installed RAM $0100 patches its call, switches banks and restores the caller bank. Unsupported uploaded-code execution views remain documented in `analysis/toolkit-issues.md`; no fictitious ROM execution alias was added. Mapper bank indices are the effective physical 8 KiB indices, not latch values.

RAM/game identities remain mechanical where the evidence permits only arithmetic or state roles. CounterValue/CounterDelta, EffectFlags60/EffectState65, SceneCounter1B, actor species, completion visuals and exact audio track/effect/instrument names are unresolved. Scratch WorkF0..WorkFF changes pointer, coordinate, rectangle and saved-index roles by caller. Title parser, name editor, ending command state and special-cave sprites reuse actor/map RAM; scoped aliases document those contexts. Ballistic actor/secondary states reuse tile/cache fields as velocity integers/fractions.

Bounded generic Data remains appropriate for encoded effect/music payloads, optional signed-coordinate bytes, primary animation/motion-shaped bytes, mixed object/effect/position containers, tile-action response arrays and mixed event/marker structures. Source explains inspected consumers, known record widths/termination and exact neighboring boundaries. Complete original stream grammars, all subarray partitions, original generators and selection of every physical member remain unresolved. The previously generic final 64-byte block now has an explicit consumer-backed sixteen-record special-cave sprite format; no new classification follows from this refinement.

Preserve these original mechanics in a port:

- Map-probe alternate entries use branch-on-nonzero and fall through when X wraps to zero. Valid coordinate contracts remain local; do not replace every such branch with an unconditional jump.
- Page/block upload loops wrap when their initial X count is zero. Their established callers supply nonzero counts.
- Local primary/secondary distance tests often choose a low-byte window from the high-byte sign, rather than normalizing arbitrary full-width distances. Some primary bound helpers allow a final step at equality.
- The action creator tests slots zero/one and otherwise uses slot two; caller capacity is part of that contract. Retiring an inventory action converts its position storage to screen coordinates in place before deactivation.
- Replay initializer B sets the pointer but retains the remaining-frame count, unlike initializer A. Ending text scheduling preincrements the queued PPU address before setting its pending flag.
- The HUD decimal builder at B3:$FCB8 writes ten payload bytes with queued count nine. The source retains and explains that behavior; it was not silently repaired.
- A 64-byte HUD attribute read spans 60 classified Data bytes and four following Code bytes. Several CHR upload footprints likewise include supported Code suffixes; read footprints do not grant exclusive Data ownership.

Quadrant tables hold terrain/action type codes, while metatile graphic records hold 4x4 nametable glyph layouts; both differ from two-bit-plane CHR pixel tiles. Camera effect families use stride four while consuming three value fields; the fourth byte role remains unresolved. These were source-meaning corrections, not changes to the frozen map.

No new structural redirect claim is required by these semantic limits. Whole-ROM classification remains 99.99%, and terminal editorial/archive acceptance remains separate and pending.

Round 3 resolves only physical [17069,17072) as the terrain result-two helper. Family boundaries, accepted handler return-stack contracts, a real result-two consumer and parallel bank-two helpers jointly support this role (analysis/disassembly/round-03/review.md). No actual caller or natural entry is established. This evidence does not resolve the five remaining fragments.

## Pass004 manual fallback

The nine bytes in five former Unknown ranges were designated generic Data solely under the user batch exception. No new structural evidence resolved their earlier ownership ambiguity. Prior rejections and exact-boundary reviews remain valid historical evidence; no unused/dead, natural-entry or execution claim follows. The current map has zero Unknown bytes, but evidence-backed classification remains 131079/131088 bytes; nine bytes are policy fallback. See analysis/manual-fallback-disassembly-handoff.md and analysis/coordinator-rejection-review.md.
