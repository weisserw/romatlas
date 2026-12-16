# Round 002 disassembly handoff

ROM classification: 99.98% (131066 / 131088 bytes classified; 22 bytes unknown).

Phase completed; ROM remains incomplete. Input round001 frozen map preserved. Output `maps/round-002-disassembly.json`, same as current, SHA256 `c8a9b1e0180e2e4a55cda842c68a8c795422fc0d614489606628bc3757f2b742`; state saved. Fresh local checkpoint rebuild byte-identical; see `analysis/round-002-disassembly-verification.json`. Code 27892, Data 103174; gain117756 unique bytes. Exact metrics/provenance/per-bank counts `analysis/round-002/metrics.json`; 22-byte/13-interval unknown complement `analysis/round-002/final-unknown.json`.

Independent review: `analysis/round-002/review-notes.md`, `independent-review.json`, `independent-decoded.json`, `accepted-regions.json`. Reviewed all 60 standalone/fragment range contracts and connected graphs with conditional return/bank caveats. Recomputed descriptor/count/map bounds; generic non-code islands do not assert whole original structures or exclusive compressed-object ownership. Primary evidence remains under redirect round001-a. Lead outcomes L003/4/5/6/7 appended to leads.json.

L003 expands old observed region1439 from0x1F8E4 length2 into Static BIT covering0x1F8E3 length3; evidence retains the observed LDA subrange and frozen original map. Two old bytes conservatively switch aggregate provenance from Observed to Static due covering representation. Preserve internal alternate-entry labels in commentary source, do not classify overlapping physical bytes twice. Other BIT/LDA operands already Code. Saved artificial interior197 origins accepted as Observed only where actual primary fetch roots match; no natural entry/working interior mechanics claim. Earlier broad progression/case5/ending scenarios reused, no unchanged runtime replay.

Next commentary must cover full current source, especially newly classified actor/control routines, data roles and intentional alternate instruction entries. Existing commentary tree is historical and must remain preserved. Then redirect independently reviews residual bank-edge bytes, two zero bytes, isolated NOP/RTS entries with local neighbors and narrower inference options. This disassembly phase makes no terminal exhaustion claim. Unresolved mechanics/natural arrest are semantic/reachability limits, not automatic classification blockers.

No toolkit issues found; see `analysis/toolkit-issues.md`. No toolkit changes, publication, archive, deletion, cleanup or commits.
