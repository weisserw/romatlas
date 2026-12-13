# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 001 running

D001-VECTORS: reset $8000, NMI $80B7, IRQ $815B from physical $800A-$800F. Static connected listing inspected. Discovery fallthrough from sound $F879 BPL reached pointer data at $F87B; rejected that suffix, removed prior tentative code immediately, inserted bounded 16-word sound command table barrier. Static provenance never asserts natural reachability.

D001-SCHEDULER: reset initializes $20/$21=$8CF0 via $A5/$A6 and scheduler JMP ($20); supported static entry to new-game initializer. Reviewed connected 4,279-instruction official-opcode graph with pointer barrier. Discover uses NES max_instructions parameter (generic budget parameter ignored); paginated findings saved.

D001-INPUT: initial generic button/pressed requests did nothing. TK-001 documents exact API mismatch; corrected buttons arrays reached copyright, camp map and George's cabin. Earlier no-op requests are retained as rejected input experiments, not gameplay coverage.

D001-PLAYER-DISPATCH: $AEA3 loads $0420 state, doubles index into $AF6C word table, then JMP ($0000). Seventeen contiguous word targets end at $AF8E, independently coherent player position handler. Entry contracts inspected (player-entry-listing.txt); connected graph pending review. Some state reachability remains unresolved.

CHR classification review: CHR aperture is certainly separate non-CPU-executable data, but external source notes some initial game tables are uploaded from PPU. Use generic Data for entire CHR storage until tile/table subdivisions are established; do not claim all bytes are image pixels.

D001-WORLD: actual buttons-array replay from day3 map selects Mark, clears briefing, then movement/attack/jump yields coherent outdoor HUD and scenery (day3-world.png). $0522=2 came from artificial self-initializing day transition; observed opcode roots accepted only with this distinction. New820 opcode starts classified Observed; static successor closure reviewed independently.

D001-INLINE: first world-root closure falsely continued after $CB7A JSR $D8EB into physical $4B8D-$4B92; apparent overlapping decode and unofficial instructions exposed it. Primary bytes are three words $CB83/$CBC9/$CBFE; $D8EB pops JSR return, adds1 and dispatches by ($0420,X-1)*2, never returning to inline bytes. Accepted fetch at $CB83 independently bounds table end. Inserted six-byte Data barrier and reran closure; 6,766 official instructions, no overlapping inline decode. Rejected draft suffix was never annotated. See inline-dispatch-inspect.json, ActorInlineHandlerPointers annotation and corrected world-root-listing.txt.

D001-AREAS: broad best-effort beyond startup completed: normal camp map/briefing/day3 outdoors, artificial day2/day3 initialized transitions; representative lake/forest/cave shortcuts and final ending attempted. Exact source descriptor#7 bank2/PPU$1C00 ->RAM$0200 established from $E69D/$8253 and $E7AD seven-byte record. Both arbitrary-timing loader attempts yielded RAM unlike immutable source; forced exact source payload at $95A7 plus location selectors23/25/43 produced trail IDs4/7/3 and partial actor scenes, but graphics corrupt. These are attempted partial states, not fully verified area visits. Ending $D603 from map and live world also corrupt; unknown full encounter/render/stack-state prerequisites remain. Stop unchanged forced retries and send precise transition question to redirect. No emulator defect claimed from incomplete artificial contracts.

D001-DATA: inspected neighbors, available consumers and complete byte patterns before generic classification. Names are six fixed six-tile strings, palettes repeated triplets; adjacent zone arrays feed $95E5/$95EA; paired blocks feed $AA35/$AA36 and $AD69/$AD6A. Sound suffix $FA29-$FFF9 has one-hot masks, octave offsets, period words, pointers, durations, envelopes and repeated command streams consistent with inspected interpreter. Generic data used where internal format boundaries/meaning unresolved; last FF run similarly non-code. CHR backing retyped generic Data because image patterns and PPU-uploaded records share storage; full Image assertion was too broad.

Pass boundary rationale: substantial static/ordinary gameplay gains taken, ready initial leads absent. Remaining code-shaped gaps, multiple inline/state dispatch families, data subdivisions and progression prerequisites require redirect research. This is an ordinary easy-gain handoff, not terminal exhaustion. Do not inherit invalid artificial scenes as accepted natural gameplay or blanket-classify code-shaped residuals. Evidence-backed generic data remains sufficient for clearly non-code subintervals.

