# Pass 004 uncertainties

The [two Manual designations](../analysis/disassembly-4.md) have zero confidence. Both bytes are $60 in AxROM window 0 with effective slots [0,1,2,3]. At file $03155 (CPU $B145), no reader establishes a field after the four stepped pairs. At file $0584E (CPU $D83E), the jump before the byte enters a self-loop. No bypass with a return frame is established. An RTS remains possible at either boundary. The [last evidence review](../analysis/redirect-3.md) still applies.

[Earlier limits](../analysis/round-3/commentary/uncertainties.md) persist for shared fields, composite data, static exits and natural reachability, including type $58 and its RAM jump. The [RAM copy view limitation](../analysis/toolkit-issues.md) is unchanged.
