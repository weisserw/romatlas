# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 · disassembly underway

Initialized input e3c57874, no checkpoint or incoming leads. Start inspect and baseline once.

## Round 1 · disassembly verified, incomplete

[Checkpoint pass-001](pass-001-verification.json) passed map validation, generation and byte comparison. [Handoff](d1/handoff.md), [structural evidence and exact unknowns](investigation.md), [scenarios](scenarios.json), [gameplay](gameplay.md), [toolkit report](toolkit-issues.md). No incoming leads. No toolkit issues found.

The walk combines repeated reset islands, mapper-aware menu and court entry contracts, seven indirect transfers, inline calling conventions, PPU assets and MMC1 CHR storage. Natural controller play reached live court action. Three independent clock/score edits reached halftime, overtime and restart. Five isolated return opcodes and one possible CLI lack decisive structural context. Next phase is full current-source commentary, followed by redirect.

ROM classification: 100.00% (262154 / 262160 bytes classified; 6 bytes unknown).

Incomplete. 25860 code bytes and 236294 non-code bytes in 748 evidence-bearing regions. 2720 distinct traced ROM instruction starts spanning 5669 bytes. 5230 of these bytes have natural fetch evidence. Detail capacity intentionally zero. No aggregate loss or budget stops in retained captures. Source editorial review remains separate.

| Physical area | Code | Non-code | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| PRG 00 | 0 | 8192 | 8192 | 0 |
| PRG 01 | 54 | 8138 | 8192 | 0 |
| PRG 02 | 0 | 8192 | 8192 | 0 |
| PRG 03 | 54 | 8138 | 8192 | 0 |
| PRG 04 | 0 | 8192 | 8192 | 0 |
| PRG 05 | 54 | 8138 | 8192 | 0 |
| PRG 06 | 0 | 8192 | 8192 | 0 |
| PRG 07 | 54 | 8138 | 8192 | 0 |
| PRG 08 | 0 | 8192 | 8192 | 0 |
| PRG 09 | 54 | 8138 | 8192 | 0 |
| PRG 10 | 2622 | 5568 | 8190 | 2 |
| PRG 11 | 1355 | 6836 | 8191 | 1 |
| PRG 12 | 4136 | 4056 | 8192 | 0 |
| PRG 13 | 6107 | 2084 | 8191 | 1 |
| PRG 14 | 7565 | 625 | 8190 | 2 |
| PRG 15 | 3805 | 4387 | 8192 | 0 |
| CHR 00 | 0 | 8192 | 8192 | 0 |
| CHR 01 | 0 | 8192 | 8192 | 0 |
| CHR 02 | 0 | 8192 | 8192 | 0 |
| CHR 03 | 0 | 8192 | 8192 | 0 |
| CHR 04 | 0 | 8192 | 8192 | 0 |
| CHR 05 | 0 | 8192 | 8192 | 0 |
| CHR 06 | 0 | 8192 | 8192 | 0 |
| CHR 07 | 0 | 8192 | 8192 | 0 |
| CHR 08 | 0 | 8192 | 8192 | 0 |
| CHR 09 | 0 | 8192 | 8192 | 0 |
| CHR 10 | 0 | 8192 | 8192 | 0 |
| CHR 11 | 0 | 8192 | 8192 | 0 |
| CHR 12 | 0 | 8192 | 8192 | 0 |
| CHR 13 | 0 | 8192 | 8192 | 0 |
| CHR 14 | 0 | 8192 | 8192 | 0 |
| CHR 15 | 0 | 8192 | 8192 | 0 |

## Round 1 · commentary underway

Input pass-001 verified byte-identical. [Disassembly handoff](d1/handoff.md). Six singletons remain unknown.

## Round 1 · commentary verified

Input and output structural checkpoint pass-001. [Commentary handoff](c1/handoff.md), [review](../commentary/review.json), [reading copy](../commentary/reading-after.asm) and [fresh byte-identical verification](c1/verification.json). All 748 classified regions and six ambiguous singletons have current-source review. No incoming or newly ready lead IDs. No map, ROM or replay changes. No toolkit issues found. Editorial audit pending final acceptance. Next phase is redirect for the [six exact unknowns](investigation.md).

ROM classification: 100.00% (262154 / 262160 bytes classified; 6 bytes unknown).

## Round 1 · redirect underway

Input pass-001 and [commentary](c1/handoff.md). No incoming ready leads. Investigate six residual bytes and related evidence.

## Round 1 · redirect incomplete

