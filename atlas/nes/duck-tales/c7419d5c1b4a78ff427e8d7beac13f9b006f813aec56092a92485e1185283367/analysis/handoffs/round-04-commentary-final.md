# Handoff: round 4 commentary and final editorial acceptance

Status: **COMPLETE**. Current-source readability is done, the strict editorial pass is done,
and `commentary.py audit` **passed** on checkpoint round-04-fallback.

## Scope and checkpoint
- The checkpoint is round-04-fallback. maps/current.json, maps/round-04-fallback.json and
  analysis/state.json all have sha256 8673f67a1f65bea078a7132d88452abb9dad4e7ede9ef158cb5784f26ae150df.
- The only map change from round-03-disassembly is physical 50466, length 2. Before it was
  `unknown-00c522`; it is now `region-529` (Data, Manual, confidence 0.5).
- Preservation: the entire round-3 commentary was copied to analysis/round-03/commentary/ and
  `diff -r` showed it identical. analysis/round-01/ and analysis/round-02/ were not touched.
  `commentary.py prepare` then built a fresh byte-identical baseline (529 entries).
- Carry-over:
  - The new before/game.asm differs from round 3 only by that region's header and description
    lines. The scaffold differs only in entry 56 (id and kind).
  - notes/, tools/, progress.md and uncertainties.md were carried over. gen.py regenerated
    the round-3 source exactly, apart from the intended edits.
  - tools/review.py reproduced every round-3 review record except the changed entry.
  - All names, comments and review credit therefore carried by physical range, and the
    carried edits were reverified.

## Verification
- `commentary.py audit` passed:
  - ok, byte_identical=true;
  - reviewed_regions=529 and reviewed_units=895;
  - editorial_audit=true;
  - the reading copy (reading-after.asm) was refreshed.
- A fresh `commentary.py verify` also gave byte_identical=true. It is copied to
  analysis/round-04-commentary-verification.json.
- source/game.asm sha256: d2f91afa1a479968270f3b5e8816bf72ab101a40a57c41406b9e51b3c6af50cb
- Source counts: 421 global labels, 1,250 local labels, 292 data labels (+1: Bank3_Unk8512),
  0 auto names and 0 raw absolute-address operands.

## Manual fallback (reported separately from proven classification)
- Range: physical 50466, length 2. That is file 0xC522-0xC523, bank 3 CPU $8512-$8513, and
  the bytes are $A9 $07.
- The map classifies them as Data with provenance Manual and confidence 0.5. This is an
  explicit user-directed fallback that the user authorized for this batch. It is not an
  observed or statically proven data role.
- Prior ambiguity, which is unchanged:
  - The bytes sit between SilenceCurrent's `jmp SilenceChannel` and the referenced entry
    ResetNoteEffects ($8514), whose `lda (SndChannelPtr),y` overwrites A.
  - No control-flow, word, RTS-1 or immediate-pair reference points to them.
  - They were never executed and show no data pattern (lead L-R3-04).
- In the source they carry the neutral label Bank3_Unk8512. The note says the bytes are
  generic data of unknown meaning, that the classification is only a manual fallback, why
  they were ambiguous, and that they decode as `lda #$07` but no entry is known. The
  review.json region-529 entry and its unit say the same.
- ROM classification is 131,088 / 131,088 bytes: 131,086 are evidence-backed and 2 are a
  Manual fallback. Proven classification therefore remains 2 bytes short of the whole ROM.
- Earlier documents misquoted the offset as 0x0D522 or 0x0C512; the correct value is 0xC522.

## Editorial findings (strict pass)
1. The stale "Two unknown bytes ... (left unknown)" note at $8512 was replaced, as described
   above. gen.py now drops a phase-1 region description line in favour of the notes block.
2. The SetCameraFromTable header said "probably respawn points". It now names the callers:
   EnterSubMap, and HandleRespawn through SetCameraFromRespawnCode.
3. The ObjType0E_Carrier header had a leftover "Down?? (bit 3 = Up)". It now reads Up
   (JoyHeld bit 3), which matches the documented button layout.
4. review.json had 289 data-unit summaries using generic text that was misleading for CHR
   pages and block tables. They now quote the enclosing source block note, but only when no
   code lies between the note and the label.
5. Three bank-5 pointer-table region summaries quoted ledger prose; they now quote the
   format note.

Spot checks covered:
- all 8 bank headers and sampled routines and tables in each bank;
- no TODO or "??" markers remain;
- no stale "unknown"/"unclassified" text remains for $8512 in source, notes or
  uncertainties;
- uncertain meanings are written as tentative;
- the source makes no claim of completeness or of hardware/game compatibility.

## Unresolved meanings
These are listed in commentary/uncertainties.md:
- object-type identities;
- the game role of maps 7 and 8;
- respawn code $85;
- the purpose of the neighbour half-rows;
- the 8 uncalled routines (reachability unknown, not shown to be dead);
- whether the ObjSpeedTable overlap is intentional;
- the bank-5 FramePtr entries that point to RAM $04C0;
- the bank-4 block $B840;
- $FFEC-$FFF9;
- the boundaries of individual sound streams;
- the meaning of $8512-$8513, which is a manual fallback.

## Remaining gaps
- None in the commentary scope.
- Outside commentary ownership, two records still quote the old offsets 0x0D522 and
  0x0C512 for $8512: analysis/progress.md (owned by the coordinator) and the historical
  analysis/handoffs/final-coordinator.md. The correct offset is 0xC522. They were left
  unedited.
- Toolkit: no new issues.
