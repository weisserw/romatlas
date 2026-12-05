# Round 002 commentary handoff

Status: complete current-source readability; no deferred readability ranges. Ready for coordinator review then sequential redirect. Final editorial acceptance/audit remains pending and was not run. ROM incomplete.

Scope Code23162/Data9296/Image131072/Unknown98630, classification163530/262160=62.38%. No classification/execution gain in commentary. 11474 instructions in188 compact execution slices;9779 carried by physical/CPU/length identity,1695 new mechanically reviewed. Prior1247 source labels retained except retracted ORA; current1519 labels include data. All direct branch/jump targets named, all slice starts named; consistent RAM/object/APU/table aliases. Full12250-row scaffold/65 units with physical ranges, effective context and current source links. [Scope](../../commentary/scope-assessment.json), [review](../../commentary/review.json), [checks](../round-002/commentary-work/handoff-checks.json).

Entire previous commentary preserved at analysis/round-002/commentary-prior-accepted/ before fresh preparation. New source carried exact unchanged instructions/names/prose only; all new code/data and affected dependencies explained. Geometry executable B3EC..B48E/BA72..BAF4 excluded from narrowed Data. ACAC action row corrected;9B14 biased-parameter question resolved (kind7..12 reads9B1B..9B20, not code). Detailed primary references and remaining uncertainty [here](../../commentary/uncertainties.md).

Source examples:

- [ProbeSectionPlaneBand](../../commentary/source/game.asm:4679)
- [TransitionSupportRectangle](../../commentary/source/game.asm:5260)
- [UpdateVisibleStageOverlay](../../commentary/source/game.asm:14171)
- [SaveSelectedPlayerProgress](../../commentary/source/game.asm:17558)
- [AlternateSimultaneousActions](../../commentary/source/game.asm:11461)

Fresh [byte-identical verification](../round-002-commentary-readable-data-verification.json), refreshed [reading](../../commentary/reading-after.asm). Map/state/current/frozen SHA 8c6a032257bd5c0abf6b70568c93358baf0b37de63a98ab2b21509695878eba4; ROM unchanged. Source hashes and reading hash in checks above. Prior coherent verification reports preserved; latest report also covers readable data prose and refreshed source links.

Redirect questions (Static caller/consumer contracts; no structural edits):

- CPU B86C/file00B87C context[4,5,14,15], raw00B87C..00B89E: four-pose cinematic caller at00B876. Inspect helper/return/bank writes. Source [call](../../commentary/source/game.asm:1204).
- CPU BA15/file01BA25 context[12,13,14,15], raw01BA25..01BD02: class-dependent timed-action contact caller01B9DC. Inspect carry/stack/bank contract. Source [caller](../../commentary/source/game.asm:12046).
- CPU D350/file01D360..01D364 Data: inherited map `SpawnColumnActorKinds` label contradicts LDA D350,Y / STA $AA,X at01D311/01D314; bounded Y0..3 selects activation delay. Source [consumer](../../commentary/source/game.asm:14650) and [data](../../commentary/source/game.asm:14710) use delay role. Reconcile annotation wording in the appropriate structural phase; extent remains valid.

Continue existing R2-CALLEE-RETURN/R2-DATA-BOUNDARIES; geometry BB8B/BD0E/AA2B, actor8AA6/919B, fixed C6E4/bank suffix and descriptors. Unknown scene identities, geometric units, indirect extents and explicit raw helper continuations are explained rather than omitted. No natural boss defeat/victory or full hardware compatibility claim; artificial ending evidence remains separate.

Toolkit: no new findings; persistent [report](../toolkit-issues.md) has NES-001 confirmed defect and NES-002 missing feature, no blockers. No ROM/toolkit/map edits, deletion/cleanup, publish/archive. All source/assets/internal state local.
