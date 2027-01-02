# Round 1 redirect, pass-001, incomplete

No proposals, no map changes. [Plan](plan.md), [source](../../../commentary/reading-after.asm),
[prior handoff](../../pass1/handoff.md), [scenarios](../../scenarios.json).
Run check.py, crosscheck.py and dispatch.py in this directory with python3
from workspace root. Their same-name txt files record the results. Internal state
and pass-001 SHA256 e858ecde40d836fac67b35b6fde8ec0b13bc091ac4396fc0d46005e87b4dae4d.
262151 of 262160 classified. [Complement](check.txt) gives exact neighbor IDs and
bytes for every singleton, derived from the internal state. No regions explicitly
typed Unknown. MMC3 slots in order $8000/$A000/$C000/$E000. Asterisk below
means the claim is independent of that lower window.

|File|Bank:CPU|Context|Source line|Claim reviewed|
|---|---|---|---|---|
|00A9A|0:8A8A|0,1,14,15|2485|Bed BIT|
|00C20|0:8C10|0,1,14,15|2714|Effect BIT|
|04BDB|2:ABCB|*,2,14,15|5882|Pickup RTS|
|1E913|15:E903|*,*,14,15|17830|Left RTS|
|1E9DD|15:E9CD|*,*,14,15|17996|Right RTS|
|1EA8C|15:EA7C|*,*,14,15|18142|Top RTS|
|1EB58|15:EB48|*,*,14,15|18310|Bottom RTS|
|1F0BE|15:F0AE|*,*,14,15|19238|Fatal health RTS|
|1FF1C|15:FF0C|*,*,14,15|21740|Rebound RTS|

## Rejection review

**Noise.** The strongest case is a faulty attempt to skip a load, quite
possibly code. Both entries follow loading an intro period after saving a
nonzero countdown. The alternate branches land exactly one byte later at
the ordinary period loads. ResetVoiceState zeroes $0700..07EB. $91 at
$9116/$924C index 17 selects $9213/$9354 to set length and period. Subsequent
nonzero pitch and length give a local fallthrough contract. MixNoiseBed and
the effect path later decrement and restore the pitch (lines 2570,2796).
The paired $9144/$927A BITs show a working counterpart using an immediate
load. These independent facts support the hypothesis without a live caller.

But [actual decodes](check.txt) defeat the claimed skip at both sites.
$8A8A consumes AD 40, executes SLO $AC and SLO $3007 then PHP before
rejoining at $8A93. This corrupts A, drops the effect guard, touches mirrored
PPU data and leaves an extra stack byte on a path to RTS. $8C10 consumes
AD 41 then SLO $8D, ASL $A940, SLO ($8D,X), SLO $AD40 and STY $07,X
instead of writing noise period and length. It rejoins at $8C1F with the
wrong flags for the envelope. Neither demonstrates a coherent alternate
implementation. An abandoned skip fragment or filler before the direct
entry competes with a malformed routine. A single $2C cannot independently
support generic data either. This is not a proof that broken code is data.

[Stream test](check.py) follows all five split music pointers and offset-8
triples in seventeen effect routes, modeling length, repeat, call stack,
mode and command sizes until stop or exact repeated state (15000-token
ceiling, never hit). No $91 or cross-channel $8C command occurred in those
five plus eleven paths. Bed depth <=2, effect zero. LoadEffect resets length
override, not intro. No independent nonzero writer found. This weakens a
runtime test with normal sound requests, without excluding other state.
Forcing $07D9/DA or injecting a script would only enact the already decoded
malformed path. It would not discriminate authorship.

Separate encoding obstacle [NES-01](../../toolkit-issues.md). The observed
LDAs start at $8A8B and $8C11 in game and pause respectively (IDs 170,188).
Each complete BIT needs their first two bytes. The remaining $07 cannot
stand alone. Choosing a spanning view would replace observed loads and
require displaced unofficial instructions through the reconvergence points,
unlike the clean $9144 and $927A cases. NES mapping.rs lines 114–144 and
205–237 require disjoint regions and whole instructions. No supported map
change retains those direct instruction boundaries plus the BIT. A record
of alternate execution or independent evidence of the damaged path would
strengthen the inference but still require faithful representation.