## Round 001 final checkpoint

ROM classification: 83.38% (54654 / 65552 bytes classified; 10898 bytes unknown).

100 * C / T over all physical file bytes; exact unknown complement: 74 ranges in disassembly-001/unknown-ranges.json. Evidence annotations cover all 9,471 regions; 9,456 code instruction regions have explicit views. Execution lower bound: saved accepted union 4,841 starts / 9,936 bytes, separate from structure.

| Bank | Code | Data incl. text | Unknown |
|---|---:|---:|---:|
| Header | 0 | 16 | 0 |
| PRG0 | 6176 | 108 | 1908 |
| PRG1 | 5306 | 212 | 2674 |
| PRG2 | 3528 | 6 | 4658 |
| PRG3 | 5007 | 1527 | 1658 |
| CHR0 | 0 | 8192 | 0 |
| CHR1 | 0 | 8192 | 0 |
| CHR2 | 0 | 8192 | 0 |
| CHR3 | 0 | 8192 | 0 |

Internal validation and stock JSON map validation passed; generated/pass-001 reassembled byte-identically (analysis/pass-001-verification.json). Map SHA256 81ec45fabe36b0c07a663b6262ff6f2fe5d9d7aa7c5ba8d6feb316cff902de84. Input hash unchanged. Readability backlog: only 12 labels, no behavior comments; next phase full current-source commentary. Toolkit issues: 2 confirmed schema/documentation bugs, no blockers; see toolkit-issues.md. No toolkit modifications. Pass ends incomplete at commentary boundary; no live process remains.

## Commentary round 001 corrections and next questions

Full current-source readability completed without structural edits; see commentary/scope-assessment.md and analysis/commentary-001-handoff.md.

Correction C001-INLINE: historical D001-INLINE/handoff/internal evidence prose says the third inline word is $CBFE. Immutable physical $004B8D-$004B93 bytes are `83 cb c9 cb de cb`, hence the three targets are $CB83/$CBC9/$CBDE. $CBDE is the accepted actor chase-state start; $CBFE is inside another instruction. The six-byte data boundary, saved classifications, execution views and evidence provenance remain unchanged. Source and current commentary explanations use $CBDE. Historical evidence text is retained, with this correction explicitly taking precedence for the pointer-value claim.

C001-TRANSITION: source $B986-$B9F5 supplies a positive scene-exit contract with render suppression, frame waits, sprite hiding, alternate scene initializer, HUD rebuilding, mask restoration and actor reinitialization. Compare the failed area shortcuts against this whole contract, especially immediate CHR-loader timing and shared uploaded-buffer ownership. Detailed graphics prerequisites at $E69D/$8253 and frame-mediated alternative $E6E3/$8204 are now explained in source. No new runtime transition has been asserted.

C001-SOUND-REST: $F871-$F879 writes AudioControlBits and BPLs to the note commit. A negative control byte cannot take that branch; following bytes are the accepted command-pointer data barrier. Determine the legitimate rest/control invariant from callers/streams before any new fallthrough proposal. This is a localized unresolved contract, not evidence that pointer data is code or that all sound code is invalid.

## Disassembly pass 002 complete — incomplete ROM

ROM classification: 100.00% (65551 / 65552 bytes classified; 1 bytes unknown).

Exact unrounded percentage: 99.99847449353186%. Remaining physical $0431:$0432, CPU $8421, fixed PRG [0,1,2,3], byte $60. Rounding does not establish completion. Independent review accepted 2,273 Static Code bytes and 8,624 Static Data bytes (10,897 unique new bytes), retaining all previous classifications. See disassembly-002/review.md and independent-decode-check.json: every proposed instruction decoded again, every direct successor joined a supported instruction start, inline dispatch tables remained barriers, and exact physical complement/disjointness passed. Whole data families reviewed against consumers and patterns; semantic extent caveats retained.

| Bank | Code | Data | Text | Unknown |
| --- | ---: | ---: | ---: | ---: |
| Header | 0 | 16 | 0 | 0 |
| PRG0 | 6293 | 1862 | 36 | 1 |
| PRG1 | 5332 | 2860 | 0 | 0 |
| PRG2 | 5658 | 2534 | 0 | 0 |
| PRG3 | 5007 | 3185 | 0 | 0 |
| CHR0 | 0 | 8192 | 0 | 0 |
| CHR1 | 0 | 8192 | 0 | 0 |
| CHR2 | 0 | 8192 | 0 | 0 |
| CHR3 | 0 | 8192 | 0 | 0 |

