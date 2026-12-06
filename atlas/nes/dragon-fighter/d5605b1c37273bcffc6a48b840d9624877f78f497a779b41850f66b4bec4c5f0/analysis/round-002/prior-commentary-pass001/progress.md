# Commentary progress

Current status: round 001 full current-source readability complete. See final report below.
Preparation/batch statements are preserved historical records.

## Round 001 batch 1 — sound bank
Prepared frozen baseline from pass-001, hashes match manifest. Reviewed all classified
sound code at physical $000020..$000e28 (with explicitly retained unknown holes).
Added 135 functional routine/control-flow labels, consistent scratch/request/field
symbols and explanations of six $30-byte records, priority suppression, stream
commands, repeat/substream state, envelopes, pitch modulation and noise patterns.
Unknown physical intervals now have honest boundary notes throughout the listing;
this alone is not review credit for the remaining classified code.
Fresh verify after sound edit: ok=true, byte_identical=true. Corrected one callback
name while checking its instruction boundary; a further coherent-batch verify is due.
Remaining classified code begins physical $004018; all entity-bank, sprite-builder,
ending/cinematic, fixed-bank engine/game-state code and non-code inventory remain
pending. No final audit run. Final acceptance remains reserved.

## Round 001 batch 2 — entities and sprites
Reviewed the three bank-local 24-slot entity dispatcher variants ($004018..$00c0e4)
and all classified sprite-builder code ($010014..$01030d). Added typed status/type/
substate pointer aliases and 56 functional labels across these banks. Sprite comments
explain animation bounds, 12-bit fixed-point conversion, signed clipping, alternating
OAM priority order and the reserved leading OAM slots. Preserve differing forward/
reverse attribute masks and all unclassified continuations. Fresh verification passed
ok=true, byte_identical=true. Remaining code begins physical $014014 (cinematic/viewer)
and fixed-bank code at $01c010. Non-code inventory remains pending.

## Round 001 batches 3–5 — cinematic and engine/player
Cinematic/viewer classified code ($014014..$01566c) now has 70 functional labels:
ending state setup/fades, animation tokens, credits packets, sprite-zero raster
splits, viewer controls and stream/text upload contracts. Two contiguous routine
entry comments need boundary follow-up before final handoff.
Fixed-bank startup/NMI/mapper/stage control through physical $01d15e reviewed with
129 labels: inline return-address dispatch, serial MMC1 writers, NMI transfer packets,
controller masks, stage setup and camera/end-state transitions. Player/entity/HUD
code from $01d15e through $01e9eb reviewed with 151 labels and RAM/array names:
movement, terrain sampling, jump/flight mechanics, resource/damage state, attack
rectangles, sprite/HUD emission and spawn-prefix constraints. Sparse fragments name
what is established and explicitly delimit unknown continuations.
Initial player verification caught duplicate label names for an input-speed setter
and flight-motion resolver. Renamed the former; fresh verification passed byte-identical.
Remaining classified code starts physical $01f138 (stage CHR/camera/map consumers,
terrain queries, cross-bank wrappers, terrain-edit packets). Non-code inventory and
cross-bank symbol consistency remain pending; no successful handoff/audit claimed.

## Round 001 batch 6 — map/camera/cross-bank consumers
All 537 classified code scaffold entries now have readability review credit.
Added 70 labels for remaining code ($01f138..$01fa49): stage CHR selection,
pause/audio latches, camera integration, column staging, five-byte metatile and tile
records, terrain caches/direct lookup, bank-changing wrappers and terrain-edit packet
prefix. Fresh verify: ok=true, byte_identical=true. One contiguous packet-completion
entry comment needs exact-boundary follow-up. Remaining phase work is non-code/unknown
inventory credit, shared fixed-bank/hardware aliases across call sites, and concrete
boundary/name correction checks followed by final phase verify/read refresh.

## Round 001 commentary complete — full current-source readability
All 871 scaffold entries reviewed: 537 Code, 97 Data, 32 Image, 1 Text and 204
explained Unknown intervals. All 614 discovered functional units have physical
ranges, bank/view context where relevant, summaries and current source locations.
All current classified source is readable; no deferred readability ranges remain.
Unknown meanings remain explicitly bounded, not promoted to structural claims.

Completed consistency work: 351 fixed-bank routine/block aliases are used across
all call sites, shared NES register aliases replace numeric PPU/APU/controller bus
operands, and known input/motion flags have useful constants. Exact internal starts
were corrected for ending scene setup ($80bc), viewer input ($91d3) and map-packet
completion ($f384); their comments and unit locations now match instructions.
Corrected the animation-cursor block description: frame remains in scratch $d2,
while the routine returns A=0. Reviewed non-code inventory against retained uniform
run evidence, inline dispatch contracts, header/title/vector bytes and CHR format.
All 88 uniform Data runs retain uncertainty about consumer/fill purpose.

Final fresh verification: ok=true, byte_identical=true; source game.asm SHA256
82b734ec6d4dae3b2796795626d082b42db5e2621ac3b34d87659990e0d6bff1.
Reading copy refreshed after that source edit; assessment and exact verification
are retained under analysis/round-001/commentary/. ROM/map/state hashes unchanged.
Readability completion does not establish whole-ROM classification: 97140 bytes
remain Unknown. Unresolved mechanics and concrete redirect consumer questions are
in uncertainties.md. Final editorial audit remains pending for final acceptance;
no audit command, archive, deletion/cleanup, toolkit edit or publishing performed.
No toolkit issues found. Disk checked with 28 GiB free; analysis about 184 MiB.
Earlier batch pending/frontier statements above are historical and superseded here.
