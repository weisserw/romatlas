# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly active

Input initialized workspace, no prior checkpoint or lead IDs. Baseline pending.

## Disassembly pass 001 — incomplete

ROM classification: 100.00% (131086 / 131088 bytes classified; 2 bytes unknown).

Rounding hides two unknowns, physical $1657 and $221E, CPU $9647 and $A20E in [0,1,2,3]. 35,195 code bytes and 95,891 non-code including 16 header bytes. All 711 regions carry evidence, 76 labels. No editorial audit yet. Physical ROM opcode coverage 6,798 starts / 15,341 bytes (natural 5,361 starts / 11,959 bytes, remaining 1,437 starts / 3,382 bytes artificial only). No RAM fetch treated as ROM.

8 KiB PRG bank | Code | Non-code | Unknown | Fetch-backed bytes
---|---:|---:|---:|---:
0|6520|1671|1|302
1|8038|153|1|2133
2|4277|3915|0|2191
3|1554|6638|0|209
4|6530|1662|0|5337
5|0|8192|0|0
6|2041|6151|0|1129
7|199|7993|0|89
8|781|7411|0|573
9|0|8192|0|0
10|0|8192|0|0
11|57|8135|0|33
12|69|8123|0|8
13|1464|6728|0|960
14|78|8114|0|0
15|3587|4605|0|2377

No input leads. [Scenario ledger](scenarios.json) covers neutral startup, normal laboratory play, all later environments and victory via artificial shortcuts. HUD unreliable after stage edits. Boss defeat and orb transitions unverified, defer spawn or camera contract research. Initial exploratory trace of 180 frames with 10s cap timed out at 41, discarded. Fresh successful replay used bounded traced windows with no aggregate losses, zero detail retention. [Toolkit report](toolkit-issues.md) has one confirmed input schema issue NES-01, no suspected bugs, missing features or blockers. Use buttons arrays.

Inspected all 12 vectors and ran static analysis.discover_context with max_instructions 2000 (105 candidates, no diagnostics). AxROM pages 0–3 have unique slot tuples [4b,4b+1,4b+2,4b+3]. See [scanner](d1/scan.py), [map construction](d1/build.py) and [additional templates](d1/templates.py). Local traversal joined observed roots to direct edges and stack-consistent return paths, stopped at latch writes, then examined mapped continuations. No instruction collisions or rejected opcode candidates in final walk. Split dispatch via $FF87/$FEF8 uses saved bank on stack, target page pointer lanes and common return at $FFA7/$FF18. Bank 0 $B21B installs $B233 NMI handlers. Object ID times two selects 117-word lanes beginning $D852, $D93C to indirect $B841. Excluded shared $DEB8 data default as code. Secondary dispatch tables have paired loads, indirect jumps and consistent handler bodies. Script $05 consumes inline callback via $B4FF and crafted return to $B515, supporting $826C/$8142/$AB1C. No claim that every selector occurs. $80C0 ROM view is the static ten-byte copy source for RAM $0687, not observed ROM execution.

Generic ranges examined against consumers, references, terminal boundaries, long instruction runs, repeated formats and code conflicts. Page 1 has map rows, lookup planes and packed records. Page 2 has loader commands, binary decoding tree, palette groups, text and packed streams. Page 3 has sequence and graphics runs with embedded routines split at $9AE0, $A2B0, $CFD4 and elsewhere. See actual annotations for exact physical extents and rationales. Detailed layouts unresolved within mixed data. Structural copies of aligned bridge templates include inactive operand slots. Review them and static helper boundaries during commentary.

Next review the two remaining $60 bytes independently. Each follows an unconditional tail JMP ($9644 to $B413 and $A20B to $FE3A), before a new handler. No direct branch, contiguous matching word or observed fetch, so decoding as RTS alone insufficient. The prior jump does not fall through. Nearby $8EF6 JMP $B413 then RTS has an explicit bypass from $8EDC. Compare related handler epilogues, computed/skipped entries, address-minus-one and script returns. $B198 apparent $A20D pair requires instruction alignment review. This is an open redirect question, not terminal exhaustion.

[Baseline](baseline-verification.json) and [pass 001](pass-001-verification.json) byte-identical. map.validate passed, [state](state.json) saved, [export](../maps/current.json) validated by checkpoint, [frozen map](../maps/pass-001.json) SHA-256 14940919dc88b50ddafd0f6067f7bf8b23ae5f029514a2d67829329667074471. [Local assembly](../generated/pass-001/game.asm) rebuilt to input SHA-256 294f348932f34dabe16c7d7f23e0c1ac251eafb8eaa950f50125ae70385d4c40. For future work load state, do not rerun initial map scripts.

## Round 1 — commentary active

