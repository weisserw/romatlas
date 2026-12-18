# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

Round 1 active. Indexed every physical code start against the pass-001 graph in analysis/comments/index.py and match.py. Shared RAM dictionary and gameplay purpose notes through G0 ResumePlay are staged in analysis/comments. All scaffold ranges remain pending until integration. Next finish audio and unique page notes, then split common tails, bind data and branch destinations, verify, and refresh the reading copy.

## Round 1 handoff — pass-001

Full current-source readability review completed for [game.asm](source/game.asm). The [inventory](review.json) retains all 609 scaffold regions with source references and 1,930 reviewed units. All 52,446 code bytes, 56,474 data bytes, 475 text bytes, 21,692 padding bytes and 32,768 pattern bytes are covered. The remaining unknown byte has a boundary note. No classified ranges are deferred. The editorial gate remains pending.

The review followed physical windows and relocated copies through their own dispatchers. It covers frame synchronization, bank switching, screen and demo states, terrain and actor slots, collision probes, light tests, the final encounter, BCD displays, sprite layout, PPU streams and audio. Examples include [strip assembly](source/game.asm#L1074), [shot timing](source/game.asm#L5972), [effect priority](source/game.asm#L8930) and [encounter contact](source/game.asm#L25806). Multi-path joins were checked for a shared action, including the guard returns before the strip builders. Hardware writes, RAM fields, inline tables and indexed reads use symbols. Shared scratch is named by common use. Two short unexplained tables retain boundary notes. See [uncertainties](uncertainties.md).

The [section inspection](../analysis/comments/maps.py) checked all 71, 26 and 30 map pointers in G0–2. Every distinct stream ends on a sixteen-column boundary using the encoded run lengths. Secondary frame pointers and geometry precede the G0/G1 strips and lie among G2 actor handlers. The source is authoritative. The local analysis scripts capture first-pass work and should not be replayed over later edits.

Integrated and revised batches rebuilt byte-identically. Fresh [verification](verification.json) matched all 163,856 bytes with SHA-256 f62529ff98015d8feb6b7288200a4d8a3acfd2fbcbb90ce0b4a6379be342f38a. The [reading copy](reading-after.asm) was refreshed and checked against the complete source. Frozen map and state still match the workspace, and source locations and unit bounds passed the [local checks](../analysis/comments/validate.py). No toolkit issue surfaced. Only R1-883D remains for redirect. No new leads or classification changes.

## Final acceptance — pass-001

[Editorial review](editorial-audit.md) completed after redirect. The [audit](audit.json) passed 609 regions and 1,930 units, rebuilt the revised [source](source/game.asm) byte-identically and refreshed the [reading copy](reading-after.asm). One structural unknown remains. The earlier pending status describes the phase handoff before acceptance.
