# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 · disassembly pass-001 · incomplete

ROM classification: 100.00% (131086 / 131088 bytes classified; 2 bytes unknown).

27,755 code and 103,331 non-code bytes across 933 evidence-bearing annotations. Unreviewed editorial quality. Sampled execution separately covers 3568 distinct physical opcode starts (7,287 bytes including operands, natural and patched combined). [Scenarios](scenarios.json) retain gains in lexical trace order, full inputs, snapshot recipes and results. [Trace helper](d1/api.py) uses zero retained detail, so dropped detail is expected. Aggregate drops zero and frame budgets completed. Natural title → map → horseback. Patched map stage selections reached submarine, aircraft, balloon, London, castle, boss fights and staff credits. No incoming leads. [Gameplay notes](gameplay.md). [Toolkit report](toolkit-issues.md) records NES-001, one suspected input documentation/API issue with working workaround.

[Baseline](baseline-verification.json) verified once. [Internal map](state.json) validated, [export](../maps/current.json) and [checkpoint](../maps/pass-001.json) rebuilt [byte identically](pass-001-verification.json), map SHA-256 19bb272ffc8ed648331396de71564bb9b57ad0cbf90e56a6f6edba761dd94c1b, ROM ccf653ae372207fdbf2b8fa95a442c164686adce82a8e49aecdd4cb51ad158d8. [Source](../generated/pass-001/game.asm).

8 KiB bank | code | data | classified | unknown
---|---:|---:|---:|---:
header | 0 | 16 | 16 | 0
0 | 0 | 8192 | 8192 | 0
1 | 0 | 8192 | 8192 | 0
2 | 0 | 8192 | 8192 | 0
3 | 0 | 8192 | 8192 | 0
4 | 0 | 8192 | 8192 | 0
5 | 0 | 8192 | 8192 | 0
6 | 0 | 8192 | 8192 | 0
7 | 0 | 8192 | 8192 | 0
8 | 1109 | 7083 | 8192 | 0
9 | 0 | 8192 | 8192 | 0
10 | 6267 | 1925 | 8192 | 0
11 | 0 | 8192 | 8192 | 0
12 | 6925 | 1267 | 8192 | 0
13 | 550 | 7642 | 8192 | 0
14 | 6972 | 1219 | 8191 | 1
15 | 5932 | 2259 | 8191 | 1

[Static traversal](d1/cfg.py), [region construction](d1/map1.py), [candidate and reference review](d1/map.log). Residuals physical 0x1C401 ($C3F1 RTS after unconditional tail jump) and 0x1FE20 ($FE10 zero after BCC in record parser). Redirect should test independent return-stub structure or adjacent helper variants for the first, and parser format versus intentional trap for the second. Neither isolated opcode nor vector alone settles the role. See [ledger](investigation.md).

### Evidence and handoff

- Mapper 2. Here page p means 16 KiB with effective [2p,2p+1,14,15], file base 16+16384p. Fixed code uses [null,null,14,15] where low slots immaterial. Hardware vectors point at valid startup, save/restore NMI and RTI contracts. Static-only discover_context reached 88 candidates, no diagnostics. Supplemented with bounded analysis.decode traversal of direct successors from vector, sampled and contract entries. $E9CF selects X by identity store and checks $BFFF, $E9CD restores page 6. Fixed calls into lower slots require independently identified entries, e.g. $D649–$D685 selects page 4 sound, $C627 wrappers and $D7B7 page 5, $D70D page 6. NMI saves and restores page. $84DE page 6 BEQ unconditionally follows $831B returning Z set, excludes indexed data at $84E0.
- Dispatch verification. Page 4 $9AD4 masks command nibble, paired pushes, X restoration then RTS. Page 5 $801B/$8035 index boss words, $92F9/$9480 and $98EF/$99A7 families dispatch using stage or $0601. Page 6 $8098/$99C1 families index object handlers. Each list matches adjacent first handler or change to repeated signed record data. Handlers use matching APU, $06xx scene or $03xx object contracts, common returns or tail continuations. No execution inferred from pointers, page 6 $9ABF zero pair not followed. Fixed $EC47 uses eight masked absolute entries. [Review](d1/map.log) shows original traversal collisions. Five branch-over-immediate BIT idioms use the longer view with inner instruction noted in evidence (page 5 $8288, $873C, $8CC2, $8D20 and fixed $CD84). Inner $8289 sampled in r22, so outer $8288 remains Static.
- Standalone contracts, static only unless sampled. Page 5 $8C47 coordinates coherent $06xx helpers, $904C consumes saved A and rounds half with carry, $90AA zero with carry complements nearby clear return. Page 6 $887E signed velocity into $9632, $9617 alternate pair negation, $961D preserves Y around $91AC via $9186. Fixed $C916 sets scratch constant, $CD00 and $D33D identical scroll additions, $D76B call/tail pair matches adjacent control paths, $D962 dual scroll latch clear, $DD8C loops $DC89 page lookup and scrolling, $E9E2/$EA09 banked PPU transfers. Intentional use unresolved. $C3F1 lacks even a second operation or demonstrated incoming branch, while $FE10 would BRK into RTI skipping the following AND opcode and resuming on its operand. Investigate encoded record limits and parallel reader routines before inferring purpose.
- Inspected patterned lower pages and residual gaps against code starts, indexed references and adjacent tables. Pattern transfer bounds use $EA3A/$EA5E and $E8ED. Mixed scene, sprite and sound blocks classify recurring non-code records without assuming precise internal partition. $94CF page 6 matches $9DEF. Remaining generic block references and exact physical extents are in the map. [Scripts](d1/) are provenance for this initial pass only, never rerun map construction over a populated store.

