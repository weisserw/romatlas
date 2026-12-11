# Round004 commentary handoff

**Full current-source readability complete. Redirect next; whole-ROM classification and final editorial acceptance remain incomplete.**

ROM classification unchanged:93.67% (122789/131088classified;33680Code,89109Data,8299Unknown). Current map/state SHA256866bca3303add36a1ef5ff5abd192a04496fb03d14f0ad95f76d6ad8a830feb8; authoritative checkpoint round-004-disassembly-verified. No map/state/ROM changes.

Current source [game.asm](../../commentary/source/game.asm), SHA2561d7595c4b062da99c9c6c44c1b00124e785ab3ddb74f6ae7ab1e77c90f891eab. Fresh final byte-identical rebuild [immutable verification](../round-004-commentary-verification.json); [fullscope assessment](../round-004/commentary-assessment.json); [refreshed reading copy](../../commentary/reading-after.asm). All3096full-ROM scaffold records and1246meaningful units reviewed with physical ranges/source locations.1173prior units carried,65functional specs and8specific data units added; all871newCode/4454newData covered. No readability or naming backlog. Prior complete commentary retained under round-004/commentary-prior and prior-active; no frozen before source edited.

New explanations cover story row destination/blank selection, pickup inline dispatch, encounter sequence initialization and reset, count+3 PPU packet copying, OAM composition suffixes, actor slot clearing/response setup, threshold classes, phase template patching, motion-pointer adjustment, mapper-restoring actor suffixes and timed selection display. Concrete first-render naming errors were corrected against adjacent consumers before final source acceptance. Named local RAM and CPU lookup bases remain separate from physical data labels.

Corrections preserved in source and review:

- CF sign path subtracts one then common add one: net offsets4/5, with saved-A stack contract. Temporary10/11 and restored12/13 windows explicit; D7CA/DA2C restore BFshadow6 through C00B.
- AF92 writes caller A to queue slot17, then template16..0; patch offset has a supported caller precondition. Preceding overlapping entries remain unknown.
- AF59 physical1AF69 remains Unknown after equality-call C0CC. Bank5ordinal2 graph return lacks a compatible finite-return/extent discriminator; R4-AF59-RETURN remains useful. Mismatch suffix independently classified. No universal wrapper/DE88/D013 return.
- F853 indexzero word608E overlaps Code. Nine sprite pointers F855..F865 plus F867/F869 earlier sprite rows support local selectors1..11; F86B/6D/6F/71 are four separate bank3 PPU pointers. No complete16sprite domain.
- Rooted TXS/RTS structure and exposed return destination are separate. Matching-action A47D paths preserve stack/mapper and support E943 conditionally; mismatching escapes stay separate. Setup1B selected-header contract is local.
- D013's actual mechanics preserve A, clear partner response flags and tail-enter the response initializer. Selected-header support lies downstream; comments avoid treating it as a direct universal stream reader.

Generic text/packed/parameter blocks have bounded-inspection notes without invented format, codec, waveform generator, ownership or full natural selector domains. Remaining game meanings are described mechanically. These limits do not defer source readability. Unknown boundaries retain honest notes.

Redirect should use existing residual ledger/current references and R4-AF59-RETURN; no new runtime evidence or terminal-exhaustion claim. Broad gameplay routes/scenarios unchanged; no capture/replay. Final editorial audit deliberately not invoked.

No toolkit issues found:0confirmed bugs,0suspected bugs,0grounded missing features; no blocker. [Persistent toolkit report](../toolkit-issues.md). Configured binary unchanged. All source/assets/state/evidence local; no publishing, archive acceptance, deletion or cleanup. Disk26GiB free; round004evidence including preserved commentary38MiB.
