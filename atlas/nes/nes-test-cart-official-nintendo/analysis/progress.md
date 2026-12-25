# Disassembly progress

At initialization the workspace had neither a baseline nor classifications.

## Round 1 · disassembly active

Input is initialized empty state, 40,976 bytes, SHA-256 as in workspace.json. No prior checkpoints or leads.
## Round 1 · pass-001

ROM classification: 100.00% (40976 / 40976 bytes classified; 0 bytes unknown).

Physical start | Code | Other classified | Unknown | Sampled instruction bytes
---|---:|---:|---:|---:
0000 header | 0 | 16 | 0 | 0
0010 PRG0 | 3238 | 4954 | 0 | 1609
2010 PRG1 | 469 | 7723 | 0 | 297
4010 PRG2 | 0 | 8192 | 0 | 0
6010 PRG3 | 241 | 7951 | 0 | 105
8010 CHR | 0 | 8192 | 0 | 0
Total | 3948 | 37028 | 0 | 2011

No incoming lead IDs. [Discovery](inspect1.py) at fixed [0,1,2,3], CPU = physical + $7FF0 for PRG. NMI $8328 saves A/X/Y and ends RTI. Reset and IRQ $8370 disable interrupts, poll PPU then initialize. Static budget 8000, 1706 candidates without diagnostics or truncation, no conflicting boundaries. [Results](discovery1.json) give physical starts/lengths and resolved references (negative keys are non-PRG). Inspected indexed operands separately, since targets unresolved until indexing. [Map construction](map1.py) documents all nine static additions including parallel RAM result wrappers, delay counters with explicit nested back edges, zero-page scrub, controller retries, shared mask tail and APU silence. Their natural use remains unresolved. No observed fetch outside vector traversal.

Screen scripts parsed to exact zero terminators under $8054. Pointer hypotheses at file $167E include fourth palette, structurally valid despite only offsets 0,2,4 in the main route. Sprite blocks agree with $82D1 four-byte element consumption and adjacent targets. Uniform FF extents checked around aligned sound blocks and stub. Header and fixed CHR pattern storage from inspect. All 208 entries have evidence. Scripts describe initial construction on empty state only. Preserve current state and use map.load to resume.

[Route D1](scenarios.json) is the retained sampled run, with [PPU text, PCs, RAM and cumulative coverage](route1.log) and [physical hits](fetch1.json). Log after PC concatenates $30-33,40-43,60,70,E4-E8 then cumulative unique instructions and PPU $2080 prefix. Initial 5-frame default timeout probe discarded, increased budget for retained run. Pilot play1.py established normal route, then sampled variant added port 2. All 744 frames finished, 59 traced, 951 distinct opcodes. Zero capacity intentionally discarded 541434 detail events, aggregate drops zero. Repeating title yielded no classification opportunity. No RAM edits needed. Failure branches, hardware defects and alternate utility entry conditions untested.

[Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) validated and byte-identical. Internal map.validate passed. [Map](../maps/pass-001.json) and [source](../generated/pass-001/game.asm). Full commentary and editorial review pending, especially static utility contracts and third/fourth palette distinction. No unknown ranges or lead retries. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 1 · commentary active

Input pass-001. Coordinator confirmed 40,976 distinct classified bytes and reported the percentage. No incoming redirects.

## Round 1 · commentary handoff

[Commentary](../commentary/progress.md) complete across 208 regions. All 40,976 bytes reviewed, no gaps or deferred ranges. [Verification](../commentary/verification.json) byte-identical, [reading copy](../commentary/reading-after.asm) refreshed. No open structural question. See [uncertainties](../commentary/uncertainties.md) for utilities with unconfirmed callers and fourth palette. Editorial audit pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 1 · redirect active

Pass-001 and verified commentary, zero unknowns. Check residual behavior and structure. No incoming lead IDs.

## Round 1 · redirect handoff

Pass-001 and verified commentary. [Independent checks and outcome](redirect/r1-contracts/handoff.md) confirm all nine static utility intervals and fourth palette progression. Unknown complement empty. Accepted 40,976 bytes, proposed 0. No new execution claims, no ready leads. Natural entry and hardware intent remain uncertain. Final editorial audit and verification pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 1 · terminal handoff

ROM classification: 100.00% (40976 / 40976 bytes classified; 0 bytes unknown).

Whole-ROM structural classification and current-source editorial acceptance complete. Input and output remain pass-001. Internal store and portable map validated and match the frozen commentary inputs. Redirect r1-contracts reproduced its recorded checks. No lead IDs consumed or produced, no rejections or outstanding proposals. [Lead record](leads.json) and [redirect handoff](redirect/r1-contracts/handoff.md). The sampled route reached the terminal screen and restarted. Its 2,011 code bytes are a lower bound on execution. Static status does not imply absence of a caller.

[Editorial review](../commentary/editorial-audit.md) and [audit](../commentary/audit.json) passed across all 208 regions. [Current verification](../commentary/verification.json) confirms the byte-identical rebuild and [reading copy](../commentary/reading-after.asm) is current. See [limitations](../commentary/uncertainties.md) and [game identification](gameplay.md). No toolkit issues found in this round, no blockers. [Report](toolkit-issues.md). Archive selections are in the workspace root. No archive or publication performed.
