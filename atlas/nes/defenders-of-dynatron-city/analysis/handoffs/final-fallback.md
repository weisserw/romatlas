# F1 - user-authorized residual fallback (checkpoint pass-005)

## Scope
Only the residual unknown complement left after pass-004 (7 B, 5 runs, all lead L-026). No other region was
touched, split or edited. Input ROM unchanged; toolkit unchanged.

## Authorization
Explicit user batch authorization, 2026-12-02: classify the remaining residual bytes as generic data via a manual
fallback. This is a user decision, not an analysis result.

## Complement verified before editing
After `map.load analysis/state.json` (= maps/pass-004.json, sha256 ac3a71b1...d036ea), `analysis.unknown` returned
exactly total=5 ranges / 7 B, matching the expected list:

| Physical offset | Len | Bank | CPU address | Bytes | Region id |
|---|---|---|---|---|---|
| 104716 | 1 | 12 | $98FC | `60` | 3454 |
| 112686 | 2 | 13 | $B81E-$B81F | `A9 F4` | 3455 |
| 117364 | 1 | 14 | $CA64 | `60` | 3456 |
| 118866 | 1 | 14 | $D042 | `60` | 3457 |
| 124937 | 2 | 15 | $E7F9-$E7FA | `18 60` | 3458 |

## Prior ambiguity
See the L-026 rejection review in analysis/handoffs/round3-redirect.md ("Rejection review (L-026 ...)") and the
round-4 premise check (analysis/redirect/r4-redirect-a/evidence/residual-complement.txt). Each byte run has a code
reading (unreachable `rts` / `lda #$F4` / `clc; rts` source lines after unconditional transfers) and a data
reading (padding/table bytes). No reference, entry, consumer read or execution decides either. That ambiguity is
**unresolved**; the fallback does not settle it.

## Annotation
`map.annotate {region:{id:0, offset, length, kind:"Data", provenance:"Manual", confidence:1.0, label:null,
views:[]}}`, no label. Evidence text: "User-directed fallback (explicit batch authorization 2026-12-02): generic
data, meaning unknown. Not observed or statically proven; code-vs-data ambiguity per L-026 rejection review
(analysis/handoffs/round3-redirect.md) unresolved." Comment = "Generic data (user-directed fallback; meaning
unknown). " + same text. (`role` is not accepted by the NES adapter; see TK-004 in analysis/toolkit-issues.md.)

## Results
- map.validate: ok=true. map.save -> analysis/state.json; map.export -> maps/current.json (identical files).
- analysis.unknown: total 0.
- Per-kind totals: Code 32209, Data 98879, Image 131072 = 262160. Of Data, 7 B are Manual fallback.
- Evidence-classified (Static/Observed provenance): 262153 B; manual fallback: 7 B; unknown: 0.
- `python3 run.py checkpoint pass-005`: analysis/pass-005-verification.json ok=true, byte_identical=true,
  map maps/pass-005.json sha256 253b9938f6ac04f4ee006c2e56f874600169591c13181227720c848c59795f2f,
  generated/pass-005.

## Follow-up
- Commentary must be re-prepared from pass-005 (previous commentary describes these 7 B as unknown).
- Reports must distinguish the 7 Manual-fallback bytes from evidence-backed classification; do not cite them as
  proven data. If a reference, consumer read or execution ever reaches them, revisit (lead L-026,
  status resolved-by-user-fallback, history preserved in analysis/leads.json).
