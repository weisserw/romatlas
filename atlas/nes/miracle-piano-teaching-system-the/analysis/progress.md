# Disassembly progress

The entries below follow the work from initialization. The last entry records the latest phase.

## Round 1 · disassembly in progress

Input initialized workspace ec8a0950, no checkpoint or prior leads. Baseline pending.

## D1 • pass-001 • incomplete

Verified raw baseline once and [checkpoint](pass-001-verification.json) after map.validate/save/export. [Current D1 map](../maps/pass-001.json) SHA-256 4707be5f054edf516cbe8939cfa24689cb26f47622e7ae5aa44f71df41445c74 regenerated [source](../generated/pass-001/game.asm) byte-identical to workspace input ec8a0950. No incoming lead IDs. No editorial review yet. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

[Routes](scenarios.json) include natural child, adult navigation, options, Shooting Gallery, Robo-Man and direct credits. Artificial section 36 with Next Lesson reached Graduation and credits. 319/686/1239/1959/2050/2132/2173 unique contextual physical roots through initial/start/lesson/shoot/late/credits/terminal, not execution totals. [Final coverage](d1/fetch.json) sums to 993915 instructions over 2664 distinct physical opcode starts, 2532 natural plus 132 artificial-only, 5658 instruction bytes. [Contexts](d1/robo.json) retain CPU and effective MMC1 slots. Detail capacity zero, no aggregate drops.

[D1 CFG](d1/cfg.py) cfg([]) independently covers all observed starts. 16 KiB bank k means lower pair [2k,2k+1] followed by fixed [30,31], bank 15 fixed only. Header +16. Reset/NMI/IRQ $C000/$C003/$C006 checked in static discovery (40 candidates, 350 budget), observed discovery sampled separately. Fixed service JMPs through $C097. $C289 writes control $1E and $9408 bank 13 writes $1F, preserving fixed high PRG. $C2C5 writes five PRG bits. Lower bank interfaces supported by immediate bank loads before calls at $F876 (11), $D5EF/$D631/$D852/$F6E7/$F712/$F73F (12), $F410/$F433/$F88D/$F734/$F7B6 and $D9xx/$DBxx/$DCxx (13), $F6C3/$F785/$F84A (14). No fixed-to-low blind propagation. Static linear, direct and conditional paths to returns/jumps, conflict and unofficial-opcode checks, no reachability inferred. Bank 12 $8319 indirect carry predicates via $85F6 counts and $8774 lists, 54 distinct records and 19 targets, coherent flag results. Also inverse compare $862A. Fixed $C396 PPU wrapper saves A, resets $2006 and calls $C3A6, $D26B increments $2A/$2B like adjacent $D272 on $5C/$5D ($C890 indirect destination).

[Boundary review](d1/gaps.py), [reference and competing decode checks](d1/check.py), [annotation logic](d1/build.py) and map evidence give exact extents. Banks 0–2 $8100 message streams, 100/111/112 offsets ending on A7. Banks 3–10 six rebased words, monotone offset lists, note records, FF 2F event endings and repeated display commands. Banks 11–15 inspected between CFG blocks for references, pointer lists, palette, tile, text and repeated constants, including misleading long legal runs in quiz text, credits and $ED30 repeated layout rows. FF tails treated as generic data, no exact fill function assumed. CHR pages separate by header. Detailed formats and individual table partitions remain provisional.

D1-RTS open for redirect, no prior lead. Two single $60 bytes in bank 14 between backward JMP $8126→$8061 and subroutine $812A, and $925B→$8EAC and subroutine $925F. No incoming direct branch or local literal pointer/target-minus-one found. Nineteen other immediate JMP then RTS pairs in CFG have explicit incoming paths to RTS. Possible redundant loop epilogues versus incidental bytes, alignment or independent return stubs. Compare the surrounding stack contracts, loop exits and repeated epilogue placement together before deciding, no natural path required. Further pad replay unlikely to discriminate. No classification based on opcode alone.

