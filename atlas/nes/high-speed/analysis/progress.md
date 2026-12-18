# Disassembly progress

At initialization, baseline and classification had not run. See the last entry for current status.

## Round 1 — disassembly active

Input is initialized analysis/state.json and maps/current.json, no baseline or prior leads. Output checkpoint and verification pending.

### Pass 1 working record

Verified [baseline](baseline-verification.json). Title and license identify Rare High Speed. Initial scan [walk1.py](walk1.py) and reviewed annotations [build1.py](build1.py) prepared 176,496 classified bytes before final checks. Stage 1 application underway. [Scenarios](scenarios.json) cover ordinary title, menu, pinball and artificial bonus progression including both ending messages. See [investigation](investigation.md). No initial leads.

### Pass 1 checkpoint — incomplete

After the first map, resolved pair 2 object dispatch, contact zones, metasprites and additional numerical and handler data. Added 11,765 bytes. See [investigation](investigation.md), [routes and captures](scenarios.json) and [gameplay](gameplay.md). No incoming leads. Next examine repeated mixed tails in PRG 3/5/7, pair 4 display sequences and bank 0 ball state handlers. No publication or toolkit changes.

ROM classification: 95.75% (188261 / 196624 bytes classified; 8363 bytes unknown).

1134 regions with evidence, 62 labels. 45456 code and 142805 non-code. Trace windows cover 6373 distinct ROM instruction starts (13426 instruction bytes), 4071 natural and 2302 additional artificial starts. Observed map provenance covers 12973 bytes. Already supported static paths retain Static when subsequently exercised.

| Physical bank | Code | Data including text/images | Unknown |
|---|---:|---:|---:|
| Header | 0 | 16 | 0 |
| PRG 0 | 5489 | 2250 | 453 |
| PRG 1 | 6758 | 1427 | 7 |
| PRG 2 | 5314 | 2869 | 9 |
| PRG 3 | 3898 | 2110 | 2184 |
| PRG 4 | 2977 | 3398 | 1817 |
| PRG 5 | 3383 | 3133 | 1676 |
| PRG 6 | 2451 | 5741 | 0 |
| PRG 7 | 383 | 6069 | 1740 |
| PRG 8 | 2005 | 6036 | 151 |
| PRG 9 | 0 | 8192 | 0 |
| PRG 10 | 0 | 8192 | 0 |
| PRG 11 | 0 | 8192 | 0 |
| PRG 12 | 1265 | 6637 | 290 |
| PRG 13 | 0 | 8192 | 0 |
| PRG 14 | 4749 | 3440 | 3 |
| PRG 15 | 6784 | 1375 | 33 |
| CHR 0 | 0 | 8192 | 0 |
| CHR 1 | 0 | 8192 | 0 |
| CHR 2 | 0 | 8192 | 0 |
| CHR 3 | 0 | 8192 | 0 |
| CHR 4 | 0 | 8192 | 0 |
| CHR 5 | 0 | 8192 | 0 |
| CHR 6 | 0 | 8192 | 0 |
| CHR 7 | 0 | 8192 | 0 |

[Exact physical gaps](pass-001-unknown.json), 45 ranges, end exclusive. [Verification](pass-001-verification.json), [checkpoint map](../maps/pass-001.json), [source](../generated/pass-001/game.asm). Validated and rebuilt byte-identically. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

### Round 1 — commentary active

Input pass-001 verified, counts independently checked. Disassembly consumed and produced no lead IDs. Current-source review, reading copy and fresh verification pending.

### Round 1 — commentary handoff

Input pass-001 unchanged. [Readability handoff](round1-commentary.md) covers all classified source and explains the 45 gaps. Fresh byte-identical verification and reading copy complete. No incoming lead IDs. New question C1-RAM and related constraints in [uncertainties](../commentary/uncertainties.md). No map changes. Final editorial audit pending.

### Round 1 — redirect active

