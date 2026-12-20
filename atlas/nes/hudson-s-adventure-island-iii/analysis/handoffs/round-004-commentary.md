# Round 4 commentary handoff (checkpoint pass-004)

- Status: current-source readability COMPLETE for pass-004. Map changed vs the round-3 baseline (L-007/L-015), so the whole
  round-3 commentary was preserved at analysis/round-3/commentary/ (rounds 1-2 unchanged) and a fresh baseline prepared
  (1110 scaffold entries). Editorial audit intentionally pending (final acceptance).
- Carried by physical range: notes/*.txt, progress.md, uncertainties.md; 1074 scaffold ranges unchanged. Invalidated/redone:
  the 36 new bank 6-10 sub-block ranges (each now has a role/format note with stated uncertainty).
- Label reconciliation: one name per location. D notes replace map labels where both exist (e.g. 6:$8006 MetaspriteSetPointers
  instead of Bank6TablePointers; per-slot *Ptr labels on every header word of banks 6-8), map labels kept elsewhere
  (StageSkipRoomFixedObjects, StageSkipRoomIslandListPointers, all sub-block heads). SoundHeaderPointers is the bank-9 label.
  Mapping listed in commentary/progress.md. Local tool changes: analysis/tools/cmt.py, review.py, cgaps.py (old copies in
  analysis/round-3/).
- L-014 applied: Slide* -> Swim* symbols and notes (mechanics certain, "underwater" probable). leads.json: L-014 -> done.
- Backlog fixes: item-select preview tables split/labelled (PreviewIndexBySlot, PreviewAttributePointers, AreaNameTextPointers,
  PreviewChrBankBySlot), map-marker/arc/attribute-mask sub-tables, CreditsFinalMessage, ItemSelectAreaSlot formula, notes on
  39 uncommented data tables.
- Verification: commentary.py verify byte_identical=true (commentary/verification.json); reading-after.asm refreshed;
  review.json 1110/1110 reviewed, 1052 units; cgaps.py all zero. Remaining ranges: none.
- Questions for redirect (readability only; none blocks classification):
  - Bank 6 VramScripts entry $0300 (outside the bank): a RAM script ($0300 page) or a non-pointer? Bounded check: break on
    RunVramScript with that id.
  - SavingStateObjectScriptPointers (8:$8F33, 8 words): is an ObjTypeParam low nibble of 8-15 ever used there?
  - Stage-skip room object types $AD/$C1/$C2 and island types: which signs or pickups (one screenshot per island would do).
  - Area pictures: 19 preview numbers carry stage names (" COASTAL CLASH" ... "CASCADING TORRENT"); could name areas by stage.
  Residual unknown bytes 15:$F65E / 15:$FFDC unchanged (terminal per r003-a). No toolkit issues.