~~~
ROM classification: 100.00% (327694 / 327696 bytes classified; 2 bytes unknown).
Unknown physical bytes 0x38139 0x3926e
Code 36440 data including text 291254 regions 592 labels 93
8 KiB physical banks, columns code / data / unknown. Header 0 / 16 / 0.
PRG00 0 8192 0
PRG01 0 8192 0
PRG02 0 8192 0
PRG03 0 8192 0
PRG04 0 8192 0
PRG05 0 8192 0
PRG06 0 8192 0
PRG07 0 8192 0
PRG08 0 8192 0
PRG09 0 8192 0
PRG10 0 8192 0
PRG11 0 8192 0
PRG12 0 8192 0
PRG13 0 8192 0
PRG14 0 8192 0
PRG15 0 8192 0
PRG16 0 8192 0
PRG17 0 8192 0
PRG18 0 8192 0
PRG19 0 8192 0
PRG20 0 8192 0
PRG21 0 8192 0
PRG22 931 7261 0
PRG23 604 7588 0
PRG24 1325 6867 0
PRG25 0 8192 0
PRG26 2431 5761 0
PRG27 4557 3635 0
PRG28 8190 0 2
PRG29 5274 2918 0
PRG30 7527 665 0
PRG31 5601 2591 0
CHR00 0 8192 0
CHR01 0 8192 0
CHR02 0 8192 0
CHR03 0 8192 0
CHR04 0 8192 0
CHR05 0 8192 0
CHR06 0 8192 0
CHR07 0 8192 0
~~~

### Round 1 · commentary started

