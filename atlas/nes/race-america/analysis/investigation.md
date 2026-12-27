# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

### Round 1 disassembly • pass-001b • incomplete

Race America US NES MMC1. No incoming leads, no prior classifications. Verified baseline once, map 1623e1e3034b5ff64e0653f8beec6ddcd584773d22648558b1b52fea9c525e21. Initial classified checkpoint pass-001 matched bytes (249166 classified, 12994 unknown). [Preliminary gaps](d1/preliminary-gaps.txt) exposed contiguous sound effects, race callback families and data extensions. Final [pass-001b verification](pass-001b-verification.json) after map.validate, map.save, map.export, stock validation and generation confirmed identical SHA-256 210ebd9ddf4134926301ebf539ee20abc805255cd681747f3f73abfe831e2dd3. [Map](../maps/pass-001b.json), [source](../generated/pass-001b/game.asm), [exact inclusive gaps](d1/gaps.txt). Internal state analysis/state.json matches current export content. All regions have evidence, 44 labels. Full commentary and editorial review outstanding.

#### Evidence and limits

- [Routes and milestones](scenarios.json), [research](gameplay.md). Startup timeout retained separately [initial](d1/initial.json), 1036 opcode starts. Corrected generic input syntax to NES buttons array. Natural play through credits, opponent and naming, first drag and shifting gave 4558 physical opcode starts [natural](d1/natural.json). Assisted branches from play1/r2 changed $067D (leg), $0425 next state and $0426 bit 0 (transition at $CC84), with $0660 result mode and $065E winner where indicated. $8D17 shifts leg by four to address city strings, $F518 compares with 8. Denver/LA, snow, road controls, summary and endings visited. Checkpoint [r2](d1/r2.snapshot) local only. [Last aggregate](d1/last.json) 9023 unique physical opcode offsets across 259 traced frames, union with startup 9120. [Trace summary](d1/summarytrace.json) zero aggregate drops, all 2236277 detail events deliberately discarded, 12153 aggregate keys include artificial context distinctions. No edges taken across restores for inference. Last snow steering and two-player branch yielded 11 new keys apiece. Representative coverage only.
- Header, tile pattern ROM, vectors and page stubs checked. Power-on slots [0,1,14,15]. $FFFA words $CAC3/$FFF1/$CBB5 resolve to file $1CAD3/$20001/$1CBC5. Static analysis.discover_context from all three, 1000 limit, 28 candidates, no diagnostics. $9FFF store and calls stop propagation. [code.py](d1/code.py) uses toolkit opcode lengths to extend direct paths under stable 16 KiB pages (slots 2n,2n+1,14,15), fixed high slots for shared routines. $CD50 serial writes set PRG, NMI selects page 4 then restores $28 before callbacks, page 6 handles sound. $CCD4 maps $0424 through $F5AC pairs then reads page $8006+8j, stacking initializer minus one, $2A/$2C target NMI/main. Fixed wrappers and lower handlers examined with their switches. Direct calls into lower slots from fixed code require known page, no general assumption of page 0. Candidate collisions checked, complementary sign branches at $896E avoid indexed table. Observed comes only from matching effective opcode contexts, including artificial branches, independent of inferred static flow.
- [build.py](d1/build.py) preliminary and [more.py](d1/more.py) follow-on annotation recipes for historical inputs only, do not rerun on current state. Static confidence .96–.97. Gaps checked for indexed references, coherent alternate routines, repeated values, address series, text, patterned runs and isolated code islands (notably $B8AC via $E6FA). Generic data indicates non-code only. Extra structural support includes ($2E) APU callback dispatch, paired X=0/$19 paths, ordered shift handlers, $4012/$4013 indexed DMC writes, and duplicated reset code. No original layout or natural access implied.
- Redirect should inspect $1124 (isolated RTS), $ACDD–ACE1 and $1F54C–1F550 (opaque five-byte intervals after return before new routines), $180CC (RTS before $80BD words), $18211–215 (CMP #7/BNE +0/RTS, potential inert stub adjacent to APU constants). No clear reference or repeating family sufficient yet. At $182EF evaluate representing static BIT $0FA9 as primary across $182EF–F1 and documenting observed alternate LDA, retaining evidence, subject to map contract. [Toolkit report](toolkit-issues.md) NES-001, one missing feature affecting simultaneous alternate entries, no other blockers. No lead retries pending.
ROM classification: 99.99% (262142 / 262160 bytes classified; 18 bytes unknown).
1138 annotated regions. 20111 observed instruction bytes, 18366 static code bytes, 223665 data bytes.

|Bank|Code|Data|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG0|4998|3193|8191|1|
|PRG1|9|8183|8192|0|
|PRG2|6|8186|8192|0|
|PRG3|9|8183|8192|0|
|PRG4|6971|1221|8192|0|
|PRG5|5621|2566|8187|5|
|PRG6|6461|1731|8192|0|
|PRG7|1580|6612|8192|0|
|PRG8|3899|4293|8192|0|
|PRG9|202|7990|8192|0|
|PRG10|854|7338|8192|0|
|PRG11|9|8183|8192|0|
|PRG12|730|7455|8185|7|
|PRG13|1115|7077|8192|0|
|PRG14|4997|3195|8192|0|
|PRG15|1016|7171|8187|5|
|CHR0|0|8192|8192|0|
|CHR1|0|8192|8192|0|
|CHR2|0|8192|8192|0|
|CHR3|0|8192|8192|0|
|CHR4|0|8192|8192|0|
|CHR5|0|8192|8192|0|
|CHR6|0|8192|8192|0|
|CHR7|0|8192|8192|0|
|CHR8|0|8192|8192|0|
|CHR9|0|8192|8192|0|
|CHR10|0|8192|8192|0|
|CHR11|0|8192|8192|0|
|CHR12|0|8192|8192|0|
|CHR13|0|8192|8192|0|
|CHR14|0|8192|8192|0|
|CHR15|0|8192|8192|0|

### Round 1 redirect · pass-001b

[r1-contracts](redirect/r1-contracts/review.md) combines commentary's A/X descriptor references, the alternate modulator precedent, preset control flow, and an observed zero-distance branch to RTS. [Results](redirect/r1-contracts/results.txt) include all six residuals, indexed and encoded candidates, comparisons and saved hit counts. Five ready proposals and two blocked single returns in [leads](leads.json). No patch or new gameplay needed. No remaining actionable follow-up in this pass.

<a id="pass-002"></a>

### Round 2 disassembly · pass-002 · incomplete

Resumed pass-001b. [Static checks and annotation recipe](d2/apply.py) · [saved results](d2/checks.txt) · [redirect evidence and rejection review](redirect/r1-contracts/review.md) · [lead ledger](leads.json). Reused [routes](scenarios.json), [aggregate](d1/last.json) and prior commentary. No new gameplay or patches. Major states through assisted endings already visited, forcing a return or a preset would not resolve intent. All five ready claims verified Static, no unchanged retries. Sound page slots [12,13,14,15].

- **menu-descriptor** $1F54C–1F550 fixed bank 15, region 1140. $F50A sets A/X for $D2F7. Reads Y=0..4 give $BD1E, $16, $04, $FC. Page 0 frame pairs differ from page 5 FF. No extension.
- **drag-descriptor** $ACDD–ACE1 [4,5,14,15], region 1139. $9F11 passes $ACCD to the same prefix copy, CHR select and OAM initializer, yielding $B671, $08, $14, $A0. Frame pairs resemble page 5 showcase.
- **voice-return** $182D7 region 1141. Presets 11 and 12 both load four. Decrement before dispatch makes $60 the first level read from $82C4,X at X=3 for 11. Vector 12 enters it with a JSR return via ($2E), matching four other immediate returns. Natural selection unresolved.
- **envelope-bit** $182EF–182F1 region 1142. A=$FE/$20/$00 yields $00/$0F/$08. BIT preserves EOR result while BCS selects the embedded LDA, like the LDY skip at $A0CA. Prior 48 alternate LDA hits retained in evidence and old map. RTS stays Observed.
- **sound-compare-stub** $18211–18215 region 1143, moderate confidence .83. Masked phase and doubled amplitude cycle end at $8200. StopVoice also restores X=2 on fade. Seven gear offsets in each prior row cannot extend here. Effect 1 begins at $8206. CMP #7 directly feeds BNE +0 ending on RTS, like observed TYA/BEQ +0/RTS at $92F9 (36 branch hits). A separate parameter row would lack the cycle or a consumer and explain neither the flag test nor exact return boundary. Assume A and return stack only, no caller or timing purpose asserted.

[Residuals](d2/gaps.txt) unchanged in scope from redirect. **text-extra-return** $1124 ($9114 [0,1,14,15]) follows both text exits. Only matching word is in DMC material. **effect-extra-return** $180CC ($80BC [12,13,14,15]) follows a restore jump and precedes the explicitly indexed $80BD vectors. Each $60 could be a stand-alone return or literal. Other adjacent returns have branch or callback evidence. Neither gap supplies a multi-instruction idiom like CompareSeven. Both remain blocked pending discriminating control, storage or repeated layout evidence. No unchanged scans recommended.

[Map](../maps/pass-002.json) matches internal state and current export. map.validate, map.save, map.export and [checkpoint verification](pass-002-verification.json) succeeded. [Generated assembly](../generated/pass-002/game.asm) rebuilt byte-identically, SHA-256 210ebd9ddf4134926301ebf539ee20abc805255cd681747f3f73abfe831e2dd3. 38,484 code bytes. Primary Observed count decreases by two due to the BIT view. [Toolkit report](toolkit-issues.md) one missing feature NES-001, no blockers or new bugs. 21 GiB free, scratch 4 KiB. Full revised commentary and redirect next. Rounded percent does not establish completion.

ROM classification: 100.00% (262158 / 262160 bytes classified; 2 bytes unknown).
1143 annotated regions. 20109 observed instruction bytes, 18375 static code bytes, 223674 data bytes.

|Bank|Code|Data|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG0|4998|3193|8191|1|
|PRG1|9|8183|8192|0|
|PRG2|6|8186|8192|0|
|PRG3|9|8183|8192|0|
|PRG4|6971|1221|8192|0|
|PRG5|5621|2571|8192|0|
|PRG6|6461|1731|8192|0|
|PRG7|1580|6612|8192|0|
|PRG8|3899|4293|8192|0|
|PRG9|202|7990|8192|0|
|PRG10|854|7338|8192|0|
|PRG11|9|8183|8192|0|
|PRG12|737|7454|8191|1|
|PRG13|1115|7077|8192|0|
|PRG14|4997|3195|8192|0|
|PRG15|1016|7176|8192|0|
|CHR0|0|8192|8192|0|
|CHR1|0|8192|8192|0|
|CHR2|0|8192|8192|0|
|CHR3|0|8192|8192|0|
|CHR4|0|8192|8192|0|
|CHR5|0|8192|8192|0|
|CHR6|0|8192|8192|0|
|CHR7|0|8192|8192|0|
|CHR8|0|8192|8192|0|
|CHR9|0|8192|8192|0|
|CHR10|0|8192|8192|0|
|CHR11|0|8192|8192|0|
|CHR12|0|8192|8192|0|
|CHR13|0|8192|8192|0|
|CHR14|0|8192|8192|0|
|CHR15|0|8192|8192|0|

### Round 3 · disassembly · pass-003 · complete under the batch exception

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Evidence-backed classification remains 262,158 bytes (38,484 code and 223,674 data). The user authorized generic Data with unknown meaning for the exact residual batch up to ten bytes. Both [prior state](d3/state-pass-002.json) and [pass-002 map](../maps/pass-002.json) had exactly `[[4388,1],[98508,1]]` in physical offset and length including the header. [map.annotate](d3/apply.py) added two unlabeled Manual regions with confidence 0.0. All 1,143 prior region records are unchanged. The map now has 1,145 regions and 223,676 total data bytes including both exceptions.

| Lead | File range inclusive | CPU alias and effective PRG banks | Manual ID |
|---|---|---|---|
| text-extra-return | $1124–$1124 | $9114 [0,1,14,15] | 1144 |
| effect-extra-return | $180CC–$180CC | $80BC [12,13,14,15] | 1145 |

Both $60 values remain ambiguous between RTS and an isolated literal. The [prior review](redirect/r2-boundaries/review.md) found no matching callback slot at the text boundary and excluded the earlier byte from the effect vector index range. The [lead decisions](leads.json) stand. No new research, gameplay, patches or reachability claims. Code provenance remains 20,109 observed bytes including assisted scenarios and 18,375 static bytes.

State validation passed before edits, after annotation and after save and reload. [Export](../maps/current.json), state and [checkpoint map](../maps/pass-003.json) match. Portable map validation and the [fresh rebuild](pass-003-verification.json) passed byte for byte. ROM SHA-256 `210ebd9ddf4134926301ebf539ee20abc805255cd681747f3f73abfe831e2dd3`. [NES-001](toolkit-issues.md) remains nonblocking. [Prior handoff](handoff-pass-002.md) preserved. Commentary review of the two changes is next.

| Bank | Code | Data incl. fallback | Manual subset | Classified | Unknown |
|---|---:|---:|---:|---:|---:|
|Header|0|16|0|16|0|
|PRG0|4998|3194|1|8192|0|
|PRG1|9|8183|0|8192|0|
|PRG2|6|8186|0|8192|0|
|PRG3|9|8183|0|8192|0|
|PRG4|6971|1221|0|8192|0|
|PRG5|5621|2571|0|8192|0|
|PRG6|6461|1731|0|8192|0|
|PRG7|1580|6612|0|8192|0|
|PRG8|3899|4293|0|8192|0|
|PRG9|202|7990|0|8192|0|
|PRG10|854|7338|0|8192|0|
|PRG11|9|8183|0|8192|0|
|PRG12|737|7455|1|8192|0|
|PRG13|1115|7077|0|8192|0|
|PRG14|4997|3195|0|8192|0|
|PRG15|1016|7176|0|8192|0|
|CHR0|0|8192|0|8192|0|
|CHR1|0|8192|0|8192|0|
|CHR2|0|8192|0|8192|0|
|CHR3|0|8192|0|8192|0|
|CHR4|0|8192|0|8192|0|
|CHR5|0|8192|0|8192|0|
|CHR6|0|8192|0|8192|0|
|CHR7|0|8192|0|8192|0|
|CHR8|0|8192|0|8192|0|
|CHR9|0|8192|0|8192|0|
|CHR10|0|8192|0|8192|0|
|CHR11|0|8192|0|8192|0|
|CHR12|0|8192|0|8192|0|
|CHR13|0|8192|0|8192|0|
|CHR14|0|8192|0|8192|0|
|CHR15|0|8192|0|8192|0|
