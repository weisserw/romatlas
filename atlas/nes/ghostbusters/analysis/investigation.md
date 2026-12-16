# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round001 disassembly — input none; output pass-001-reviewed

D001 verified reset/NMI/IRQ-root closure:9,214 exact, nonoverlapping static
instructions,19,434 bytes; fixed CNROM PRG[0,1,2,3]. D002 verified header, vectors,
32KiB CHR and data complement via indexed consumers/patterns; bounded generic
annotations preserve unresolved schemas. D003 verified five audio command vectors
and44-byte downstream handlers under stream/APU contracts, selector reachability
unresolved. D004 verified116 bytes of decimal-pointer/scratch, video-wait and audio
helpers under independent contracts. D005 verified broad natural city and patched
road/shop/capture/stairs/rooftop/ending visits; recipes in scenarios.json.

D006 review corrected an overly cautious provisional gap: physical$2B60-$2B6A
is a six-instruction bounded write loop ($AB50..AB5A), not merely legal decoding:
LDX3 bounds four STA$E519,X stores, DEX/BPL returns exactly to STA, RTS establishes
closed ABI; adjacent function endpoints and known mapped cartridge address context
corroborate structure. Accepted Static11 bytes; no claim about natural entry or
intended CHR effect. This applies evidence-policy.md's separate structural claim.

Residual6 bytes: physical[9472,9473),[10616,10619),[29459,29460),[29534,29535).
Three single RTS bytes and one JMP$A9C3 between accepted tails are plausible code
stubs; the standalone opcodes/target alone do not discriminate code from embedded
non-code bytes. No pattern supports generic data either. Redirect should audit
exact adjacent contracts and any alternate static entry/branch constraints, not
repeat broad gameplay or demand a natural caller. The11-byte loop acceptance does
not establish these weaker one-instruction slices. This is ordinary easy-gain
handoff, not terminal exhaustion or a whole-ROM rejection review.

Final unique classified:65,546 =19,605 code +13,173 data +32,768 image;6 unknown.
Header16 data; PRG8KiB physical banks:0 code8187/data5/unknown0;
1 code4928/data3260/unknown4;2 code1660/data6532/unknown0;
3 code4830/data3360/unknown2. Four CHR banks:8192 image/0 unknown each.
All53 annotations have structural evidence; code remains Static unless individually
observed (this map deliberately does not promote broad blocks to Observed).
Separate runtime samples:rooftop1039 starts, capture665, union1514; artificial
scenarios, detail capacity0, aggregate_dropped0. These are not execution completion.

State/current map validated. Fresh pass-001-reviewed verification byte_identical=true;
map d54a7104f9c4d0f788b0b69215bc703ec0b32a8e573524a856b67d0c3147bae8.
See pass-001-reviewed-verification.json and generated/pass-001-reviewed.
Toolkit report:one confirmed documentation/API bug NES-001, no blockers; see
[toolkit-issues.md](toolkit-issues.md). No toolkit edits. ROM unchanged.


## USER fallback exception, 2026-12-13 — no new structural evidence

Six current residual bytes only received Manual generic Data annotations under
explicit USER authorization after exact complement verification. D007's prior
ambiguity remains; its blocked evidence status is unchanged. No lead or method
was retested. [Durable conclusions](fallback-20261213/conclusions.md) distinguish
65,546 proven/classified bytes from six unproven manual fallback bytes; supported
checkpoint fallback-20261213 rebuild is byte-identical. Commentary/audit follows.
