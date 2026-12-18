# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 · Disassembly in progress

Input is the initialized workspace with no verified checkpoint or ready leads. Separate disassembly worker assigned.

## Round 1 · Disassembly pass 001 handoff

Structural coverage complete, pending independent commentary and editorial review. No incoming leads, no outstanding structural interval. [Baseline](baseline-verification.json) and [pass-001 verification](pass-001-verification.json) both byte-identical. Internal map validated and saved in [state](state.json), exported to [current](../maps/current.json) and validated again at [checkpoint](../maps/pass-001.json). [Assembly](../generated/pass-001/game.asm) is local.

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

| Storage | Inclusive physical hex | Code | Data incl. image | Classified | Unknown |
|---|---|---:|---:|---:|---:|
| Header | 00000–0000F | 0 | 16 | 16 | 0 |
| PRG0 | 00010–0200F | 8192 | 0 | 8192 | 0 |
| PRG1 | 02010–0400F | 6956 | 1236 | 8192 | 0 |
| PRG2 | 04010–0600F | 291 | 7901 | 8192 | 0 |
| PRG3 | 06010–0800F | 0 | 8192 | 8192 | 0 |
| CHR0 | 08010–0A00F | 0 | 8192 | 8192 | 0 |
| CHR1 | 0A010–0C00F | 0 | 8192 | 8192 | 0 |
| CHR2 | 0C010–0E00F | 0 | 8192 | 8192 | 0 |
| CHR3 | 0E010–1000F | 0 | 8192 | 8192 | 0 |
| Total | 00000–1000F | 15439 | 50113 | 65552 | 0 |

All 65 regions have Static evidence. 6897 instructions classified. Sampled instruction coverage in [scenarios](scenarios.json) was 3208 PCs / 6981 bytes natural, 3102 PCs / 6673 bytes artificial, 3929 PCs / 8587 bytes union. Only actual instruction starts counted, with decoded lengths for byte totals. No aggregate drops. Zero detail capacity intentionally discards event details.

[Evidence ledger](investigation.md) covers vector discovery, reviewed detached routines, sound RTS dispatch, exact screen RLE runs, referenced data, CHR and vectors. CNROM fixed PRG [0,1,2,3]. [Game research](gameplay.md) and [routes](scenarios.json) document natural title, skill change, woods, opponent and supplies. RAM trials reached city, snow, Game Over and round 04. No distinct boss or credits indicated. Natural light input and actual use of expansion audio paths remain unconfirmed. Next review the whole source, including detached entry names, RAM roles, grouped display data and branch commentary. Execution completeness and hardware fidelity are not claimed.

[Toolkit issues](toolkit-issues.md) has one missing feature (NES-01 Zapper) and one suspected API/documentation mismatch (NES-02 singular button parameters). Neither blocks structural work.

## Round 1 · Commentary in progress

Input pass-001, no lead IDs consumed or produced. Classification percentage reported to user. Review all 65 regions and refresh the verified reading copy before redirect.

## Round 1 · Commentary handoff

Pass-001 [commentary](../commentary/progress.md) reviewed all 65 regions, 340 units and 6,897 instructions. [Fresh verification](../commentary/verification.json) byte-identical, [reading copy](../commentary/reading-after.asm) refreshed. No readability gaps or new structural leads. [Uncertainties](../commentary/uncertainties.md) cover untested optical timing, detached sound behavior and data substructure. No new toolkit issues. Final editorial acceptance remains pending.

## Round 1 · Redirect in progress

Input pass-001 and verified commentary. No pending lead IDs. Review connected questions and independent avenues against the empty unknown complement.

## Round 1 · Redirect handoff

Pass-001 unchanged, 65,552/65,552 classified, zero unknown, zero proposed or newly accepted bytes and no outstanding [lead IDs](leads.json). [Investigation](redirect/r01-static/handoff.md) includes editorial refinements, static directory checks and new [artificial return and restart routes](scenarios.json). Sampled instruction starts / decoded bytes now 3,208 / 6,981 natural, 3,675 / 7,988 artificial, 4,239 / 9,272 union. [Toolkit report](toolkit-issues.md) unchanged, NES-01 missing feature and NES-02 suspected mismatch, neither blocking. Final editorial and verification gates remain.

## Round 1 · Terminal handoff

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

Whole-ROM structural classification and current-source editorial acceptance complete. Input and output checkpoint [pass-001](../maps/pass-001.json) remain identical to the validated store, current map and frozen commentary baseline. No leads consumed, produced or pending in [r01-static](redirect/r01-static/handoff.md). The [lead record](leads.json) has an empty unknown complement. No further classification round is indicated.

[Editorial review](../commentary/editorial-audit.md) applied the supported corrections. [Audit](../commentary/audit.json) and [verification](../commentary/verification.json) passed for all 65 regions and 340 units with a byte-identical rebuild and refreshed [reading copy](../commentary/reading-after.asm). The redirect execution union is 9,272 of 15,439 code bytes, including RAM-assisted trials. Natural optical interaction and expansion audio use remain unverified. [Toolkit issues](toolkit-issues.md) lists one missing feature and one suspected documentation mismatch, neither blocking. [Archive options](../archive-options.json) preserve the redirect plan and results alongside the standard documents. No archive, publication or cleanup performed.
