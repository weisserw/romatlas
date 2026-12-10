# Round 2 — redirect handoff (attempt r02-a)

Input checkpoint: pass-002 (byte_identical true; ROM classification 100.00%,
262160/262160, 0 unknown). Inputs: round-02 disassembly + commentary handoffs,
commentary/uncertainties.md questions 1-8. Research dir: analysis/redirect/r02-a/
(tools/, evidence/; scratch deleted after promotion). Map, state, source, ROM and
binary untouched (emulator runs used a copy of the store). No servers left running.

## Result
8 ready leads, **L022-L029**, all role/evidence/provenance corrections. **None changes
a byte's code/data classification** (proposed = accepted bytes = 0 change; still 0 unknown).
Boss arena **reached** (artificially, world 1). L002 -> done. scenarios.json S005 -> visited.

## Findings and ready leads
| Lead | Range (physical) | Current -> proposed |
|---|---|---|
| L022 | 0x106C0-0x106DF (bank 8 $86B0-$86CF) | "16-byte palette (UpdatePalettes)" -> boss-arena tally/sprite template. Only reader is RoundStartMode_CreateBoss `LDY #$1F / LDA $86B0,Y` -> RamVramCmd $6F00 (exactly 32 bytes); +$1B gets the world digit; BossDefeated_Tally edits +19/+23/+27 and byte 0. palettes.py never reaches it (re-run); proposals.py added it by hand. Runtime: $6F00 in arena = template with $C3 at +$1B. |
| L023 | 0x7A6F-0x7AE9 (bank 3 $BA5F-$BAD9); note on 0x7792 | "unreferenced" -> RLE nametable of template $E8CC (StoryScene `#$CC/#$E8`), decodes to $400. $E8C0 stream starts $B780: 2 bytes (0x7790-0x7791) shared with CardWorldText line 2 ($B774+14). Keep boundary; note sharing. |
| L024 | 0x2010 (bank 1 $A000) + 0x2011-0x2025 | generic -> $A000 = terminator of drum pattern 9 ($9FD4, 11 frames, crosses bank 0/1 in pair 0/1); $A001-$A015 = drum pattern 12 (NoiseDrumTable entry 12). |
| L025 | 0x7207-0x7235 (bank 3 $B1F7-$B225) | generic -> TextFadeStepTable (32) + TextFadeColour1/2/3 (5 each); index domains (TextStep $78-$97; step 0-4) give exact 47-byte extent. |
| L026 | 0x8241, 0xC010, 0x1A8FC ($80 lead-ins) | "stray $80" -> one-byte **blank column definition**: run code $80 -> run-table entry 0, which is ($18,$00) = 24 rows of metatile 0 in all 10 level sets. 8/10 column-def blocks start with it; in rounds 19 and 23 the identical $80 column is the referenced first column (33 / 8 refs). The three are unreferenced by their set's column table (bounded parse, rounds 0-23). |
| L027 | 0x1344, 0x1A50D, 0x1A540, 0x1A5F3, 0x1C9D0, 0x1E859, 0x1FF05 (lone RTS) | Keep **Code** (conf 0.6); replace the "recurring pattern" evidence (not independent) with the checked constraints and explicit residual doubt (rejection review below). |
| L028 | commentary only | LevelHeaderTable +30/+31 = $00 $00 in all 24 headers; LoadLevelHeader reads Y=0..29 only -> padding to the 32-byte stride. Boss state = world nibble + 3 confirmed at runtime for world 1 (state 3, HP 40). |
| L029 | 323 fetched instruction starts in 11 Static code regions | Optional provenance note: fetched in the artificial boss-arena run (bank 13 $A246-$A807 boss handlers, bank 12 $9282/$92E2, bank 14 $DF2E, etc.); 0 fetches in data regions. Lone RTS bytes, $A66B, $977A not fetched. |

Evidence: analysis/redirect/r02-a/evidence/ (blankcol.json, leadin80.json, drums.json,
deadrts.json, refscan_idxbase.txt, boss_arena_log.json, boss_arena_cov_summary.json,
boss_arena.png); tools in analysis/redirect/r02-a/tools/. Leads in analysis/leads.json
(pass redirect-r02-a; backup leads.before.json).

