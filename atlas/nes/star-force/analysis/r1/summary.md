
### Round 1 disassembly result, pass-001

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

|Storage and physical start|Code|Other classified|Unknown|
|---|---:|---:|---:|
|Header 0000|0|16|0|
|PRG 0 0010|7326|866|0|
|PRG 1 2010|6767|1425|0|
|PRG 2 4010|125|8067|0|
|PRG 3 6010|869|7323|0|
|CHR 0 8010|0|8192|0|
|CHR 1 A010|0|8192|0|
|CHR 2 C010|0|8192|0|
|CHR 3 E010|0|8192|0|
|Total|15087|50465|0|

All 429 [internal regions](state.json) carry Static structural evidence at 0.98 confidence. CNROM CPU $8000-$FFFF maps to physical offset CPU minus $7FF0 in slots [0,1,2,3]. Other includes 32768 CHR image bytes. No input leads, no unknown complement. No claim of complete editorial work or exhaustive execution. [Scenarios](scenarios.json) report 1305 unique naturally sampled starts (2550 instruction bytes) and 1671 combined starts (3298 instruction bytes including edited branches), out of 7391 mapped instructions. Initial 90-frame traced probe timed out at 20 s and was discarded. Fresh replay sampled one frame per milestone, zero detail retention by design, no aggregate drops. The ending, boss and Game Over evidence uses edited RAM.

[Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) byte-identical. map.validate, save, export, checkpoint validation and regeneration succeeded. [Checkpoint map](../maps/pass-001.json) SHA-256 878f853d14263ba5621faeb7935fca406aab2ab1d50adf130acb82b23aa4f6c6. [Generated source](../generated/pass-001) rebuilt SHA-256 25658bb31bcb41ca5d4472f7d5443bca135596b8b74347253f13f5c06367522e. [Toolkit report](toolkit-issues.md) — no toolkit issues found.
