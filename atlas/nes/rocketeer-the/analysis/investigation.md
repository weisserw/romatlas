# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Pass 001 · classification incomplete

ROM classification: 100.00% (262158 / 262160 bytes classified; 2 bytes unknown).

[Internal state](state.json), [frozen map](../maps/pass-001.json), [source](../generated/pass-001/game.asm), [verification](pass-001-verification.json). map.validate passed. Checkpoint pass-001 validated and rebuilt byte-identical, SHA-256 af9cc1eec0cc7f05979228f58ea8866715fe7267604143518aab41e5d96bf6f7. Map SHA-256 8a6127ee01b7a52bd5161321edfb4a1916d24460c8f4b5de32995a5443b6dc0b. 35,282 code, 106,972 other data, 116,465 image and 3,439 text bytes. All 1,037 regions carry evidence, 185 labels. Commentary and editorial review pending. No input lead IDs. [Toolkit issues](toolkit-issues.md) · no toolkit issues found.

Only unknowns (physical, inclusive) are $38010 and $3E5E4. Bank pair 28/29 starts with EA immediately before the JMP table at $8001. Other switched banks begin FF before their own $8001 content. The shared one-byte reservation supports an alignment hypothesis but EA also falls through into a valid entry as NOP and no caller or consumer distinguishes the roles. Fixed $E5D4 is 60 after an unconditional jump to $E654 and before $E5D5. No discovered inbound edge, table or coherent separate contract for a return stub. Redirect can compare bank-front layout and check address-taking and analogous tail-merged routines. Neither isolated opcode nor lack of execution settles these.
 
[Routes and evidence](scenarios.json), [gameplay notes](gameplay.md), [candidate builder](pass1/build.py) and [CFG](pass1/graph.py). Execution is separate. 3284 distinct physical ROM opcode starts across saved windows, 1836 in unmodified routes. The map records 3257 observed starts at freeze. Later credits captures can also intersect Static regions. Trace detail omitted by design, no aggregate drops. RAM trampoline fetches excluded. [Coverage](pass1/coverage.json) lists physical ROM starts and incremental gains per trace in comparison order.

|8 KiB PRG |Code|Data incl. image and text|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|0|925|7267|8192|0|
|1|122|8070|8192|0|
|2|0|8192|8192|0|
|3|122|8070|8192|0|
|4|0|8192|8192|0|
|5|122|8070|8192|0|
|6|0|8192|8192|0|
|7|122|8070|8192|0|
|8|0|8192|8192|0|
|9|122|8070|8192|0|
|10|0|8192|8192|0|
|11|122|8070|8192|0|
|12|0|8192|8192|0|
|13|122|8070|8192|0|
|14|0|8192|8192|0|
|15|122|8070|8192|0|
|16|0|8192|8192|0|
|17|122|8070|8192|0|
|18|0|8192|8192|0|
|19|122|8070|8192|0|
|20|0|8192|8192|0|
|21|122|8070|8192|0|
|22|0|8192|8192|0|
|23|122|8070|8192|0|
|24|0|8192|8192|0|
|25|122|8070|8192|0|
|26|2654|5538|8192|0|
|27|5803|2389|8192|0|
|28|7616|575|8191|1|
|29|7560|632|8192|0|
|30|2475|5717|8192|0|
|31|6663|1528|8191|1|

### Structural evidence · pass 001

All addresses below are CPU hex unless physical is stated. Bank numbers in this explanation are 16 KiB selectors. The actual map views use physical 8 KiB pairs. Reproducible analysis scripts, scenarios, aggregate contexts, frames and logs are in [pass1](pass1/). No prior leads or prior region assertions to inherit. [Apply log](pass1/apply.log) reflects the single pass from initialized empty state. Scripts importing rpc.py start a server. Do not reapply an empty-state builder to a populated map.

