# Manual fallback record

## Round 3 disassembly • pass-003-manual

ROM classification: 100.00% (163856 / 163856 bytes classified; 0 bytes unknown).

Explicit user batch authorization permits generic Data with Manual provenance and unknown meaning only for the exact residual complement of pass-002-fragments. Independently checked all physical offsets including the header against the restored store and matched the previous checkpoint. The gaps were exactly `[[13799,1],[46567,1],[112103,1]]` in decimal offset and length.

|Inclusive file range|PRG bank|Group and effective PRG slots|Region ID|
|---|---:|---|---:|
|$035E7–$035E7|1|G0 [0,1,2,3]|715|
|$0B5E7–$0B5E7|5|G1 [4,5,6,7]|716|
|$1B5E7–$1B5E7|13|G3 [12,13,14,15]|717|

Each $40 at CPU $B5D7 follows RTS and precedes an FF run. The copies share one module ending. RTI on a separate interrupt frame and a leftover literal both remain plausible. [R2 evidence](redirect/r2-flash/handoff.md) still applies. The [flash-end lead](leads.json) remains blocked pending independent layout, interrupt or read evidence. No ready leads. No new research, gameplay or execution claims.

Three unlabeled map.annotate additions have confidence 0.0 to express unresolved structure. All 714 prior records are unchanged. The total includes 163,853 evidence-backed bytes and three manual exceptions. Code remains 58,109 bytes including 8,049 observed. Non-code totals 105,747 including Image and the header. [Verification](pass-003-manual-verification.json) passed after store validation, save, portable export and validation. The rebuilt ROM is byte-identical and the input hash is unchanged. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Current source awaits round 3 commentary.

|Physical bank|Code|Non-code|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG 0|4959|3233|8192|0|
|PRG 1|4252|3940|8192|0|
|PRG 2|3147|5045|8192|0|
|PRG 3|2368|5824|8192|0|
|PRG 4|4959|3233|8192|0|
|PRG 5|4252|3940|8192|0|
|PRG 6|3147|5045|8192|0|
|PRG 7|2368|5824|8192|0|
|PRG 8|7546|646|8192|0|
|PRG 9|847|7345|8192|0|
|PRG 10|3147|5045|8192|0|
|PRG 11|2368|5824|8192|0|
|PRG 12|4959|3233|8192|0|
|PRG 13|4275|3917|8192|0|
|PRG 14|3147|5045|8192|0|
|PRG 15|2368|5824|8192|0|
|CHR 0|0|8192|8192|0|
|CHR 1|0|8192|8192|0|
|CHR 2|0|8192|8192|0|
|CHR 3|0|8192|8192|0|
