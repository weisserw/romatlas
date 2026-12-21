# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Pass 001 redirect questions

* $1F356–59 appears to supply the RAM store used by PatchApuStore. Check the exact descending Y loop at $F32E and indirect use via $0187. A template could be data even if the RAM copy executes.
* Compare the consecutive mirrored wrappers at $FDCC–FEC0 with bank 15. Distinguish physical identity from an encoded fixed-window origin. The unresolved short returns are frequently bypassed by absolute transfers. In particular compare all four direction tails in bank 12 against the shared PadNeutral return and check which path, if any, consumes each byte.
* Check possible argument setup at $1F3C8 and $1F40B against ResolvePose and the OAM composer. Test register contracts and continuity independently of natural reachability.

The shared direction exit is PadLeftDone ($8193), distinct from the table's PadNeutral ($81AD). The four bypassed $60 bytes have individual boundary notes.

Actor parameters A through E change use with phase, including saved position, sequence cursor, and countdown. Names refer to the field, with specific uses explained at their handlers. Boss groupings, projectile identities and reaction meanings are interpretations of slot allocation, hit logic and animation tables. Cross-window calls name the likely consumer when its mapped companion is present. No new observation or bank context follows from a symbolic operand. The many uses of scratch RAM include serial input, packed audio math, terrain lookup and sprite placement. Aliases mark local meanings where discernible. Packed records in the low PRG banks and graphic motifs within CHR groups still lack complete internal formats or identities.
