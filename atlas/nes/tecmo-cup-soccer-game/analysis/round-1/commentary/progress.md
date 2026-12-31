# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

### Round 1 working record

Prepared on pass-001. Local stage notes in stages now span all sixteen PRG banks. RAM aliases are in ram. Still integrating and inspecting labels, data, reading copy and review inventory for all regions (physical 0 through 262159). Continue commentary before any handoff.

### Round 1 handoff, pass-001

Current-source commentary is complete. The working record above is superseded. All 1,145 scaffold entries were reviewed, including six explicit unclassified gaps. No classified ranges are deferred. [Inventory](review.json) records physical units and source positions. It retains the original evidence, execution views and pending final editorial audit. The inspected [reading copy](reading-after.asm) follows [local assembly](source/game.asm) with two introductory lines. Keep this source local. The auxiliary edit scripts and notes are historical work for this baseline. Do not rerun them over a later source tree.

Scope covers 37,403 code bytes and 224,746 other classified bytes including the iNES header, sixteen physical PRG banks and 32 CHR pages. Helpers distinguish fixed and switchable entries, modes with overlapping RAM, actor fields and both starts of each BIT skip. Inline destination words and queued list pointers are assembled by name. Code labels intentionally span adjacent evidence records where fetch provenance changes inside one routine.

Representative checks in source/game.asm included the stacked dispatch at [1514](source/game.asm#L1514), the action selection at [2438](source/game.asm#L2438) and challenge arithmetic at [2951](source/game.asm#L2951), the two differently bounded reserve loops at [12488](source/game.asm#L12488), the sound command and duration reader at [13270](source/game.asm#L13270), background expansion at [13746](source/game.asm#L13746), sprite columns at [15610](source/game.asm#L15610), panel compression at [17773](source/game.asm#L17773) and the cast roll at [18233](source/game.asm#L18233). The review refined the timed ending's caption holds and state-six repeat at [20343](source/game.asm#L20343), carry-sensitive font gaps and the biased memo buffer at [23443](source/game.asm#L23443), standings accumulation and ranking at [23839](source/game.asm#L23839) and [24426](source/game.asm#L24426), and stage changes and saturating awards at [25137](source/game.asm#L25137).

[Uncertainties](uncertainties.md) documents unconfirmed interpretations and all 11 unknown bytes for redirect. Classification and replay evidence remain as in D1. No gameplay evidence was added in commentary. Confirmed baseline and state hashes agree with maps/current.json and analysis/state.json. Fresh commentary verify succeeded byte for byte with input SHA-256 a8f1547feb640c1e4dfef299da8c70e441783f0d50a40ee7dedaf722d3f83e9a and source SHA-256 62d20ae58318c144fbe9c7020dc1de455d1d6c1fa7385f841c8d37a544716af1. See [verification](verification.json). Commentary read refreshed reading-after.asm. No audit or archive work performed. [Toolkit report](../analysis/toolkit-issues.md) records no toolkit issues found.