Totals: Code 22290, Data 43225, Text 36; 10570/10570 regions have structural evidence; 10472/10472 Code regions have explicit execution views. Structural annotations are complete for all classified bytes; semantic commentary scope has changed and remains next. Previous accepted Observed provenance remains 4,841 opcode starts / 9,936 bytes; all newly accepted code uses Static provenance. Redirect saved artificial ending/boss fetches support the mechanical contracts without establishing natural gameplay reachability. Existing representative lake/canoe, forest, cave, Jason, room24 boss, ending and restart routes reused; no unchanged replay.

Consumed lead IDs D001-ACTOR-INLINE, D001-RESIDUAL-DATA, R001-STATIC-UTILITIES are verified; historical records retained. Produced D002-8421-RESIDUAL deferred to redirect after commentary. Localized one-byte ambiguity reviewed against primary neighborhood/reference evidence; no useful further easy-gain scenario identified. This is an ordinary phase handoff, not terminal exhaustion.

Internal map validation and stock map validation passed; maps/current.json, analysis/state.json and maps/pass-002.json share SHA d68c16b3d521af3327b123e0343047da477f81f6deeb485ac3c2b0f3f077325d. generated/pass-002 reassembled byte-identically: analysis/pass-002-verification.json. ROM SHA unchanged. Entire commentary/source/game.asm and commentary history preserved, source SHA 791e2f72240435d12bca59c3bbc502acf6d10251c477d6cf477a7c65bdaaa930; carry this source forward rather than overwrite the sole copy. Next complete entire changed-map current-source commentary and correct rest flags (F874 LDX overwrites N/Z before F879 BPL, keep F87B command-pointer Data), then redirect.

Toolkit findings: two existing confirmed documentation/schema issues, no new issues and no blockers; analysis/toolkit-issues.md preserved. No toolkit edits, archive/publication, deletion or ROM mutation. Disk ~25GiB free, scratch172KiB; cited evidence retained. No live runtime/server process remains.

## Disassembly pass 003 — explicit Manual fallback exception

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

This is full map coverage under the user's explicit <=10-byte exception: 65,551 bytes retain prior independently supported classifications, and 1 byte is user-directed Manual generic Data. It is not a claim that new Static/Observed evidence resolved that byte's role. Before mutation, the exact entire internal-map complement was verified as physical $0431:$0432 (offset1073 length1), CPU $8421, fixed PRG [0,1,2,3], byte $60; threshold passed. Prior code-versus-data ambiguity (standalone RTS versus literal data) and unknown meaning remain explicit. Reused bounded inspection/rejection evidence at analysis/redirect/round002/rejection-review.md; no renewed research or gameplay replay.

Supported map.annotate added only that one-byte Data region with Manual provenance and uncertainty/evidence notes. Prior state preserved at analysis/disassembly-003/state-before.json. Input checkpoint pass-002; output pass-003-manual-fallback. Internal and stock portable-map validation passed; state/current/checkpoint map SHA a38f1d5c5c35f389d9d38524859bae97579a939bc28e214a94485a060b9ef143. Fresh generated/pass-003-manual-fallback rebuild is byte-identical: analysis/pass-003-manual-fallback-verification.json. ROM SHA remains 3e2bfc0097f5913b72dc4c77512e9596231359484423e3a5c26bea06c67b48e4.

Per-bank classified/unknown: Header16/0; PRG0 8192/0 (Code6293, Data1863, Text36); PRG1 8192/0 (Code5332, Data2860); PRG2 8192/0 (Code5658, Data2534); PRG3 8192/0 (Code5007, Data3185); CHR0..3 each8192/0 Data. Totals Code22290, Data43226, Text36. Machine-readable counts and exact pre/post complement: analysis/disassembly-003/classification-summary.json, precheck.json and postcheck.json.

Lead D002-8421-RESIDUAL is administratively covered by the explicit user fallback, not independently verified or evidentially disproved; historical rejection remains valid. No new lead. Prior source/commentary and final-verification artifacts preserved. Next is the coordinator's requested commentary/final acceptance handling; no commentary phase performed here. Two existing nonblocking toolkit documentation/schema findings remain; no new toolkit issue. No toolkit/ROM edits, archive, publication or deletion. Server closed. Disk ~25GiB free; scratch172KiB.