[Commentary handoff](round1-commentary.md) on pass-001 covers all classified source. Fresh byte-identical verification digest matches source, reading copy refreshed. No incoming IDs, C1-RAM produced for investigation. Redirect starts from 45 gaps.

### Round 1 — redirect contract checks

[Attempt plan](redirect/r1-contracts/plan.md) on pass-001. Independent split-vector reconstruction found all 14 pairs of ball transitions, including ten reverse no-ops entering $BABD. Pair 2 $BFDB/$BFF9 crosses an 8 KiB boundary, and $C87B/$C883 are biased by one. Pair 4 has a complete glyph/message pipeline. Repeated tails preserve complete instruction subranges with clipped operands, which need separate dispositions. C1-RAM verified as a stored 41-byte template with matching installer and private stack. Checking exact splits and evidence before handoff. No change to map or execution totals.

### Round 1 — redirect handoff, pass-001 unchanged

[Results](redirect/r1-contracts/results.md), [physical splits and neighboring IDs](redirect/r1-contracts/ledger.json), [boundary checks](redirect/r1-contracts/checks.txt), [leads](leads.json). Eight new ready IDs R1-BALL, R1-OBJECT, R1-LIGHT, R1-HUD, R1-RACE, R1-COPY, R1-MASK, R1-SHORT. Static proposals total 8,357 bytes (3,909 code, 4,448 non-code), zero accepted by redirect. Current map still 188,261 classified and 8,363 unknown in 45 gaps, unchanged observed totals and [pass-001 verification](pass-001-verification.json). Six bytes outside proposals at physical $D74–D75, $2113, $5CEA, $6337, $1933A. Reassess stack and return evidence after independent classification review. No new runtime needed for these structural tests, reviewed [scenarios](scenarios.json) including both awards. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

Count correction to the working note above. Nine of the fourteen reverse transitions enter $BABD (five others use distinct entries), as shown by the actual vector list in checks.txt.

## Round 2 — disassembly active

Input pass-001 and the eight ready R1 IDs listed above. Independent review and fresh checkpoint pending.

### Pass 2 disassembly handoff — incomplete

[Independent review and comparison of residual returns](pass2-review.md), [lead outcomes](leads.json), [annotations](pass2.py). R1-BALL, R1-OBJECT, R1-LIGHT, R1-HUD, R1-RACE, R1-COPY, R1-MASK and R1-SHORT verified in full. Added 3909 code and 4448 non-code bytes, all Static. No new leads. All prior regions preserved. Reviewed [progression](scenarios.json) through both awards and multiplayer standings. No replay. Rechecked trace coverage using [count2.py](count2.py).

Map validated in the server and on checkpoint. Current, saved and checkpoint map hash 378fea73c05f222d5628f1e63d9989a979967b628dd3069aa3571aa7021f61a9. Rebuild SHA-256 44ec71adcbde58f552618e04084c35060e34969ec17c7d7efd8de3eb2e981a9b. Pending current-source commentary and redirect review of physical $D74–D75, $2113, $5CEA, $6337 and $1933A. Rounded percentage does not imply completion.

ROM classification: 100.00% (196618 / 196624 bytes classified; 6 bytes unknown).

1260 regions with evidence, 183 labels. 49365 code and 147253 non-code. Trace windows cover 6373 distinct ROM instruction starts (13426 instruction bytes), 4071 natural and 2302 additional artificial starts. Observed map provenance covers 12973 bytes. Already supported static paths retain Static when subsequently exercised.

