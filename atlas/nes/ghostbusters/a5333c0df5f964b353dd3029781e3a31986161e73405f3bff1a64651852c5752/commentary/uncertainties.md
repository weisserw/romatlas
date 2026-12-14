# Reviewed uncertainties — round001

All currently classified source has been reviewed for readability. These are
limitations of interpretation, not omitted review work. The current map and state add only the authorized six-byte Manual fallback;
no new structural evidence was obtained. CPU addresses below use fixed PRG banks [0,1,2,3]; physical
ranges include the 16-byte header. Natural reachability is independent of static
structure and is not claimed by source names.

The four unresolved spans, now generic Data / Manual under the explicit USER
exception rather than Unknown classification, remain exactly [9472,9473), [10616,10619),
[29459,29460), [29534,29535), six bytes total. Three contain an isolated RTS
encoding; the three-byte span at CPU $A968 encodes JMP $A9C3, whose target is the
classified LDA #1 / RTS exit. The adjacent supported control paths bypass these
bytes. Decode validity and an existing return target do not alone discriminate
code from embedded data. D007 subsequently reviewed alternate entries, stack/return contracts and
surrounding data uses, allowing independent static contracts without requiring
natural callers. No discriminating contract emerged; no ready lead remains. The
localized review is retained in
[redirect role review](../analysis/redirect/round-001-role-audit/review.md). See
[disassembly handoff](../analysis/handoff-round-001-disassembly.md) and the retained
[structural policy](../evidence-policy.md). The exception changes annotation coverage, not the unresolved code/data meaning.
Of 65,552 bytes, 65,546 are evidence-backed and six are Manual fallback; zero
bytes have Unknown map classification. No whole-ROM structural proof is claimed.

Generic non-code slices retain the accepted consumer/pattern/boundary rationale
from phase 1. Named sub-slices express useful consumer roles, not a claim that all
records have been delimited. Broad building, screen, audio and tail data retain
mixed-layout uncertainty. Individual CHR artwork and CHR text row extents are not
inventoried; their PPU storage and readback contracts are explained in source.

Road route-end four-sprite object ($A0D4), byte service counter ($3C), and some
special-building animation meanings are tentative. Source uses mechanical names
and explains the proven overlap, saturation, cash and drawing behavior. No claim
about the original designer's names or complete game rules is made.

RAM is reused across modes. The symbols include explicitly aliases the same bytes
for road, capture, shop and stairs. Unresolved mode scratch fields keep their raw
address; established shared pointer, decimal, input, OAM and motion fields are
named. Most city/capture coordinates are half pixels, whereas shared motion and
rooftop positions are pixel bytes. The motion engine also keeps fractional bytes.

The source preserves carry-sensitive arithmetic and unusual stack contracts:
NMI command 1 saves Y late; music end handling discards a decoder return;
$A2B7 modifies the caller's saved flags while signaling exhaustion. The audio and
motion helpers are described mechanically without normalizing their flags or
pretending they are conventional library calls. No new emulator execution or
natural-win evidence was added during commentary.
