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