Input pass-001, verified current map 4707be5f, 592 classified regions, D1-RTS pending redirect. Coordinator independently counted unique classified offsets. US NES-9M-USA identity and 1990 release checked against [NesCartDB](https://nescartdb.com/profile/view/524/the-miracle-piano-teaching-system) with PRG/CHR CRC32 3349BA0E/DD3C40E8. [NES manual](https://pianoeducation.org/Miracle-NES-Manual.pdf#page=21) documents the note matching activity for the README.

### C1 · round 1 commentary complete on pass-001

[Handoff](c1/handoff.md) for redirect. Current map and state still match frozen 4707be5f. All 594 entries reviewed, 327694 classified bytes and two explained unknown bytes. D1-RTS at physical 0x38139 and 0x3926E remains open. [Fresh byte-identical verification](../commentary/verification.json) matched ec8a0950, source 71de7b29. Reading copy refreshed. Final editorial audit pending. [Toolkit report](toolkit-issues.md) has no C1 findings.

### Round 1 · redirect started

Input pass-001, C1 source 71de7b29. D1-RTS pending evidence review.

### R1 · ready for D2

pass-001 4707be5f, C1 71de7b29. [D1-RTS](redirect/r1-loops/handoff.md) proposed two Static return instructions on paired long-loop guard and branch range evidence, high confidence in code only. Unchanged map, no runtime changes or new acceptance. Exact unknowns 0x38139 and 0x3926E, 327694/327696 classified. [Leads](leads.json) and [report](toolkit-issues.md) — no toolkit issues found.

### Round 2 · disassembly started

Input pass-001, C1 and R1 r1-loops, D1-RTS ready for independent assessment.

## D2 · pass-002 · structural classification complete

[D1-RTS verified](d2/handoff.md) by separate CFG and branch tests. Static returns 0x38139 and 0x3926E on PRG28, actual entry unresolved. D1 scenarios reused, 5658 fetched bytes unchanged. All 594 regions annotated. Validated map 1d5320d9 and [byte-identical verification](pass-002-verification.json). Current commentary and editorial review pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

~~~
ROM classification: 100.00% (327696 / 327696 bytes classified; 0 bytes unknown).
Code 36442 data including text 291254 regions 594 labels 93
8 KiB physical banks, columns code / data / unknown. Header 0 / 16 / 0.
PRG00 0 8192 0
PRG01 0 8192 0
PRG02 0 8192 0
PRG03 0 8192 0
PRG04 0 8192 0
PRG05 0 8192 0
PRG06 0 8192 0
PRG07 0 8192 0
PRG08 0 8192 0
PRG09 0 8192 0
PRG10 0 8192 0
PRG11 0 8192 0
PRG12 0 8192 0
PRG13 0 8192 0
PRG14 0 8192 0
PRG15 0 8192 0
PRG16 0 8192 0
PRG17 0 8192 0
PRG18 0 8192 0
PRG19 0 8192 0
PRG20 0 8192 0
PRG21 0 8192 0
PRG22 931 7261 0
PRG23 604 7588 0
PRG24 1325 6867 0
PRG25 0 8192 0
PRG26 2431 5761 0
PRG27 4557 3635 0
PRG28 8192 0 0
PRG29 5274 2918 0
PRG30 7527 665 0
PRG31 5601 2591 0
CHR00 0 8192 0
CHR01 0 8192 0
CHR02 0 8192 0
CHR03 0 8192 0
CHR04 0 8192 0
CHR05 0 8192 0
CHR06 0 8192 0
CHR07 0 8192 0
~~~

### Round 2 · commentary started

Input verified pass-002 after D1-RTS acceptance, C1 preservation and affected review required.

### Round 2 · redirect started

Input pass-002 and C2, D1-RTS accepted, zero residuals. Check closure before editorial acceptance.

C2 output on pass-002, source 3f49d1ea verified byte-identical, reading refreshed, all 594 entries reviewed. [Handoff](c2/handoff.md). No new leads.

### R2 · ready for final editorial audit and verification

pass-002 1d5320d9 C2 3f49d1ea. [Cross-check](redirect/r2-closure/handoff.md) of source transfers, dispatch, fixed vectors and captured starts found no conflicting evidence. 327696/327696 classified, exact residual [], no changes to acceptance or execution. D1-RTS verified, [no ready leads](leads.json). [Toolkit report](toolkit-issues.md) has no issues.

### Round 2 · final acceptance started

R2 closed on pass-002, no remaining proposals. Targeted editorial checks and verification pending.

### Round 2 · terminal handoff, whole ROM classified

ROM classification: 100.00% (327696 / 327696 bytes classified; 0 bytes unknown).

[Pass-002](pass-002-verification.json) and [current map](../maps/current.json) 1d5320d9 match the internal store and frozen C2 map. Both toolkit validators passed. The coordinator compared baseline, both checkpoint images and final commentary build with input ec8a0950. The [editorial review](../commentary/editorial-audit.md) and [final audit](../commentary/audit.json) cover 594 regions and 994 reviewed unit slices. Source e98a9ba2 and [reading copy](../commentary/reading-after.asm) agree under the toolkit reading expansion. See [verification](../commentary/verification.json) and [remaining uncertainties](../commentary/uncertainties.md).

The [R2 check](redirect/r2-closure/handoff.md) was repeated on the final source. The initial parser required a colon at end of line and missed CheckFinalAnalysisPass at line 10041 because of an inline comment. Ignoring inline comments before label detection confirmed all 3743 direct transfers resolve to code. The original attempt remains unchanged. Physical totals are 36442 code, 3552 text and 287702 other data. All 2664 captured starts are in code. The two D1-RTS returns remain static inferences. [Lead history](leads.json) has no outstanding proposal. Instrument performance and natural progression to graduation were not verified. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

[Archive options](../archive-options.json) cover all 23 Markdown files under the two phase directories, retaining ten additional documents and excluding three copied round-one instructions. Historical D1 handoff links use analysis/ as their base. The equivalent D1 record above has local links. The original C1 tree is preserved under analysis/round-1/commentary/. No archive, publication or cleanup performed.