| Physical bank | Code | Data including text/images | Unknown |
|---|---:|---:|---:|
| Header | 0 | 16 | 0 |
| PRG 0 | 5940 | 2250 | 2 |
| PRG 1 | 6764 | 1427 | 1 |
| PRG 2 | 5314 | 2877 | 1 |
| PRG 3 | 5022 | 3169 | 1 |
| PRG 4 | 3737 | 4455 | 0 |
| PRG 5 | 3924 | 4268 | 0 |
| PRG 6 | 2451 | 5741 | 0 |
| PRG 7 | 1135 | 7057 | 0 |
| PRG 8 | 2156 | 6036 | 0 |
| PRG 9 | 0 | 8192 | 0 |
| PRG 10 | 0 | 8192 | 0 |
| PRG 11 | 0 | 8192 | 0 |
| PRG 12 | 1353 | 6838 | 1 |
| PRG 13 | 0 | 8192 | 0 |
| PRG 14 | 4752 | 3440 | 0 |
| PRG 15 | 6817 | 1375 | 0 |
| CHR 0 | 0 | 8192 | 0 |
| CHR 1 | 0 | 8192 | 0 |
| CHR 2 | 0 | 8192 | 0 |
| CHR 3 | 0 | 8192 | 0 |
| CHR 4 | 0 | 8192 | 0 |
| CHR 5 | 0 | 8192 | 0 |
| CHR 6 | 0 | 8192 | 0 |
| CHR 7 | 0 | 8192 | 0 |

[Exact physical gaps](pass-002-unknown.json), 5 ranges, end exclusive. [Verification](pass-002-verification.json), [checkpoint map](../maps/pass-002.json), [source](../generated/pass-002/game.asm). Validated and rebuilt byte-identically. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

### Round 2 — commentary active

Input pass-002 verified and physical counts checked. All eight R1 leads accepted. Preserve round 1 before refreshing commentary.

### Round 2 — commentary handoff

[Pass-002 readability handoff](round2-commentary.md). Prior regions compared by physical location and dependencies, old commentary preserved. All 196,618 classified bytes reviewed, five unknown ranges locally explained, fresh verification byte-identical and reading copy refreshed. No deferred classified intervals. C1-RAM resolved through R1-MASK, C2-EXITS recorded for redirect. Editorial audit pending.

### Round 2 — redirect active

[Full current commentary](round2-commentary.md) verified against pass-002, frozen files match and fresh source digest confirmed. C1-RAM resolved, C2-EXITS produced. Five gaps await structural comparison.

### Round 2 — redirect handoff, incomplete

[Pass-002 C2-EXITS review](redirect/r2-exits/results.md) and [primary controls](redirect/r2-exits/controls.txt). Compared table starts, post-data exits, stack paths and biased consumers. Contact records constrain speed-loss indices to 0–92. No independent discriminator for the six remaining bytes. No ready leads, proposals or accepted changes. 196,618 / 196,624 classified. [Leads](leads.json) updated. Coordinator rejection review pending.

### Round 2 — coordinator rejection decision and final acceptance

Inspected [review](redirect/r2-exits/results.md), [comparison code](redirect/r2-exits/controls.py), [primary observations](redirect/r2-exits/controls.txt), original gap bytes and matching assembly. Accept the terminal incomplete recommendation. At $D74 the existing loop consumes its saved Y at CPU $AD5E. Neither a separate pull nor the following return has an independent stack contract. At $2113, $5CEA and $6337, the three jumps and bounded following tables favor possible return remnants, but neither an independent alternate exit nor a reliable distinction from leftover data follows. Other jump sites leading directly into arrays contradict a mandatory separator. The 32 mapped jump-return examples are selected cases, so their known targets cannot impose a caller requirement. At $1933A the masked lookup ends after eight values and the next routine begins one byte later, leaving the intervening $60 ambiguous. Unlike the accepted counter increment or longer copied fragments, no additional operation or counterpart discriminates these roles. No concrete revised test remains. No change to pass-002. Final editorial acceptance and document selection pending.

### Final editorial acceptance — pass-002

[Editorial findings](../commentary/progress.md) and [audit](../commentary/audit.json). All 1,265 regions and 2,079 unit slices reviewed. Fresh source verification byte-identical and reading copy refreshed. Classification unchanged with [six unresolved bytes](redirect/r2-exits/results.md). No toolkit changes.

## Terminal handoff — High Speed, classification incomplete

ROM classification: 100.00% (196618 / 196624 bytes classified; 6 bytes unknown).