[Pass-001](pass-001-verification.json) unchanged. [Investigation](redirect/r1-boundaries/handoff.md), [primary checks](redirect/r1-boundaries/details.txt), [lead ledger](leads.json). No new proposals, acceptances or ready IDs. Alternate stack, table, script, sample extent, startup and repeated epilogue analyses did not resolve the six singletons. No new execution evidence. Commentary should clarify the twelve pitch words and sample ranges reaching replicated startup bytes. Coordinator rejection review pending. No toolkit issues found, see [report](toolkit-issues.md).

ROM classification: 100.00% (262154 / 262160 bytes classified; 6 bytes unknown).

## Round 1 · final editorial acceptance passed, classification incomplete

Input and output structural checkpoint pass-001. [Coordinator review](coordinator-review.md), [final editorial record](../commentary/editorial-audit.md), [audit](../commentary/audit.json), [fresh byte-identical verification](c1/final/verification.json) and [refreshed reading copy](../commentary/reading-after.asm). The pitch table has twelve words. Four sample selectors can traverse 44 startup bytes each. Sound directory extents, decoder and mixer aliases, score animation countdown and affected unit records were corrected. All 754 inventory entries and 975 unit records passed. Six one-byte uncertainties retained, as listed in [redirect](redirect/r1-boundaries/handoff.md). No ready lead IDs consumed or produced. No toolkit issues found, see [report](toolkit-issues.md). No archive or publication performed.

ROM classification: 100.00% (262154 / 262160 bytes classified; 6 bytes unknown).

## Round 1 · terminal handoff, incomplete ROM classification

The [coordinator rejection review](coordinator-review.md) accepts the [redirect decision](redirect/r1-boundaries/handoff.md) after checking the primary evidence. No ready lead IDs remain in [the ledger](leads.json). Final checkpoint [pass-001](pass-001-verification.json) matches current.json. Both store and map validation returned ok and both frozen baselines match. [Audited source](../commentary/source/game.asm) and symbols match the [final verification hashes](../commentary/verification.json). The [archive options](../archive-options.json) account for all 16 Markdown files under the selection rules. The sole omission, d1/counts.md, is reproduced verbatim in the retained disassembly handoff. No archive, publication or cleanup performed.

ROM classification: 100.00% (262154 / 262160 bytes classified; 6 bytes unknown).

## Round 2 · [disassembly pass-002](d2/handoff.md)

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

The map is complete under the user's explicit exception for six bytes. Independent structural evidence covers 262154 bytes in the original 748 regions, comprising 25860 code bytes and 236294 non-code bytes. The six additional bytes bring mapped non-code to 236300 bytes in total. All 754 regions carry evidence or an explicit decision record. Editorial acceptance is separate.

The user waived structural proof only for the following physical file [offset,length] pairs, including the header. The loaded map and both pass-001 and current files had exactly this complement before annotation, below the ten-byte limit.

`[[86507,1],[89896,1],[90227,1],[110393,1],[114704,1],[120513,1]]`

[Prior review](coordinator-review.md) left five possible RTS instructions and one possible CLI ambiguous. The row and script dispatches and adjacent exits did not establish separate return entries. Startup jumps to $C001, bypassing $C000. None of those observations resolved code versus data. The [annotation script](d2/annotate.py) used map.annotate for IDs 749–754 in the listed order, each unlabeled generic Data with Manual provenance and zero confidence. Meaning and reachability remain unknown. No new static or execution evidence was inferred.

| Physical offset | PRG bank | CPU alias | Effective 8 KiB slots |
|---|---:|---|---|
| $151EB | 10 | $91DB | 10/11/14/15 |
| $15F28 | 10 | $9F18 | 10/11/14/15 |
| $16073 | 11 | $A063 | 10/11/14/15 |
| $1AF39 | 13 | $AF29 | 12/13/14/15 |
| $1C010 | 14 | $C000 | fixed 14/15 |
| $1D6C1 | 14 | $D6B1 | fixed 14/15 |

[Pass-001](pass-001-verification.json) was preserved. All prior regions compared equal. The internal map passed validation before editing, after editing and after save/reload. The [export](../maps/current.json) matches [pass-002](../maps/pass-002.json) and the saved store with SHA-256 `9edb25386a61b4af3af07c5077dbaaa2e6477a25b96a42df04be027c8914c485`. The checkpoint validated the map and [verified](pass-002-verification.json) a byte-identical [rebuild](../generated/pass-002/game.asm) against the unchanged input.

No [ready leads](leads.json) consumed or produced. No research, gameplay or patches repeated. [Prior execution](scenarios.json) remains 2720 distinct ROM instruction starts spanning 5669 bytes, including 5230 bytes fetched naturally. Next step is current-source commentary and verification. [Toolkit report](toolkit-issues.md) records no toolkit issues found.

