# Round 2 classification exception

The user explicitly authorized generic Data with Manual provenance for the
exact remaining complement of pass-001, subject to a ten-byte ceiling.
Pass-002 preserves all 1,050 existing regions and adds regions 1051–1059
in the order below. Each has confidence 0 and unknown meaning. Offsets
include the iNES header. No structural proof or execution is claimed for
these nine bytes.

| Physical offset (decimal) | Length | File hex | PRG bank | Ambiguity |
|---:|---:|---|---:|---|
|2714|1|$00A9A|0|Noise bed, possible malformed skip or fragment|
|3104|1|$00C20|0|Noise effect, possible malformed skip or fragment|
|19419|1|$04BDB|2|After pickup tail jump|
|125203|1|$1E913|15|After left scroll exit|
|125405|1|$1E9DD|15|After right scroll exit|
|125580|1|$1EA8C|15|After top scroll exit|
|125784|1|$1EB58|15|After bottom scroll exit|
|127166|1|$1F0BE|15|After health tail jump|
|130844|1|$1FF1C|15|After rebound exit|

The two $2C bytes could start BIT instructions overlapping observed loads.
Decoding that alignment disrupts stack balance or sound register writes.
The seven $60 bytes could be orphan returns or separators. The neighboring
transfers already terminate their paths, and the reference checks found
no independent entry contract. The [original rejection review](redirect/r1-overlaps/review.md)
retains the competing interpretations and effective bank contexts.

Of 262,160 physical bytes, 262,151 retain evidence-backed classifications.
The remaining nine count toward map coverage only by this exception.
The [current map](../maps/current.json) and [progress record](progress.md)
distinguish that coverage from proof of every structural role.
