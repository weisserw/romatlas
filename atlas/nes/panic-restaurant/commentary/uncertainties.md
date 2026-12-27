# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Pass 001

The assembly treats view changes as local to the routine. Actor dispatch through the bank 6 wrappers assumes the common helpers stay in the lower bank 10 window, and room display work assumes its caller selected bank 13. The high byte of a CPU address alone cannot identify a bank. The active table index domains and ordinary reachability of alternate menu, reaction and final scene states remain open.

Names describe observed mechanics where the story role is uncertain. Scene counters overlap actor memory. Music work fields and compound sprite identities are tentative. The two sign-dependent effect paths are named by direction of control rather than an assumed final visual result. Source comments describe the possible structure of the 16 unknown regions without changing map coverage. The branch at file $0D0B1 targets the operand of the linear INC. The target stays numeric because the source has no alternate instruction view.

Data review combined the pass-001 evidence with a scan of the direct operands, stage and room selectors, caller-selected windows, page patterns, short rectangle headers and indexed tables. The exact uses of the residual bitplane patterns, isolated display fragments, alternate map strips and embedded streams remain uncertain. CHR names identify physical groups only. No fixed visual meaning follows from the group index.

## Pass 002

The former unknowns were subdivided according to the new static evidence. Fourteen fragments remain. The first review above describes the earlier baseline only. Relative branches in new code resolve to aligned local instructions. In bank nine the absolute jump at file $13893 uses the lower slot. The return at $1376E has an upper-slot view, so the jump remains numeric. By contrast the upper-slot departure branch can use ReturnWhileDepartureWaits.

The different array layouts likely represent displaced implementations. Their field names describe local uses. A patrol anchor can also act as a counter in another handler. Contact, cue and animation purposes are inferred from repeated calls, comparisons and field changes. They do not establish the behavior of currently mapped foreign callees. The panel's temporary bank-five selection explains two matching timer calls, conditional on the bank writer behaving as this sequence expects.

Compared inline words with their adjacent dispatchers and code boundaries, examined indexed bases and repeated strides, and followed record, palette and row consumers. The long displacement profiles, extra frame groups and sparse object fields lack complete index domains. In bank nine the overlapping offsets at $13CBC and $13CFC assume the lower slot of the nearby reader. Other consumers could use different aliases.

## Pass 003

Compared the displaced loads, stores and comparisons with their parallel sequences in [D3](../analysis/d3/handoff.md) and [the reference review](../analysis/redirect/r2/handoff.md). The operand names describe the matching sequences. They imply neither active callers nor complete instructions. The extra display byte may instead have fed the graphics store. The facing load reaches into a different window and does not establish a frame table there. Both final selector branches remain numeric because their encoded destinations land inside operands.

Seven gaps remain. No supported continuation resolves the possible load and store prefixes at file $1200F, $1800E–0F, $1C00F and $1FF7F. The isolated possible returns at $17D50, $195C2 and $1FC07 lack independent alignment or a demonstrated entry. See the individual source notes for the competing readings.

## Pass 004

[Bank alignments and parallel sequences](../analysis/d4/handoff.md) support four more fragments as data. The reset bytes match the start of Reset. The frame and direction stores lack matching destination bytes, and the scan tail lacks a consistent bank pairing. Their names reflect these local matches. The slot check is inferred from carry and the subsequent use of Y as an index. The right button assumes conventional controller ordering in the alternate input routine.

The only remaining unknowns are the possible returns listed in pass 003. The shifted subtraction, sound tail call and selector loop each leave an isolated byte with no independent entry. No matching second exit or data consumer resolves the ambiguity.

## Pass 005

[Panel control flow](../analysis/d5/handoff.md) leaves a fourth gap at file $1B1D7. The call to CyclePanelColor supplies a return into HoldAlternatePanel. The tail jump leaves it there, and the table lookup starts beyond the gap. The three direct references to CPU $B1C7 use bank three. A computed entry into bank 13 remains possible. The instruction at $A074 takes the color and incoming carry if the mapping holds. The intended service of that entry is unclear. The three older gaps remain unresolved.

## Pass 006

The [four Manual Data exceptions](../analysis/d6/handoff.md) cover the isolated $60 bytes at file $17D50, $195C2, $1B1D7 and $1FC07. Their meaning and code versus data remain unresolved. The earlier comparisons still apply. No new execution view, label or inferred caller follows from this change.
