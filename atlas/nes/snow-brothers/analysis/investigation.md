# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 disassembly, pass-001

No incoming lead IDs. All intervals below are physical and half open unless specified as CPU. Internal composition follows [counts](r1/counts.md), [checkpoint](pass-001-verification.json), [inputs](scenarios.json). Direct execution subset is 3,710 unique ROM instruction starts covering 7,821 bytes, including 930 starts and 2,037 bytes seen only after progression edits. RAM starts excluded. Natural input sample, 2,780 starts, 5,784 bytes. No trace aggregate losses. Zero detail capacity intentionally discards individual events. See each route JSON for dropped detail counts, contexts, addresses and hits. Natural detours into ordinary and two-player play plus alternate course, rescue and bosses are documented separately. Alternate route $754=3 at floor index 14 actually selected map $34, unlike the normal identity list. Chord experiment yielded player menu. Other course permutations and longer credit viewing have reduced value now that timed gameplay and credit display have been seen.

[Graph](r1/graph.py) starts from verified PRG fetches and [static roots](r1/roots.py). [Audit](r1/audit.py) and [gap checks](r1/gapcheck.py) review candidate intervals and references. Preserve files for reading, map1.py is a first-pass constructor only. Analysis.decode successors qualify only within the same 16 KiB switched pair or into fixed upper slots. Fixed callers do not project a guessed lower pair. $C6B8 serial writes select a lower pair. Fixed $C06F calls audio in 12/13 after selecting 6. $C089 restores the lower pair through $54. Static fixed code leaves lower slots unresolved. $A4BC writing $BAF9,X can affect CHR, no change to PRG inferred. Mirrored reset bodies use the respective upper pair on entry, SEI, RMW high-bit byte to restore fixed last pair, then $FF80 transfer (same instruction bytes after remapping). No pre-reset runtime alias is claimed. $C0C0 lies within TOA PLAN so IRQ value alone supplies no code evidence.

Independent constraints for static code include RTS minus-one tables at $8240 and $9F6A (12/13), the high then low pushes, object update fields $032A/$0369 and paired address reads at $A761/$A77C (10/11), $971B projectile dispatch (8/9), and command and callback jumps via fixed $CCF5 and $CFF2. Each set lands on consistent instruction boundaries and handlers sharing slot, cursor, stack or continuation contracts. Untraced helper slices include decimal output alternative $CB3D feeding the same fields at $CB3F, D0xx/D1xx animation callbacks advancing $1A or applying Y-indexed deltas, and $ED6A setting carry then restoring X from $52 and returning like the adjacent clear-carry exit. Physical $14645 probes both sides with $DCF0, $15BE0 routes to the two actor dispatch paths, $16571 constructs four-field object records for map $2E. No overlapping decodes or unofficial-opcode runs. Data inspection used indexed operand references, adjacent flow boundaries, repeated fixed fields, planar CHR, page and sparse patterns, animation command vocabulary and uniform tails. The label and evidence for each bounded interval are in [the map](../maps/pass-001.json). Generic groups do not imply exact record schema. $D57F-$D582 copied by $D55F into RAM $0191 onward is a template, not a ROM fetch.

### Redirect questions

- $1679C, CPU $A78C in [10,11,14,15]. Single RTS between JMP ($0010) and $A78D type data. No accepted fetch, direct predecessor or matched address in the inspected split type/state dispatch. A raw little-endian match at $1A557 spans other instructions in the menu bank. Investigate whether an indirect default, continuation or handler convention designates this byte, versus a separator.
- $1E6E8, fixed $E6D8. Adjacent RTS at $E6D7 is reached by the preceding conditional, which cannot prove a second return. $E6D9 starts a new collision helper. No ordinary little-endian reference identified. Check non-contiguous callback tables and return conventions. Avoid inferring code solely from a legal opcode. Neither gap contradicts classification on either side. Defer these narrow questions to redirect after commentary.
ROM classification: 100.00% (262158 / 262160 bytes classified; 2 bytes unknown).

|Physical bank|Code|Data incl. images, padding and text|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG 0|0|8192|8192|0|
|PRG 1|7|8185|8192|0|
|PRG 2|0|8192|8192|0|
|PRG 3|7|8185|8192|0|
|PRG 4|0|8192|8192|0|
|PRG 5|7|8185|8192|0|
|PRG 6|0|8192|8192|0|
|PRG 7|7|8185|8192|0|
|PRG 8|5421|2771|8192|0|
|PRG 9|7|8185|8192|0|
|PRG 10|7221|971|8192|0|
|PRG 11|5233|2958|8191|1|
|PRG 12|1057|7135|8192|0|
|PRG 13|2341|5851|8192|0|
|PRG 14|7045|1147|8192|0|
|PRG 15|5089|3102|8191|1|
|CHR 0|0|8192|8192|0|
|CHR 1|0|8192|8192|0|
|CHR 2|0|8192|8192|0|
|CHR 3|0|8192|8192|0|
|CHR 4|0|8192|8192|0|
|CHR 5|0|8192|8192|0|
|CHR 6|0|8192|8192|0|
|CHR 7|0|8192|8192|0|
|CHR 8|0|8192|8192|0|
|CHR 9|0|8192|8192|0|
|CHR 10|0|8192|8192|0|
|CHR 11|0|8192|8192|0|
|CHR 12|0|8192|8192|0|
|CHR 13|0|8192|8192|0|
|CHR 14|0|8192|8192|0|
|CHR 15|0|8192|8192|0|