## Boss visit (S005)
Different method from earlier walking attempts: the supported sub-area exit path.
Writing SubAreaState $040C=3 during round 1-3 runs ExitSubArea (SubAreaFlags=8,
SubAreaIndex=0, mode 4). RoundStartMode_Load then takes RoundStartMode_CreateBoss
(type $27 in slot 10, type $26 in slot 11). The boss fought in the arena and its
handlers executed. Felix dies after about 160-260 frames, even with lives refilled.
Forcing HP to 1 with B attacks gave no hit, so boss state 2 and the tally were not seen.
Recipe: tools/boss5.py 2.

## Other low-confidence classifications reviewed (no change)
- Sibling-shape code ($8568 JMP block, $9652/$97F8 SFX triples, $C9D6 pair-6 stub,
  $CE01, $FA61, $A66B, bank-12 $977A): re-scanned for words, target-1 and immediate
  pairs. Every hit is incidental (e.g. `ADC #$68 / STA zp`). Each is a multi-instruction
  sequence that matches referenced siblings and jumps to verified entries. That is
  enough under the policy (routine contract and control flow). Reachability is still
  unknown, and none was fetched in the boss run.
- Bank 12 $8D1F-$8D20: AttackOffsetX and AttackOffsetY are both 15 entries
  ($8D03/$8D12), so the Y table ends at $8D20, right before code at $8D21. Keep it.
- Bank 2 $8C15 (unreferenced metasprite-shaped block): non-code, so keep it as generic data.

## Rejection review (lone RTS, L027)
- Claim: each of the 7 bytes is a 1-byte RTS instruction (code), with no reachability claim.
- Decisive evidence: refscan.py found no JSR, JMP or branch reference, no word or target-1
  word, and no immediate pair. idxbase.py plus the index domains (SfxPriority and
  SfxHandlerTable cover at most 31 effects; SubAreaPaletteTable Y<=8) found no data
  reader. None of the bytes appears in the 34,279 observed data-read offsets or in any
  fetch, including the boss trace.
- What this rules out: any known consumer, code or data, for all 7 bytes.
- Independent constraints: (a) each byte sits on an exact instruction boundary inside a
  contiguous code stream (terminal JMP/RTS before it, verified routine entry after it;
  for $FEF5, a 9-entry table of proven extent before it); (b) no data consumer; (c) this
  ROM's fill value is $00 (968 bytes), never $60. Withdrawn: the "recurring pattern"
  argument. deadrts.json shows all 21 other RTS-after-terminal bytes are branch targets,
  so there is no independent habit of dead RTS bytes.
- Strongest competing reading: a leftover data or padding byte. Nothing supports it: no
  reader, no table extent reaching it, wrong fill value.
- Decision: keep as code (unreachable RTS) at confidence 0.6, with the doubt stated in
  the evidence. Generic data would need non-code evidence, and none exists. Unknown would
  overstate the ambiguity, because the byte cannot misalign any decode either way.
- $FEF5 is the weakest case, since data sits on one side.

## Deferred / rejected
- SFX role runtime confirmation (effects $02, $04, $07, $08, $0B, $0E, $0F): there is no
  static caller, so a runtime test needs a natural trigger. Classification and naming
  are unaffected, so the value is low.
- Boss defeat and state 2 setter: Felix dies quickly in the arena. Needs Felix's
  hit/immunity contract (static trace of the shared hit code). The next recipe is to
  find the hit-points decrement path writing ObjState=2 and the Felix damage flag. Other
  worlds' bosses reuse the same shortcut with $0033 = world*3-2 (cheap, not run).
- $9F66-$9F69 (`30 00 08 00`, bank 0) are inside generic data and outside drum patterns
  0-12. Pitch nibbles 13-15 read them as pointers $3000/$0800/$0100. No change.
- L009 (ObjTypeTable bytes 0-1): readability only; not advanced.

## Toolkit
No new issues (TK-001..TK-003 unchanged). Note: `analysis.coverage` is paginated
(limit <= 1000). The round-02 boss2.py saved only the first page, which was a script bug.

## Recommendation
**Ready correction leads -> disassembly round 3** (L022-L027 map role/evidence
annotations, L029 optional provenance; L028 for commentary). No byte classification
change is proposed. Afterwards, run a commentary refresh for the changed roles, then go
to final acceptance and the editorial audit.
