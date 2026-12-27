
## Round 1 disassembly, pass-001, incomplete

ROM classification: 99.99% (131077 / 131088 bytes classified; 11 bytes unknown).

Header 16 bytes of data. Whole ROM 32,211 code and 98,866 data. All 1,437 regions have evidence. The 4,539 distinct instruction starts cover 9,260 code bytes in the sampled runs, including 5,651 from unmodified inputs and 3,609 additional bytes from edited scenarios. Other code is Static. Source commentary and editorial review remain pending.

8K bank | Code | Data | Classified | Unknown | Observed code
---|---:|---:|---:|---:|---:
0 | 815 | 7377 | 8192 | 0 | 588
1 | 149 | 8043 | 8192 | 0 | 48
2 | 83 | 8109 | 8192 | 0 | 45
3 | 0 | 8192 | 8192 | 0 | 0
4 | 58 | 8134 | 8192 | 0 | 27
5 | 231 | 7961 | 8192 | 0 | 107
6 | 52 | 8140 | 8192 | 0 | 52
7 | 0 | 8192 | 8192 | 0 | 0
8 | 100 | 8092 | 8192 | 0 | 49
9 | 234 | 7958 | 8192 | 0 | 0
10 | 6198 | 1993 | 8191 | 1 | 654
11 | 1327 | 6865 | 8192 | 0 | 271
12 | 6735 | 1457 | 8192 | 0 | 1302
13 | 4258 | 3934 | 8192 | 0 | 443
14 | 7010 | 1172 | 8182 | 10 | 2760
15 | 4961 | 3231 | 8192 | 0 | 2914

[Baseline](baseline-verification.json) and [checkpoint](pass-001-verification.json) byte-identical, internal map.validate OK. Saved [state](state.json), exported [current](../maps/current.json), verified [pass-001 map](../maps/pass-001.json) SHA-256 6e4f210277700c6dd0daecaa404a0fd607af7c89c742cade511f63e2993cc4df. [Generated source](../generated/pass-001/game.asm) reassembled to f74dc7470d4090b40707dc40d353a89f5162c0001e4342694ad5d194bd836fce. No incoming leads or previous classifications. [Toolkit findings](toolkit-issues.md) — no toolkit issues found.

[Scenarios](scenarios.json) record trace windows, gains, captures and snapshot branches including title world select, play and attack, World 5, World 8 boss, ghost, dialogue alternatives, rescue, sinking island, beach, credits and return. See [gameplay](gameplay.md). First World 8 shortcut left stale art at the top row. Follow with transition 05 to configure the boss. Reuse arena.sav or story.sav. Further broad repetition has little prospect for the four unresolved spans.

Residual physical offsets including header are $1476F ($875F under [10,11,14,15]), $1C011–$1C018 ($C001–$C008), $1C0EC ($C0DC) and $1C656 ($C646), last three fixed [*,*,14,15]. Investigate caller or embedded table structure before interpreting these. Do not infer a return from opcode alone. See [investigation](investigation.md).
