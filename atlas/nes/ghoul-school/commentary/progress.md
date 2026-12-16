# Round03 commentary

Current-source readability is complete for pass003. The entire prior commentary is preserved at ../analysis/round-03/commentary-before. All502 valid prior units and sound prose were retained; all37506 newly classified bytes (7610 code/29896 data), affected boundaries and concrete older stale-gap/context defects were reviewed. No classified-source readability backlog remains.

Full inventory:9905 scaffold records and1849 reviewed units (502 carried,140 new physical-run units,1207 semantic structures). Source covers all22114 code bytes,108972 data bytes and131072 CHR bytes, plus honest notes for the two Unknown bytes. The138 internal-entry explanations and physical data anchors describe meaningful routines, sprite grids/arrays, music/SFX formats, response vectors and strings independently of map slicing. Instruction/source walk spans262160 bytes exactly. Source references and unit dependencies were refreshed; final editorial audit stays pending.

Specific corrections include set-one43 frame words versus16 shared geometry cells, 17-byte sprite descriptors, universal three-byte music events, shared tempo/SFX zero bytes,109 nine-contact response vectors and65 text pointers comprising one RAM/64 ROM strings. Physical100EA retains one BIT storage copy with alternate LDY entry80DB and both contracts. Mapper register two/three callbacks are explained as physical4/5 and6/7. Concrete older unsupported-gap prose was revised. Scene-history byte shifting beyond its nominal record array is now described as encoded rather than silently normalized.

Fresh final verification ok=true,byte_identical=true; source SHA256 36fa4083c9ac213e3d2f595859446e2693726b52d4c85b6bdf5e5247dccf3a10. reading-after.asm refreshed; reading-before.asm now reflects frozen pass003 baseline. Map/state/baseline SHA2565b9357525e35ae6f54f0f3193d3b221b67b45ad64779a668df91b96d612020cd; original ROM unchanged. Local script errors (duplicate control label and omitted noninstruction lines) were corrected before final verification; failed intermediate output is preserved under round-03. No toolkit, classification, ROM, archive or publication changes.

Classification remains262158/262160 (rounded100.00%, incomplete): physicalCE09/DEEB stay Unknown. uncertainties.md and ../analysis/handoffs/round03-commentary.md preserve exact mechanics and unresolved meanings. Whole-ROM classification, natural reachability and final editorial/archive acceptance remain separate. No new gameplay run or compatibility claim.


## Final editorial acceptance

Editorial current-source acceptance is complete. Reused sound1849-unit/9905-scaffold review, then repaired concrete requestedMusic/actor-control contradictions; added26 descriptive internal-entry names and a shared SFX cursor-commit label; corrected pressed-control terminology and stale/repeated prose. All prior source/metadata preserved at ../analysis/final-editorial/before-editorial.tar.gz. Scope and findings: editorial-audit.md; exact labels and independent reference/hash checks: ../analysis/final-editorial/.

First final audit exposed older string-only nested unit references; all11137 now resolve to the same1849 reviewed inventory records without added physical claims. Final authorized audit passed ok=true,byte_identical=true,editorial_audit=true;9905scaffold records/11137embedded unit records checked. Fresh reading-after.asm was refreshed by audit. Source SHA256 38b707ad682c1d836eba094efc68be1e7f0aa6a4f1a166254aecef249257ecb7. All22891source references in range; embedded records match top-level inventory. Input ROM, current map/state, frozen baseline and phase1-state remain unchanged.

Structural terminal incomplete remains262158/262160classified bytes, exact Unknown CE09/DEEB; coordinator accepted corrected a02 rationale. Editorial acceptance does not establish whole-ROM classification, natural progression or compatibility. Existing NES-001 is nonblocking; no new toolkit issue or toolkit change. No archive execution, deletion or publication occurred. Final handoff: ../analysis/handoffs/final-editorial.md.


## Pass-004 manual fallback commentary

Full current-source readability is complete. The entire previous commentary, including prior source, frozen baselines, reviews and acceptance artifacts, is preserved at ../analysis/round-04/commentary-before/. The refreshed baseline/before/reading-before match pass-004-manual-fallback; independently maintained source was carried rather than regenerated. Map/state SHA256 is 072856e61c6f748849d21558b115356feffb90916539e1a7df916c871465990a.

All 9905 full-ROM scaffold records and 1849 sound reviewed units remain reviewed. Only physical CE09 (52745) and DEEB (57067), length one each, changed from Unknown to generic Data with Manual provenance. Source describes their exact $60 bytes, prior bounded inspection and explicit user fallback; orphan RTS versus scalar/separator remains unresolved. Two nearby stale unknown-classification statements and introductory prose were reconciled. No routine, symbol, operand, meaningful unit or source boundary changed. All prior 22114 Code bytes, 108972 prior Data bytes and 131072 CHR bytes retain their useful explanations; generic Data now totals 108974 bytes. Header is included in that data count. Full inventory checks and source references are recorded in ../analysis/round-04/inventory.json. No classified-source readability gap remains.

Fresh verification passed ok=true and byte_identical=true. Source game.asm SHA256 is 6c216b7c70581757a4ab1181b6351729fb5e9fd62ef7b0b6268552d70933cae7; reading-after.asm refreshed. Review editorial_audit and current audit.json explicitly remain pending for the separate final editorial worker. Prior acceptance is preserved as history, not asserted against the changed map. No research redirect, new execution, ROM/toolkit edit, archive, deletion or publication. Handoff: ../analysis/handoffs/manual-fallback-001-commentary.md.

## Separate final manual-fallback editorial review

Targeted final review is complete for pass-004. Reused the prior full 1849-unit editorial review and inspected every changed source passage, the exact CE09/DEEB boundaries and neighboring displacement/actor dependencies. No additional naming, prose or boundary repair was needed. Current inventory independently aligns all 9905 scaffold records with the updated map, retains 11137 matching embedded unit records, and validates 22891 references across scaffold, embedded and top-level units (11754 scaffold/top-level reference occurrences). Only the two exact one-byte Manual Data additions differ from the prior map; all other 9903 map records remain identical. Assessment and independent checks: ../analysis/final-fallback-editorial/.

The two $60 bytes remain unresolved orphan RTS versus scalar/separator; the user-directed generic Data fallback is recorded separately from evidence-backed structure. Review metadata now records the separate final editorial assessment. Strict configured audit result and final handoff follow below after completion. No source, ROM or toolkit edit, archive, deletion or publication occurred.

Strict configured commentary.py audit passed: ok=true, byte_identical=true, editorial_audit=true; 9905 scaffold and 11137 embedded records accepted. Audit performed the fresh rebuild and refreshed reading-after.asm. Source SHA256 remains 6c216b7c70581757a4ab1181b6351729fb5e9fd62ef7b0b6268552d70933cae7. Final handoff: ../analysis/handoffs/manual-fallback-001-final-editorial.md.

## Archive repair verification

Reconciled stale source/mapping.json companion metadata with the existing frozen pass-004 baseline; original preserved in ../analysis/archive-repair-backups/. Annotated assembly, review credit, current map/state, evidence and frozen baselines remain unchanged. Strict audit again passed ok=true/byte_identical=true/editorial_audit=true (9905 scaffold records, 11137 embedded unit records). Disposable archive probe passed ok=true/exact_source=true/byte_identical=true/editorial_complete=true. Diagnosis, exact scope, verification and retained limitations: archive-repair.md. No new classification, research or toolkit change.
