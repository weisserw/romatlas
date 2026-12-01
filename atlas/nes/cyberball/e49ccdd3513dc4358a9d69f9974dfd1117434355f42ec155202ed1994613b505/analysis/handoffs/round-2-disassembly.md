# Round 2 disassembly handoff (pass-002)

Status: pass complete (all ready leads consumed); ROM incomplete overall (static code /
generic-data review and commentary carry-forward remain).
Scope: consume R1-1..R1-10 from pass-001; no gameplay run (all milestones visited; see scenarios.json).
Checkpoint: pass-002 — maps/pass-002.json (= maps/current.json = analysis/state.json),
generated/pass-002, analysis/pass-002-verification.json: ok, byte_identical true, map sha256 2ef8c71e...
ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).
Totals: Code 34252 (Observed 25288 / Static 8964), Data 95506, Padding 1330, Image 131072. Per bank: analysis/progress.md.
Tools: analysis/tools/round2/ (build.py, apply.py, stats.py, chk.py, dis.py; they used scratch /root/r2_scratch, now removed — build.py reads pass-001 state, so rerun against maps/pass-001.json if reused).

## Changed physical ranges (for commentary carry-forward)
Full list (131 merged ranges, 306 regions): analysis/evidence/round2/changed-ranges.txt.
Most are R1-10 provenance splits of Static code regions (bytes/decoding unchanged; only region
boundaries/provenance/evidence). Role/label changes (phys, inclusive):
- 102476..102479 ExplosionFrameTables, 102480..102484 ExplosionFrameTables2 (bank 12 $903C/$9040; was Static code — remove the decoded-LDA note)
- 97533..97551 zero fill; 97552..98255 LogoNametableRows; 98256..98319 LogoAttributes (bank 11; was Data+Padding)
- 111835..114549 bank 13: Song7Block 111888, Song6Block 112400, Song5Block 112656, Song4Block 112912, Song3Block 113168, Song2Block 113424, Song1Block 113680 (+ $FF fill Data between)
- 90128..90271 DefenseFormations_Bank11; 90272..90783 BehaviorScriptPtrs; 90784..92528 BehaviorScripts
- 106512..106531 PlayReceiverSlots_Bank13 (metadata only)
- 128853 ScreenBaseAddrs, 128885 ScreenAttrAddrs, 128917 BgChrPairTable (4 B), 128921..129448 Palettes
- 102705..102802 SfxScripts, 102803..102830 SfxScriptPtrs
- 42841..43023 / 43024..49167 bank 5 split (generic)
Caution: annotations.txt already has `data <phys> Name` lines for BgChrPairTable (128917),
SfxScriptPtrs (102803), BehaviorScriptPtrs (90272) and `label 12:903c ExplosionFrameTables`;
these names are now map labels at the same offsets — drop/reconcile the duplicates when
regenerating from generated/pass-002 to avoid duplicate symbols. dnote anchors at 90128/111835 now start regions.

## Findings / verification
R1-1..R1-8 verified with re-read bytes and consumer disassembly (analysis/investigation.md);
R1-10: 9121 roots, 0 outside Code, 0 misaligned, 0 context mismatches; 3814 B Static->Observed,
evidence marks e1-e7 artificial (RAM-patched; natural reachability not claimed), e8 natural.
R1-9 (halftime screen rename, 6 periods, crane at match end, reserve quarterback) is commentary-only: apply in the next commentary phase.

## Unresolved / deferred
- 8964 B Static code without observed execution (no-caller routines notes S6; upgrade purchase branch, recipe in leads/scenarios).
- No consumer found for ScreenBaseAddrs/ScreenAttrAddrs and bank 5 $A749-$A7FF (generic data by format).
- ExplosionFrameTables vs ...2 semantics ($06D9), BehaviorScripts ids sharing the $F2 run, bank 0-4 per-screen splits.
Toolkit: no new issues (TK-001..TK-003 in analysis/toolkit-issues.md). No server/emulator left running; scratch removed.