## Round 1 redirect, pass-001

[Exact complement](redirect/r1-returns/check.txt) unchanged. [Rejection review](redirect/r1-returns/review.md) supersedes the two open method questions above. $1679C has no matching split vector for any index. The apparent LE word at $1A557 belongs to one STY instruction. $1E6E8 differs from the analogous second return at $1EB03 by its predecessor's zero branch displacement. No distinct one-byte code or data contract found. No further actionable method on current evidence.

## Round 2 disassembly handoff for pass-002

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

The user authorized a structural evidence exception for exactly the remaining two bytes. Loading and validating pass-001 and scanning physical offsets including the header for gaps and explicit Unknown regions yielded exactly [[92060,1],[124648,1]] in offset and length form, within the ten-byte limit. The saved pre-edit state matches pass-001. Only these two map.annotate records were added as generic Data of unknown meaning with Manual provenance, confidence 0.5 and no label or execution view. The original 749 records are unchanged. The two exceptions remain ambiguous between an isolated return and noncode.

- ID 750 covers [$1679C,$1679D), CPU $A78C with PRG [10,11,14,15]. Neither split dispatch selects it and the flag rows start one byte later.
- ID 751 covers [$1E6E8,$1E6E9), CPU $E6D8 with PRG [*,*,14,15]. BCC +0 reaches the preceding return on either outcome. The push routine starts one byte later.

No new leads, scenarios or execution claims. Round 1 covered bosses, artificial rescue and credits. Sampled fetches remain 7,821 bytes including 2,037 artificial-only. Of 751 annotated regions, 749 have prior structural support and two use the user exception. Totals are 33,442 code and 228,718 other classified bytes. Classification is complete under that exception. Current-source commentary and editorial verification remain pending.

Internal map.validate passed. map.save, map.export and the validated pass-002 map match SHA256 5eedd21f0a32d928a441c1254f3bd88417129255234b66c451b416ea99b877b1. python3 run.py checkpoint pass-002 returned byte_identical true. Input SHA256 remains 3f10699d1d0b39451c80dfd0fd78ceb1205e767ae53197b159b59206839f07f9. Disk free 20 GiB, scratch 464 KiB. There were no toolkit issues found.

[Prior state](r2/state-pass-001.json), [rejection review](redirect/r1-returns/review.md), [routes](scenarios.json), [state](state.json), [map](../maps/pass-002.json), [source](../generated/pass-002/game.asm), [verification](pass-002-verification.json), [toolkit report](toolkit-issues.md).

|Physical bank|Code|Data incl. images, padding and text|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG 0|0|8192|8192|0|
|PRG 1|7|8185|8192|0|
|PRG 2|0|8192|8192|0|
|PRG 3|7|8185|8192|0|
|PRG 4|0|8192|8192|0|
|PRG 5|7|8185|8192|0|
|PRG 6|0|8192|8192|0|
|PRG 7|7|8185|8192|0|
|PRG 8|5421|2771|8192|0|
|PRG 9|7|8185|8192|0|
|PRG 10|7221|971|8192|0|
|PRG 11|5233|2959|8192|0|
|PRG 12|1057|7135|8192|0|
|PRG 13|2341|5851|8192|0|
|PRG 14|7045|1147|8192|0|
|PRG 15|5089|3103|8192|0|
|CHR 0|0|8192|8192|0|
|CHR 1|0|8192|8192|0|
|CHR 2|0|8192|8192|0|
|CHR 3|0|8192|8192|0|
|CHR 4|0|8192|8192|0|
|CHR 5|0|8192|8192|0|
|CHR 6|0|8192|8192|0|
|CHR 7|0|8192|8192|0|
|CHR 8|0|8192|8192|0|
|CHR 9|0|8192|8192|0|
|CHR 10|0|8192|8192|0|
|CHR 11|0|8192|8192|0|
|CHR 12|0|8192|8192|0|
|CHR 13|0|8192|8192|0|
|CHR 14|0|8192|8192|0|
|CHR 15|0|8192|8192|0|