Input pass-001, no lead IDs produced. Check the static helper and bridge boundaries, object dispatch, callback returns and full source readability. Keep both isolated bytes open for redirect.

## Round 1 — commentary handoff

[Full current-source readability](../commentary/progress.md) completed on pass-001. [Reading copy](../commentary/reading-after.asm) refreshed. [Fresh verification](../commentary/verification.json) byte-identical, 131,088 bytes, original SHA-256 294f348932f34dabe16c7d7f23e0c1ac251eafb8eaa950f50125ae70385d4c40. No changes to classification, state, input or portable map. 35,195 code bytes, 95,891 classified non-code, two unknowns. All 713 inventory entries reviewed. No classified readability backlog or new toolkit findings. Existing [NES-01](toolkit-issues.md) stands. No new runtime experiments. Final editorial audit pending.

[Redirect questions](../commentary/uncertainties.md) cover physical $1657 and $221E. At game $B197 the displacement of BCC is followed by LDX immediate at $B199, so the apparent $A20D word starting at $B198 lacks alignment as a pointer. Inspect indirect, computed and stack-return entries. Both tail jumps and the confirmed bypass to $8EF9 are annotated. Rechecked active and template bridge boundaries, motion helper fallthrough and callback RTS continuation.

## Round 1 — redirect active

Pass-001 unchanged, no ready IDs at entry. Coordinator checked CallActionHook, DecodeSymbol and ExpandTileCodes in the refreshed copy, including stacked cursor, biased source, child flags, repeats and literal handling. Decoder alias concerns resolved. Investigate isolated returns and gameplay shortcuts per commentary handoff.

## Round 1 — redirect r1 incomplete

Input pass-001 unchanged. [Plan and rejection review](redirect/r1/review.md), [physical evidence](redirect/r1/final.txt), [scenarios](scenarios.json). Compared packed handler exits, transfer tables, callback and stack contracts, indexed references and independent gameplay paths. Artificial five-orb transition reached England with readable HUD. Camera and height patch spawned the segmented boss, then separate edits produced the split and defeat through victory with an unreliable lab HUD. No additional toolkit issue identified. R1-01 and R1-02 blocked, none ready. No bytes proposed or accepted. Exact residual $1657 and $221E, CPU $9647 and $A20E in [0,1,2,3], 131086/131088 classified. No actionable discriminator remains from these tests. Coordinator rejection review pending.

## Round 1 — terminal incomplete, pass-001

ROM classification: 100.00% (131086 / 131088 bytes classified; 2 bytes unknown).

Coordinator accepted [r1 rejection review](redirect/r1/review.md) after checking [primary comparisons](redirect/r1/final.txt), edges.py, both handler endings, their next dispatch entries and the tracker return in the [reading copy](../commentary/reading-after.asm). R1-01 at physical $1657 and R1-02 at $221E remain unresolved, no ready leads. The jumps consume the existing return contract. A paired return is plausible in both positions, but the identical SetAction and TrackDepthSlow jumps elsewhere can abut another instruction directly. Of 38 confirmed comparisons, 37 have bypasses and the remaining one is selected by the object directory. This defeats a required epilogue pattern, without excluding an orphaned return. The next selected handlers begin one byte later at $9648 and $A20F. The apparent address-minus-one pair at $B198 crosses an instruction boundary. No split vector or alternate contract identified, nor does a single byte establish non-code. No further discriminating test follows from the present evidence. Preserve [lead history](leads.json) for a new independent template, entry or consumer.

