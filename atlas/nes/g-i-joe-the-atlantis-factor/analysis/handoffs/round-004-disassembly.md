# Round004 disassembly — pass-004, ROM incomplete

ROM classification: 99.99% (393206 / 393232 bytes classified; 26 bytes unknown).

Inputpass003 -> outputpass004; one pass. Accepted only3StaticData bytes117048..117051 fixedbank14 CPUC928..C92B, labelOamPartitionCursorStrides. Independent evidence: immutableC876 ADC $C928,Y preceded byC872 SpriteLayer load; known0/1/2 writers; three parallel full/boundary/cursor arrays; aligned04/04/6C values; leftRTSC927 and independent helperC92B. Concrete unofficial-code alternative crosses helper boundary/no supported contract. No natural execution/read claim. Consumed leadR003-sprite-partition-strides marked verified with historical correction retained.

Evidence analysis/round-004/{review-notes.md,immutable-review.hex,accepted-region.json,map-validation.json,classification-summary.json,identity-before.json}. Exact26unknownbytes/15ranges, perbank/kinds/provenance and hashes in classification-summary.13isolatedRTS,BD99threebytes,FFF0tenbytes retain local material code/data ambiguity; no forcedData/RTS and no terminal exhaustion claim. Existing connected OAM routines/arrays already classified. Broad saved Route16/AreaF/Cobra/endingCAST routes reviewed/reused without unchanged replay.

Fresh configured release mapvalidation/generation/verify byte_identical=true (analysis/pass-004-verification.json). Map/stateSHA9a20b45f106b0b35eeb33378fb500bdd45ca155744f988d79c6925bf150509cc. ROM unchanged. maps/pass-004.json/maps/current.json and analysis/state.json saved. Prior commentary untouched SHAbe57fd2697e3d575506d93f7aa70140603306ae9edb2917df40916fa5c407fb9,1040reviewed units retained. Next separate commentary/rebase: preserve prior reviewed source, add table role and remove stale unknown/no-consumer claim at physical117048; then redirect. Do not discard/recreate reviewed prose. Full current-source gate needs this small incremental review and fresh verification.

Existing NES-UPLOAD-001 remains nonblocking, no new toolkit issue. No forbidden operations. Server closed; disk24GiBfree/scratch436KiB; worker ceased writes.