## Round 1 · redirect r1

[Plan](redirect/r1/plan.md), [primary comparisons](redirect/r1/results.txt), [exact residual ledger and rejection review](redirect/r1/handoff.md). Pass-001 unchanged. One Static guard proposed. Sound-tail byte remains ambiguous.

## Round 2 · disassembly pass-002 · incomplete

ROM classification: 100.00% (131087 / 131088 bytes classified; 1 bytes unknown).

27,756 code and 103,331 non-code bytes, 934 annotated regions. [Independent review](d2/handoff.md) verified R1-box-guard as Static BRK at 0x1FE20. R1-frame-return remains blocked at 0x1C401. [Leads](leads.json). All prior regions preserved. Reused [scenarios](scenarios.json), sampled execution unchanged at 3,568 starts and 7,287 instruction bytes. [NES-001](toolkit-issues.md) one suspected input issue, workaround available, no blockers. Commentary refresh pending.

[State](state.json) and [export](../maps/current.json) validated. [Checkpoint](../maps/pass-002.json) SHA-256 80f09cd5157f98f7a5af7465a86ac35da5c899b2cdaa39bba79cc4bb58066ab8. [Source](../generated/pass-002/game.asm) [byte-identical](pass-002-verification.json).

8 KiB bank | code | data | classified | unknown
---|---:|---:|---:|---:
header | 0 | 16 | 16 | 0
0 | 0 | 8192 | 8192 | 0
1 | 0 | 8192 | 8192 | 0
2 | 0 | 8192 | 8192 | 0
3 | 0 | 8192 | 8192 | 0
4 | 0 | 8192 | 8192 | 0
5 | 0 | 8192 | 8192 | 0
6 | 0 | 8192 | 8192 | 0
7 | 0 | 8192 | 8192 | 0
8 | 1109 | 7083 | 8192 | 0
9 | 0 | 8192 | 8192 | 0
10 | 6267 | 1925 | 8192 | 0
11 | 0 | 8192 | 8192 | 0
12 | 6925 | 1267 | 8192 | 0
13 | 550 | 7642 | 8192 | 0
14 | 6972 | 1219 | 8191 | 1
15 | 5933 | 2259 | 8192 | 0

## Round 2 · redirect r2 incomplete

[Pass-002 rejection review](redirect/r2/handoff.md). Compared all one-byte Static returns and new BRK against R1-frame-return. No independent return slot or affirmative data pattern at fixed $C3F1, 0x1C401, sole unknown. Empty proposal, no productive continuation identified. Coordinator review pending.

## Round 3 · disassembly pass-003

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

This map count includes one user-authorized batch exception. Independent structural support remains 131087 bytes (27756 code and 103331 non-code). Before editing, the internal state matched pass-002 byte for byte. Its exact physical complement including header was [[115713,1]] (decimal offset and length), within the ten-byte limit. The final complement is empty.

Only [0x1C401,0x1C402), decimal [115713,115714), byte $60 at fixed PRG bank 14 CPU $C3F1 [null,null,14,15], received generic Data via map.annotate, ID 935, Manual provenance, confidence 0, unknown meaning. The user expressly waived structural proof for this residual. R1-frame-return remains blocked on the merits. WaitFrame jumps away and the prior review could distinguish neither a residual RTS nor a spacer. No execution, data use or reachability inferred. No gameplay, new research or lead changes. Prior observations remain 3568 starts and 7287 bytes.

State and export passed validation and match checkpoint pass-003, SHA-256 d8ccd30334ec56f2fce9df0019c8b552877d3fd1187a2470a3ec15df840240e5. Only region 935 and the next ID differ from pass-002. Rebuild verified byte-identical. NES-001 remains unchanged.

8 KiB bank | code | non-code including exception | classified | unknown
---|---:|---:|---:|---:
header | 0 | 16 | 16 | 0
0 | 0 | 8192 | 8192 | 0
1 | 0 | 8192 | 8192 | 0
2 | 0 | 8192 | 8192 | 0
3 | 0 | 8192 | 8192 | 0
4 | 0 | 8192 | 8192 | 0
5 | 0 | 8192 | 8192 | 0
6 | 0 | 8192 | 8192 | 0
7 | 0 | 8192 | 8192 | 0
8 | 1109 | 7083 | 8192 | 0
9 | 0 | 8192 | 8192 | 0
10 | 6267 | 1925 | 8192 | 0
11 | 0 | 8192 | 8192 | 0
12 | 6925 | 1267 | 8192 | 0
13 | 550 | 7642 | 8192 | 0
14 | 6972 | 1220 | 8192 | 0
15 | 5933 | 2259 | 8192 | 0

[Prior review](redirect/r2/handoff.md) · [Checkpoint](../maps/pass-003.json) · [Verification](pass-003-verification.json) · [Toolkit issues](toolkit-issues.md)
[Disassembly handoff](d3/handoff.md)
