# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1

The table names describe CPU lookup bases under the current mapping. They do not imply matching structural annotations for every byte. In particular, the bank 4 object entry aliases describe apparent caller roles only. At physical $91B0–$9287 check $91E2, $920E and $9232 with first slot bank 4 and the saved caller context. Compare spawn allocation, shot redirection and anchor setup paths. Check tail transfers to $9D16 separately against live-mask changes. The isolated transition call at $962E needs a return contract too.

Follow the fixed bank IRQ words at physical $1D2AC and object words at CPU $E30F/$E40F with validated index bounds. Check audio command dispatch at CPU $846A with first slot bank 11. EndVoice drops a nested return and CallNoteStream saves an address in a descending voice record, so distinguish CPU and stream returns. The scene controller at $A449 in second slot bank 5 reads delays and command bytes through $D8. Track its source mapping and operand consumption before inferring any script boundaries or credit route.

Prior opcode and row checks in phase-1 evidence were compared with stage lookups, map expansion, scene group offsets, audio cue and envelope readers. Whole-bank data labels describe observed patterns or uses, with possible dialogue and palette meanings tentative. Mixed parameter groups, exact graphic identities and individual event endpoints remain unresolved. Caption-like control, some actor types, menu selection purpose and stage effects are inferred from consumers.