**Returns.** [Crosscheck](crosscheck.txt) finds all seven *accepted* RTS
immediately after another RTS or absolute JMP have their own relative
branch, including two without observed fetches. No decoded relative branch
misses a mapped start. No direct absolute call/jump misses a known CPU
entry. [Dispatch](dispatch.txt) separately checks exact item, exit,
bank-2 inline, deferred and biased action/actor/text/animation words plus
all split audio maps. NMI lines 16562–81 install bank 2 before deferred
dispatch, so both R7 and fixed targets count (initial checker assumed
fixed-only and was corrected). EndInlineText resumes after its consumed
terminator. No supported vector names a gap. The aggregate fetch comparison
includes followup, finds only $927B inside an operand, and corroborates
every Observed start. Negative evidence here excludes these mechanisms,
not arbitrary computed entries.

* $E903/$E9CD and $EA7C/$EB48 are particularly suggestive duplicated
  epilogues. AdvanceCamera 17435–54 calls four distinct builders, each with
  an ordinary return address. Columns store $0C or $04 to $CF and return.
  Rows merge $03 or have a parallel $01 setter and return. FlushScrollEdges
  7188 onward consumes those bits. This supports even the alternate row
  setters without observed entry. All four routines already return before
  the extra byte. A third no-write exit has no analogous guard, operation
  or continuation. The only exact/biased hit is $E902 in bank 6 tile-like
  data at file $DE1F. Recurrence supports copied endings, but cannot choose
  between redundant RTS and copied padding. These are separated singletons,
  each adjacent pair already includes an independently established RTS.
* $ABCB follows JMP $AD45. CheckPickupContacts handles the lock with its
  own RTS and falls through the contact tests otherwise. The 19 item
  vectors select different handlers. Inline calls include $AB94 and
  $ABCC, neither $ABCB nor its predecessor occurs as a PRG word. A
  leftover return after a tail-call conversion is plausible, but no
  stack flow or alternate operation distinguishes it from a separator.
* $F0AE follows JMP $F0D8. Fatal paths set carry and return there, nonfatal
  updates return clear. The apparent $F0AE words are AE high bytes of
  bank-three script pointers followed by F0 commands (file $6E6C etc).
  No biased match. A bare return cannot independently establish that carry
  contract. Padding and an orphan return remain plausible.
* $FF0C follows the complete rebound return. Support and rebound each
  terminate independently (21693–21736). The exact/biased matches cluster
  in spawn terminators, signed extents, action scripts and ShotBounds
  (see crosscheck.txt). No matching pointer consumer. No supported
  action performs another return there. Same ambiguity as above.

## Ancillary result and stopping decision

Group1Entry3 has a supported bounds refinement within already classified
Data. Lines 10104–26,15918–31,16159–74,20052–20123,20451–20504 and
[crosscheck](crosscheck.txt) combine independent constraints. In [10,5,14,15]
frame zero bypasses contact projection. For even frame offsets $02..22,
$81BB+2*frame gives seventeen consecutive signed L,R,T,B tuples at file
$141CF..14212 inclusive between the predicate and $8203 tile array. Every
pair is ordered. Bank three in R7 gives the matching seventeen words at
$A77E..A79F, ending exactly at first local image $A7A0. Each pointed
image has a two-byte header and whole triples ending in $80. Spawn selectors
7–10 lead through bank 5 $BECA to bank-three scripts. $A809 starts a
secondary sequence at $A826 with frame $0E, $A959 supplies $16 after
its defeat pointer. No exhaustive frame reachability claim. Preserve the
predicate. This can sharpen future commentary without changing the data
classification. StageExtra has a scatter destination but no specific
consumer identified. Other generic sequence and image payloads contain
no conflicting fetched paths or linked targets into the residuals.

All 18 checklist entries visited including later areas, spider, Tom, final
exit and credits. No absent milestone suggests a state tied to the gaps.
No runtime edits in this attempt. Further arbitrary gameplay or stack
construction would add no discriminating evidence. No pending experiment,
new toolkit issue, classification proposal or interrupted frontier.
