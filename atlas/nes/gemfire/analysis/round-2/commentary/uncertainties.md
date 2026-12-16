# Unresolved meanings and redirect questions

- ResetHardware at physical 259344 selects PRG register values but never writes MMC5 PRG mode. Establish the effective mode and slot mapping before resolving its CPU $C000 jump or CallBankedAudio CPU $8000. Trace mode-register writers and independently supported entry contracts; do not reinterpret register encodings as physical banks.
- CallOptionalCallback at physical 261805 uses pointer $007E and returns through RestoreCallbackScratch at 261829. Locate pointer writers and callback contracts; the $FEB4 byte immediately before restoration remains unknown, not part of this routine.
- TransferFlags and pointers $98..$A9 have mechanically established service behavior, but request producers remain unclassified. Locate writers to distinguish actual record ownership and game purpose. Chunk service reuses $A2 as a continuation count, unlike row-budget services.
- Audio initialization's six stride-four records, blink sprite identities, fallback message and state bytes retain unresolved game semantics. Current routines explain their concrete behavior without requiring runtime proof.
- Generic repeated-byte storage has prior boundary/reference inspection; specific consumer/fill purposes are not established. CHR is planar tile backing, while scene selection and tile identity remain unresolved. Unknown gaps have no new code/data inference.

Mapper 5 execution remains unavailable in the configured debugger. No runtime observations, natural reachability or gameplay exhaustion claimed.
