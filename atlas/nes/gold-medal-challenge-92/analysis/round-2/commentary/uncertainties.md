# Pass-002 questions for redirect

The previous scheduler and scene questions are [preserved here](../analysis/round-1/commentary/uncertainties.md). The [pass-002 checks](../analysis/r2/check.py) support the command widths, biased handler addresses, variable-length scene headers and separate PPU grammars. Natural entry to every script remains unproved.

- In PRG 2/3 at file $47EE, CPU $87DE, the isolated $60 follows a separate RTS before the $A0 $B0 pair. Compare the nearby indexed sequences containing the pair, including the index domain and any shared base that could also select $60. Similar ending values by themselves do not establish the start of this list.
- In fixed PRG 15 at file $1FC6F, CPU $FC5F, the isolated $60 follows a JMP to $FD09. Compare the matching tail transfers and their caller/stack contracts. Check whether any separately justified synthetic return or computed entry ends at this byte. A forced execution would assume the missing entry.
- EnterStatusOperand reaches CheckPlayerLimit+1 in PRG 4/5. PHP would add a stack byte on an apparent return path. Keep the supported comparison as primary. The alternate use remains uncertain unless a caller accounts for that byte.

The [unknown ledger](../analysis/r2/unknown.json) records the original checks. Game meanings of some action bits, timing tables and packed screen fragments remain uncertain. These do not enlarge the two physical classification gaps.