[Scenario ledger](scenarios.json) now includes the artificial England and boss-to-victory transitions. Union of physical instruction starts from d1/*.json and the third field of redirect/r1 numbered captures gives 7,861 starts covering 17,804 ROM bytes, including the original 5,361 natural starts covering 11,959 bytes. No natural later victory claimed. HUD corruption limits the artificial lab route.

[Final editorial review](../commentary/editorial-audit.md) and [audit](../commentary/audit.json) passed, 713 entries and 1,661 unit records. Current state, current map, pass-001 and frozen commentary inputs agree. Both configured store and map validations passed and final assembly rebuilt byte-identically to the original with refreshed reading copy. One confirmed [toolkit issue](toolkit-issues.md), NES-01, worked around with full button arrays. No operational blocker. [Archive options](../archive-options.json) retain the extra pass summary and redirect plan and review. No disposable Markdown found. No archive or cleanup performed.

## Round 2 — disassembly pass 002 complete under the user exception

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

The [pass-001 state backup](state-pass-001.json) matched the current export and frozen pass-001. Counting unique physical bytes including the header gave the exact complement `[[5719,1],[8734,1]]` in decimal offset and length. In effective PRG slots [0,1,2,3], R1-01 is bank 0 physical $1657 at CPU $9647 and R1-02 is bank 1 physical $221E at CPU $A20E.

**Prior evidence.** Both isolated $60 bytes follow tail jumps immediately before selected handlers. [Redirect review](redirect/r1/review.md) found no established entry, data consumer or required epilogue. An orphaned RTS remains possible. The [lead history](leads.json) retains both blocked hypotheses. No retries or new research.

**User authorization.** The user explicitly authorized generic Data for these two bytes alone despite that ambiguity. Applied map.annotate with Manual provenance, confidence 0 and unknown meaning, IDs 712 and 713 respectively. No claim of structural proof or reachability for either. All 711 earlier regions and their evidence remain unchanged. Of 131,088 bytes, 131,086 have prior structural support and two use the exception. All 713 regions have annotation records. Code totals 35,195 and non-code totals 95,893 including the 16-byte header.

8 KiB PRG bank | Code | Non-code | Unknown
---|---:|---:|---:
0|6520|1672|0
1|8038|154|0
2|4277|3915|0
3|1554|6638|0
4|6530|1662|0
5|0|8192|0
6|2041|6151|0
7|199|7993|0
8|781|7411|0
9|0|8192|0
10|0|8192|0
11|57|8135|0
12|69|8123|0
13|1464|6728|0
14|78|8114|0
15|3587|4605|0

[Scenario coverage](scenarios.json) unchanged at 7,861 ROM starts covering 17,804 bytes including 5,361 natural starts covering 11,959 bytes. No new execution. [Toolkit issues](toolkit-issues.md) lists one confirmed input schema issue NES-01 with a workaround, no suspected bugs, missing features or blockers.

map.validate succeeded before save. [Saved state](state.json), [current export](../maps/current.json) and [pass-002](../maps/pass-002.json) agree at SHA-256 994af031fae0785929510da148b2f0c57a79e0ac45f9d9ff0051cf0c693a11fb. Checkpoint map validation passed and [assembly](../generated/pass-002/game.asm) [rebuilt byte-identically](pass-002-verification.json) to unchanged input SHA-256 294f348932f34dabe16c7d7f23e0c1ac251eafb8eaa950f50125ae70385d4c40. Hand off pass-002 for commentary and editorial verification, preserving unknown meaning for both manual entries.

## Pass-002 commentary and editorial handoff

Preserved [round 1](round-1/commentary/progress.md) before fresh preparation. [Final audit](../commentary/audit.json) passed for all 713 regions and 1,661 reviewed unit fragments. Fresh byte-identical rebuild and [reading copy](../commentary/reading-after.asm) complete. No deferred source. Lines 3262 and 5001 retain unknown meaning for the two Manual Data bytes. Lines 8192–8214 trace the callback stack. Lines 19194–19230 and 23211–23435 connect the transfer budget to pattern uploads. [Checks and changes](../commentary/editorial-audit.md) and [remaining uncertainties](../commentary/uncertainties.md). No new toolkit issues or map changes.

## Round 2 redirect closure

Input and output checkpoint remain [pass-002](../maps/pass-002.json). The [commentary handoff](../commentary/progress.md) confirms a byte-identical rebuild, a passing editorial audit and no deferred source. No leads added, updated or ready. [R1-01 and R1-02](leads.json) remain blocked as structural hypotheses. The [round 1 review](redirect/r1/review.md) found that the tail jumps bypass both bytes and established no alternate entry or consumer. An orphaned RTS remains possible at each location.

The user's Manual Data exception covers only physical offset and length pairs `[[5719,1],[8734,1]]`. Zero bytes remain unclassified. Both roles and reachability remain unresolved. No further redirect work is open under this exception.

## Round 2 terminal handoff under the user exception

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

Pass-002 is ready for archive preparation. Of these bytes, 131,086 have structural support and two have only the [authorized Manual Data designation](manual-fallback.md). The [ledger](leads.json) records an empty r2 redirect result. No new evidence changed the r1 rejection review.

The coordinator revalidated the store, current map and frozen checkpoint, verified the generated build again and reran the strict [editorial audit](../commentary/audit.json) with a fresh [byte-identical rebuild](../commentary/verification.json). The frozen commentary inputs agree with pass-002. Checked all region identities, bounds and kinds against the review and full code coverage by unit ranges. In the [reading copy](../commentary/reading-after.asm), checked callback stack order at 8192, open height bounds and carry-dependent record skips at 18412, packed tile codes and trailing read at 20420, and the budget at 19194 and 23211. The eight costs at StatusTables+14 confirm that a 248-cost upload cannot share the 255 limit with even the smallest other field (33). Checked symbol suffixes. No pending editorial work.

[Archive options](../archive-options.json) account for all 20 Markdown files under analysis and commentary using the toolkit selection rules. They retain the fallback record and both rounds' conclusions. Only superseded round 1 instruction copies are explicitly omitted. No archive, cleanup, toolkit edit or publication performed.
