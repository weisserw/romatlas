# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1, pass-001

Current-source readability complete. Reviewed 854 scaffold ranges including 34 unresolved gaps, 1007 units, 11241 instructions and 1524 named control blocks across all physical banks. No pending classified ranges. See [source](source/game.asm), [review](review.json) and [reading copy](reading-after.asm). Fresh [verification](verification.json) byte-identical to afda30988122a01a42016999503efc3b1609cc2af739a1a8fe57c14e0b3f1321, source SHA256 2fb0eb09e2db982ee95a3585553ccbd703807e4d65b8a5c0148ecfea77cad3cc. Final editorial audit pending.

Named control-flow targets, RAM, record fields, mapper ports, banked directories, masks, queue operations and selectors. Shared scratch has several context-specific names. Plain counts, literals and unconfirmed immediate meanings remain numeric. ReadMapCell explains counted horizontal runs and event changes. ScheduleAction explains how random placement determines combat order. SaveFile and CheckFile cover the four copies, signature, additive checksum and repair. SoundInterrupt and MixAudio explain deferred playback and voice priority. Data notes distinguish structures with established consumers from mixed blocks with unconfirmed subdivisions. The generated labels are local to this source and are not claims of execution.

See [C1–C5](uncertainties.md) for structural questions, especially menu descriptors and alternate helper entries. The game meanings of several scripted status bits, individual allies, item codes and mixed graphics or sound subranges remain tentative. No structural changes or new execution claims. The pass-specific local editing material in ../analysis/r1/editor is tied to this exact baseline and must not regenerate later source.