| Physical area | Code | Evidence-backed non-code | Manual Data | Classified | Unknown |
|---|---:|---:|---:|---:|---:|
| Header | 0 | 16 | 0 | 16 | 0 |
| PRG 00 | 0 | 8192 | 0 | 8192 | 0 |
| PRG 01 | 54 | 8138 | 0 | 8192 | 0 |
| PRG 02 | 0 | 8192 | 0 | 8192 | 0 |
| PRG 03 | 54 | 8138 | 0 | 8192 | 0 |
| PRG 04 | 0 | 8192 | 0 | 8192 | 0 |
| PRG 05 | 54 | 8138 | 0 | 8192 | 0 |
| PRG 06 | 0 | 8192 | 0 | 8192 | 0 |
| PRG 07 | 54 | 8138 | 0 | 8192 | 0 |
| PRG 08 | 0 | 8192 | 0 | 8192 | 0 |
| PRG 09 | 54 | 8138 | 0 | 8192 | 0 |
| PRG 10 | 2622 | 5568 | 2 | 8192 | 0 |
| PRG 11 | 1355 | 6836 | 1 | 8192 | 0 |
| PRG 12 | 4136 | 4056 | 0 | 8192 | 0 |
| PRG 13 | 6107 | 2084 | 1 | 8192 | 0 |
| PRG 14 | 7565 | 625 | 2 | 8192 | 0 |
| PRG 15 | 3805 | 4387 | 0 | 8192 | 0 |
| CHR 00 | 0 | 8192 | 0 | 8192 | 0 |
| CHR 01 | 0 | 8192 | 0 | 8192 | 0 |
| CHR 02 | 0 | 8192 | 0 | 8192 | 0 |
| CHR 03 | 0 | 8192 | 0 | 8192 | 0 |
| CHR 04 | 0 | 8192 | 0 | 8192 | 0 |
| CHR 05 | 0 | 8192 | 0 | 8192 | 0 |
| CHR 06 | 0 | 8192 | 0 | 8192 | 0 |
| CHR 07 | 0 | 8192 | 0 | 8192 | 0 |
| CHR 08 | 0 | 8192 | 0 | 8192 | 0 |
| CHR 09 | 0 | 8192 | 0 | 8192 | 0 |
| CHR 10 | 0 | 8192 | 0 | 8192 | 0 |
| CHR 11 | 0 | 8192 | 0 | 8192 | 0 |
| CHR 12 | 0 | 8192 | 0 | 8192 | 0 |
| CHR 13 | 0 | 8192 | 0 | 8192 | 0 |
| CHR 14 | 0 | 8192 | 0 | 8192 | 0 |
| CHR 15 | 0 | 8192 | 0 | 8192 | 0 |
| Total | 25860 | 236294 | 6 | 262160 | 0 |

## Round 2 · [commentary and final editorial acceptance](c2/handoff.md)

[Pass-002](pass-002-verification.json) covers all 262160 bytes including six manual exceptions of unknown meaning. [Audit](../commentary/audit.json) accepted 754 regions and 981 units. [Rebuild](../commentary/verification.json) byte-identical, [reading copy](../commentary/reading-after.asm) refreshed. No pending editorial work, new leads or toolkit issues.

## Round 2 · [redirect closure](redirect/r2-closure/handoff.md)

Pass-002 covers 262160 bytes across 754 contiguous regions. Zero gaps under the six-byte Manual Data exception. Structural ambiguity unchanged. No new research, proposed bytes or ready leads. Terminal under the exception.

## Round 2 · terminal coordinator handoff under the authorized exception

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

[Pass-002](pass-002-verification.json) replaces pass-001 for current use. I compared all 748 existing regions and verified that the only additions were the [six authorized Manual Data records](d2/handoff.md). The [prior review](coordinator-review.md) remains applicable. Independent structural evidence covers 262154 bytes. The six exceptions have unknown meaning and unresolved code versus data status. [Redirect](redirect/r2-closure/handoff.md) closed without consuming or producing any lead IDs. No additional execution is claimed.

Both configured store and map validators passed. State, export, checkpoint and both commentary baselines match. The generated image equals the input. I checked the [strict audit](../commentary/audit.json) and [verification](../commentary/verification.json) against the current source hashes, compared the [reading copy](../commentary/reading-after.asm) with the source and confirmed complete editorial status for 754 regions and 981 units. [Commentary handoff](c2/handoff.md). No toolkit issues found, see [report](toolkit-issues.md).

[Archive options](../archive-options.json) account for all 25 Markdown paths under the toolkit selection rules. Eleven additional documents retain the phase decisions and previous editorial conclusions. Four omissions are the duplicate counts already in the first disassembly handoff and three superseded instruction files from the preserved commentary copy. The game profile and fallback record are included. No archive, publication or cleanup performed.
