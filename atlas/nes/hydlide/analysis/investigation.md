# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Pass 001, Hydlide (mapper 0)

ROM classification: 100.00% (40976 / 40976 bytes classified; 0 bytes unknown).

No incoming leads. Structural hypotheses verified in [state](state.json), all physical intervals contiguous and annotated Static. CPU to file = CPU minus $7FF0. Code/data/unknown counts include text and images as data.

|physical inclusive|code|data|unknown|
|---|---:|---:|---:|
|header 0000-000F|0|16|0|
|PRG0 0010-200F|6895|1297|0|
|PRG1 2010-400F|7567|625|0|
|PRG2 4010-600F|6954|1238|0|
|PRG3 6010-800F|396|7796|0|
|CHR 8010-A00F|0|8192|0|

* NROM [0,1,2,3], vector entries $8000 JMP reset and $8003 register save through RTI. discover_context static only, max_instructions 16000, 1000 per page, 7318 instructions. Three unresolved indirect jumps. Followed paired LE loads into $00/$01 at $8B38, $D5FA, $CC9C, and two additional paths $C097 and $CB6B, plus RAM JMP built at $12 ($BAF2/$CF8E). Only PRG handlers classified. analysis.pointers stride 2 checked all seven sets. Doubled $47 selects 35 rooms, doubled $88 selects 22 actor types. Every table ends at its first handler. Parallel name, dimension, stat and room structures corroborate domains. Default RTS and shared handlers agree with dispatch and regular continuations. Combined discovery 10854 instructions, five known JMP indirect diagnostics, no overlap. Sequential decode checked every length against graph. $E2B5–C3 adds six instructions matching neighboring sound stubs, consecutive selectors addressing valid four-byte presets via identical tail call. Actual use unknown.
* Data references, gaps and patterns checked against these paths. At $D2DD all 35 count/address records consume adjacent actor lists ending exactly $D3D3, all types <22. $EC00 points to 35 contiguous room streams, each low nibble or 16 sums to 484 ($D524/$D5EB), last byte $FF52. Zeros through $FFF9. CHR is fixed pattern memory. See each map region for localized evidence. Sequence boundaries within sound and sprite tables remain uncertain.
* [Scenarios](scenarios.json) and [gameplay](gameplay.md) distinguish setup and interventions. Six retained trace files contain summary plus accepted ROM CPU instruction addresses, capacity 0 discards detail by design, aggregate_dropped 0 throughout. In field/castle/boss/victory/dragon/dragon2 order, new unique ROM starts 1239/240/686/146/667/150. Union 3128 starts spanning 6081 bytes by bank 1755/873/3258/195. All agree with static paths. Startup count separate. Only field in retained union was unpatched. RAM $36/$37 position, $47 room, $48/$49 grid, $38 life. $CAE6 tests all three fairy flags for Varalys. Forced winning attack proves terminal path execution only in edited scenario. No need to repeat failed collision attempts for classification.
* map.validate, save, export and [pass-001](pass-001-verification.json) verify byte-identical. No unknown complement or blocked leads. Confirm inferred behavior and improve names during commentary, including events, spell controls and sound sequence formats. Natural boss route and precise unused selectors remain open. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 1 redirect correction

The pass-001 fairy attribution above is superseded. Varalys placement at $CAE6 directly checks jewel, ring and ruby ($60–62). The edited active route also sets $72 to one HP. Fairy flags $64–66 combine into $67 for the separate Dragon damage check with $73. Password validation indirectly links fairies to the ruby through the grave. The retained boss and castle samples omit the placement instructions. [Static evidence and scenario limits](redirect/r01-7816845fff92/findings.md).