The rounded result comprises 49,365 code and 147,253 non-code bytes. Physical $0D74–$0D75, $2113, $5CEA, $6337 and $1933A remain ambiguous after the [rejection review](redirect/r2-exits/results.md) and coordinator decision above. All eight [leads](leads.json) verified. No ready lead remains. [Pass-002](../maps/pass-002.json) matches the current and frozen commentary maps. Configured store and map validators passed. Checkpoint and [final source verification](../commentary/verification.json) match the original ROM. The [reading copy](../commentary/reading-after.asm) matches source expansion and the [audited](../commentary/audit.json) unit slices cover the classified set exactly once. Execution counts remain those of pass 1. See [assisted routes](scenarios.json) for limitations.

[Document selection and game entry](../archive-options.json) checked against the archive script. All 21 Markdown files accounted for, nine additional records selected, only three superseded instruction copies explicitly omitted. No archive, cleanup or publication performed. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Workflow concluded with unresolved classification.

## Round 3 — disassembly resumed by user exception

Restored pass-002. The internal store, current map and checkpoint match. Independent physical complement before annotation is exactly [[3444,2],[8467,1],[23786,1],[25399,1],[103226,1]] as decimal offset and length pairs. Only these six bytes are authorized for generic Manual Data with unknown meaning. Prior structural ambiguity stands. No research reopened.

### Round 3 disassembly handoff — pass-003

ROM classification: 100.00% (196624 / 196624 bytes classified; 0 bytes unknown).

Completion uses the user's explicit exception. Evidence supports 196,618 bytes, comprising 49,365 code and 147,253 non-code. The other six bring mapped non-code to 147,259 by manual decision only. Their meaning and code-versus-data status remain unresolved.

Independent union of non-Unknown physical ranges in the restored [pass-002 map](../maps/pass-002.json) left exactly the authorized decimal offset and length pairs [[3444,2],[8467,1],[23786,1],[25399,1],[103226,1]]. File offsets include the 16-byte header. The [exit review](redirect/r2-exits/results.md) remains applicable.

| File bytes inclusive | PRG bank | Region ID | Unresolved interpretation |
|---|---:|---:|---|
| $0D74–$0D75 | 0 | 1261 | No independent stack contract establishes a pull and return. |
| $2113 | 1 | 1262 | A return after a jump or residual data could precede the table. |
| $5CEA | 2 | 1263 | The jump and following table leave the possible return ambiguous. |
| $6337 | 3 | 1264 | No independent exit distinguishes a return from leftover data. |
| $1933A | 12 | 1265 | The eight-value lookup stops short of the possible return before the next routine. |

Only these gaps received map.annotate with kind Data, provenance Manual, confidence zero, unknown meaning and no labels or execution views. All 1,260 previous region records compared equal. The 1,265 current records cover the image once. No new execution, research or [lead](leads.json) changes. Prior windows still cover 6,373 instruction starts, including 4,071 natural and 2,302 additional assisted starts.

| Physical bank | Code | Supported non-code | Manual Data | Classified | Unknown |
|---|---:|---:|---:|---:|---:|
| Header | 0 | 16 | 0 | 16 | 0 |
| PRG 0 | 5940 | 2250 | 2 | 8192 | 0 |
| PRG 1 | 6764 | 1427 | 1 | 8192 | 0 |
| PRG 2 | 5314 | 2877 | 1 | 8192 | 0 |
| PRG 3 | 5022 | 3169 | 1 | 8192 | 0 |
| PRG 4 | 3737 | 4455 | 0 | 8192 | 0 |
| PRG 5 | 3924 | 4268 | 0 | 8192 | 0 |
| PRG 6 | 2451 | 5741 | 0 | 8192 | 0 |
| PRG 7 | 1135 | 7057 | 0 | 8192 | 0 |
| PRG 8 | 2156 | 6036 | 0 | 8192 | 0 |
| PRG 9 | 0 | 8192 | 0 | 8192 | 0 |
| PRG 10 | 0 | 8192 | 0 | 8192 | 0 |
| PRG 11 | 0 | 8192 | 0 | 8192 | 0 |
| PRG 12 | 1353 | 6838 | 1 | 8192 | 0 |
| PRG 13 | 0 | 8192 | 0 | 8192 | 0 |
| PRG 14 | 4752 | 3440 | 0 | 8192 | 0 |
| PRG 15 | 6817 | 1375 | 0 | 8192 | 0 |
| CHR 0 | 0 | 8192 | 0 | 8192 | 0 |
| CHR 1 | 0 | 8192 | 0 | 8192 | 0 |
| CHR 2 | 0 | 8192 | 0 | 8192 | 0 |
| CHR 3 | 0 | 8192 | 0 | 8192 | 0 |
| CHR 4 | 0 | 8192 | 0 | 8192 | 0 |
| CHR 5 | 0 | 8192 | 0 | 8192 | 0 |
| CHR 6 | 0 | 8192 | 0 | 8192 | 0 |
| CHR 7 | 0 | 8192 | 0 | 8192 | 0 |