- Reset and NMI vectors at physical 4000A..4000F. FFA2 resets MMC1, serially sets control 0E and selects 0F via FF80. Reset pair 0,1,30,31 becomes 30,31,30,31. See reset.cov. C003 clears RAM and enables NMI at C000. All 16 final 128-byte blocks compare identical including vectors, instruction positions, five serial writes and C003 handoff. Mirror aliases are structural only (a control reset may switch out a mirror before it completes). Fixed paths leave low slots unspecified while their contexts vary, per-fetch slots are preserved in the cov files.
- disc.py starts the bounded static vector traversal. graph.py extends verified candidates by custom branch, call and tail-jump traversal using official lengths, with direct JSR returns checked against gaps and no instruction overlaps. No low-slot call from fixed code uses the previous low-bank selection by default. D124, D22B and D3C3 select bank E's actor jump interface. D3BB selects D for B280. FC71, D3FF and D42E select zero for audio. Audio dispatch uses 28 low bytes then 28 high bytes after CPY #1C. Actor dispatch checks ID below 4D at 805B and writes JMP to RAM 03FC plus two bytes from 8094. Only the ROM handler bodies with coherent branches, slot access and returns are classified from this dispatch. FEF7 in bank F activates D and uses the script selector from D185. $BB/$BD mask to $3B/$3D and index two words after the JMPs at 8C26. No A83D fallthrough because BNE A830 and BEQ A828 exhaust both outcomes without changing flags. Audio and scene tables terminate at directly corroborated consumer bounds.
- Additional static entries with no natural-use assertion in D are the paired wait-then-render wrappers ADA6/ADB3 and AE6F unpacking a five-byte sprite tuple into 0300..0304 for FECE. B72C and B839 repeat the exact axis calls B2E9 and B2FB beside the clamped paths and feed matching high/low coordinate writes. In E, 9A82 jumps to common per-slot A3BA (numerous sibling tails), AAA4 sets state and delay then calls B425 and joins the slot logic. B8BF/B944 enforce visibility and OAM budget, draw related multi-sprite layouts or branch to DA6E. In F, D986 resolves sprite pairs then advances OAM count, F076 requests a display update via 03FA (consumed at FA4E), FA79 handles 04F8 and PPUCTRL mirroring, FBB6/FBC2/FBCF are the matching frame wait and render wrappers, FC8E stops the audio driver and APU together. These contracts are stronger than bare valid decoding. No standalone 60 extension inferred. Independent review of these statically supported paths is welcome.
- Resource directory E001..E29C slices have stride four, cross-checked at loads of the bank byte and source word. The stage count follows from 00..14 in the script and repeated 21-entry consumers. The map and music blocks have non-instruction index arrays, repeated streams, references and independently neighboring resource starts. Individual stream semantics and layout subdivisions are not assumed. pack.py and build.py check the E394 high/low nibble protocol, count and literal modes, aligned zero ending, typed scene destinations, FF terminators and adjacency. Placement directories have a first relative offset divisible by three, then each stored offset equals table size plus five times the cumulative record index. A per-entry length interpretation failed, matching F6E1..F70D where the index initializes 03E7. Fixed DAE8 sprite directory ascends through the C05D data and precedes 32 planar tile patterns. Other constants were screened for actual operand references, text and repeated non-code patterns between bounded routines. Preserve data classification independently of exact field or game meanings.
- Gameplay reached distinct chapters, aircraft attack, later hazards, villain fall, rescue, kiss and [staff credits](pass1/roll6.png). Stage cursor from m6 advanced according to D190 and D19D with scenes skipped. [First ending attempt](pass1/end.log) did not advance because 07ED was 4. The [revised trial](pass1/finish.log) made the D301/FC8A idle test pass. Credits timer 15 shortened to 2 before iterations 3,4,5,6 (zero based, slots 26,27,30,31). Credits observations postdate freeze and add 27 starts in already classified paths. No hardware, full execution or natural late-game reachability claim.

## Round 2 · disassembly

[Pass-002 conclusions, lead status and per-bank counts](manual-fallback.md). User-authorized Manual Data at physical $38010 and $3E5E4 only. Both hypotheses remain blocked. 262158 evidence-backed bytes, 2 exceptions, 0 unknown. [Verified byte-identical](pass-002-verification.json).
