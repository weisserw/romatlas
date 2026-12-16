# Round 1 disassembly handoff

One substantive disassembly pass complete; whole-ROM task incomplete. Next phase commentary over all classified current source, then redirect. Input initialized/no map; output pass-001, intermediate pass-001a preserved.

ROM classification: 61.30% (120,527 / 196,624 bytes classified; 76,097 bytes unknown).

Code13,723; data41,268 (includes header16); image65,536. Exact per-bank counts: counts.json and ../progress.md. Internal state ../state.json; portable map ../../maps/current.json; frozen checkpoint ../../maps/pass-001.json. ../pass-001-verification.json: map valid and generated/pass-001 byte-identical. Input SHA remains e52d6b82d09318b47688e49f1149f12e83de9ee20d60dd5a8c317541d23e0435. Map SHA826fd34f045baec1b44b4ea8926311a9dca5c582d1e3652f9f7d50dfa3932230.

Evidence and outcomes:

- Initial vectors/reset context [0,1,14,15], then observed effective contexts; roots in contexts.json, game-contexts.json, movement-contexts.json, walk-contexts.json, password79-contexts.json, shortcutresult-contexts.json, latecombat-contexts.json. Matching *-discovery.json stores bounded candidate/reference/diagnostic evidence; physical overlap checks preceded annotation. Observed roots distinguish actual fetches from Static connected paths. RAM execution retained without invented upload origin.
- uniform-runs.json records exact maximal physical intervals, byte values, bank context, both boundary byte strings and available direct references. No mapped code overlaps; long constant-byte runs classified generic Data, not inferred fill. Nearby consumers and first-page available references inspected; meaning unresolved. CHR declared PPU pattern storage classified Image; hardware-vector six-byte structure separately identified.
- PasswordGlyphTiles physical7BA9 length32: consumer masks index1F; observed A→B and tile values confirm alphabet. PasswordColumnOffsets physical6468 length9: cursor wraps0..8 and indexed renderer uses exact nine signed offsets. password-consumer.json and passscreen-diff.json support role/bounds. No original source/toolchain layout claimed.
- Title, menus, Elf, floor01 maze/shooting/walking and artificial floor79 visited. Sourced password S4BCMMOPP entered by supported RAM buffer edit after consumer proof; password-patch.json records exact addresses/values and clean source snapshot. later79-1.ppm shows floor79; shortcutresult and latecombat roots show actual artificial-state execution. Final-room A3/A8=99 patch left room79 visible: final-room-1.ppm, final-room-patch.json. Stage-number writes alone are not successful progression.

Concrete remaining questions (not terminal exhaustion):

1. L001: floor1 A3/A8=0 versus floor79=78. A3/A8 patch was too late or incomplete for map initialization. Inspect fixed-bank routines near physical1C6AE–1C7A0 and loader consumers at physical018B/01C0; combine observed contexts [0,2,14,15]/[1,2,14,15]. Locate actual transition/reload contract, save clean snapshot and patch stage before supported loader. Then try treasure-room, final-floor/dragon/ending and exercise representative systems. External final-vault code XRTW98Y7 is not itself an immediate stage-select code. Do not use Gauntlet II's unrelated RAM51.
2. L002: password decode has exposed compact data and consumer families. Continue validators/decoded-stat bounds and stage initiation from saved password screen; independently inspect table endpoints. Buffer nine symbol indices at C8+2*i is reversed on screen; charset ABCDEFGHIKLMNOPRSTUWXYZ123456789. Already proven UI tables are annotated. Other candidate pointers/returns remain hypotheses.
3. L003: substantial unknown PRG complement remains. Continue effective-bank control flow across mapper gateways/indirect dispatch and inspect adjacent repeated records before generic Data fallback. No whole-gap data classification, legal-decode-only code or coverage-only exhaustion.

Normal early-game replay ceased being useful after representative mechanics; later-room shortcut provided broader structural evidence. Further transition work requires understanding loader timing, so redirect is appropriate after full current-source commentary. No terminal rejection review claimed. Unknown meanings can receive mechanical commentary without blocking readability.

Toolkit: NES-DOC-001 in ../toolkit-issues.md (generic button/pressed docs versus NES buttons array); no toolkit edits. Exact successful schema buttons:[...],port:1, release buttons:[]. Snapshot/frame exports require new filenames. Timeouts were bounded partial observations; externally terminated143 sessions were replayed in short durable chunks. Replay helper replay_driver.py/rpc_driver.py takes source snapshot stem, new destination stem and JSON sequence [[buttons,frames,traced],...]; use new destination paths.

Local artifacts remain local. No archive, publication or cleanup performed. Disk24GiB free; scratch792KiB. Source readability is pending commentary, separate from classification and rebuild verification.