The configured toolkit validated the restored and updated stores. Saved state and [current export](../maps/current.json) match the validated [pass-003 map](../maps/pass-003.json) exactly. Map SHA-256 is `4879e857bb5c1209c01529fbd8191cd40d55fedf6c9a2afb78db83e519323bc6`. The [new source](../generated/pass-003/game.asm) [rebuilt byte-identically](pass-003-verification.json). Original ROM SHA-256 remains `44ec71adcbde58f552618e04084c35060e34969ec17c7d7efd8de3eb2e981a9b`. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Hand off to commentary for current-source review.

[Retained disassembly record](round3-disassembly.md).

### Round 3 commentary active

Preserved [round 2](round-2/commentary/) and prepared the pass-003 baseline. The generated assembly delta consists of five Manual Data headers. Reconciling the physical inventory and verifying the maintained listing.

### Round 3 commentary complete

[Handoff](round3-commentary.md). All 196,624 bytes reviewed, including six manual bytes with unresolved meaning. Byte-identical rebuild passed and reading copy refreshed. Redirect next. Final editorial audit pending.

### Round 3 redirect complete — pass-003

[Closeout](redirect/r3-closeout/results.md) verified full coverage of 196,624 bytes with zero unknowns. Six bytes count as Manual Data solely by user decision. The [prior ambiguity](redirect/r2-exits/results.md) remains. All eight [leads](leads.json) remain verified, none ready. No new proposals or experiments. Final editorial audit pending.

## Round 3 terminal handoff — High Speed, pass-003

ROM classification: 100.00% (196624 / 196624 bytes classified; 0 bytes unknown).

Evidence supports 49,365 code and 147,253 non-code bytes. The remaining six are generic Manual Data under the user's explicit exception, at decimal file offset and length pairs [[3444,2],[8467,1],[23786,1],[25399,1],[103226,1]]. The [prior ambiguity](redirect/r2-exits/results.md) between possible exits and residual data remains. See the [retained conclusions](round3-disassembly.md) for bank counts and the [redirect closeout](redirect/r3-closeout/results.md) for lead disposition. No further research or execution claims.

The configured store and map validators passed. State, current map, [checkpoint](../maps/pass-003.json) and frozen commentary baseline match. The [checkpoint rebuild](pass-003-verification.json) and [final commentary rebuild](../commentary/verification.json) match the unchanged original. The [strict audit](../commentary/audit.json) and archive editorial status both passed with 1,265 of 1,265 regions and 2,084 of 2,084 slices reviewed. Confirmed exact coverage and [reading copy](../commentary/reading-after.asm) equality with source expansion. No pending editorial ranges.

[Archive options](../archive-options.json) preserve the recovery record and the US NES profile checked against [gameplay sources](gameplay.md). All 29 Markdown files accounted for under the script contract, including 14 additional retained documents and six omitted historical instruction copies. No archive, cleanup or publication performed. [Toolkit report](toolkit-issues.md) — no toolkit issues found.
