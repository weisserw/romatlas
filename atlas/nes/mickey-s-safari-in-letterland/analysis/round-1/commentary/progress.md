# Round 1 commentary, pass-001b

Current-source readability complete. [Source](source/game.asm), [symbols](source/symbols.inc), [reading copy](reading-after.asm), [inventory](review.json). All 744 classified regions reviewed, including 9,704 instruction starts in PRG banks 9 through 15. Three additional unknown boundaries have separate notes. No deferred classified ranges. The inventory has 997 physical segments covering 555 named units, with routines split at evidence boundaries. Editorial acceptance remains pending.

The state, frame, actor, player, audio and tile dispatch tables now identify their destinations directly. For example the same upper CPU entry calls TickAudio with bank 13 and ControlPlayer with bank 11. RunShelfSequence checks six difficulty limits after the three callbacks. ResolveMetatile explains the four-by-four cell layout and ReadAudioCommand explains phrase control. Named RAM arrays distinguish fixed-point actor fields, movement, queue, mapping and sound state. Work pairs retain shared names where their use changes. Numeric literals remain for arithmetic, local counts and values without stable meanings.

Reviewed the [instruction ledger](../analysis/round1.lst), [investigation](../analysis/investigation.md), [gameplay](../analysis/gameplay.md) and local dispatch bytes against the frozen listing. [Uncertainties](uncertainties.md) include redirect checks. The analysis scripts and note lists are historical inputs tied to this particular baseline. Preserve the edited source independently and do not replay those scripts on later work.

Fresh [verification](verification.json) passed byte-identical with SHA256 292268616129d7984ca883cb0adf6dbacc6928472e5ea954dad10e8e775c4ce0. Reading copy refreshed afterward. Checked inventory segment lengths, source line bounds and symbolic destinations. No final audit run. No structural annotation changes.

## Final acceptance after round 1 redirect

[Audit](audit.json) passed on pass-001b with all 747 regions and 1,031 physical unit records covering 589 named units. Fresh verification matched the original SHA256 above and the [reading copy](reading-after.asm) includes the revised scripts. The address-name check passed. The audit supersedes the initial inventory counts above.

Reviewed the [redirect findings](../analysis/redirect/r1/review.md), checked physical unit coverage, corrected scanline and predicate ordinals and named script branches, native calls and direct installation IDs. Revised the camera pan, visibility and gravity helpers. The [new include](source/stage-resources.asm) separates eight directory groups, 26 actor streams and their pointer list. The three boundary notes and [interpretation limits](uncertainties.md) now reflect the rejection evidence and artificial routes. No outstanding classified-source editorial work identified. Structural classification remains incomplete by three bytes.
