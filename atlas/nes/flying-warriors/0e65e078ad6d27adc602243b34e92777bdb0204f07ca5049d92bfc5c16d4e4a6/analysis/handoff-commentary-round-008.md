# Round008 full current-source readability assessment

Current-source readability is complete across all 260562 classified bytes: 68802 Code, 93456 Data and 98304 Image. All 2118 scaffold rows and 3092 unit records are reviewed; remaining-ranges.json is empty. Classification separately remains 99.39%, with 1598 Unknown bytes (407 PRG and 1191 CHR). Final editorial acceptance remains pending.

The entire previous commentary was moved intact to analysis/round-008/commentary-round-007 before documented fresh prepare. preparation.json records every preserved file hash; check-scope.py verifies every file unchanged. Canonical baseline, state, manifest, scaffold and source mapping match round008. All previous source labels, operand definitions and 3090 unit identities remain. Carry uses unchanged physical dependencies and maintained source, without rerunning old mutation scripts.

The only changed classified dependencies are physical $3A761..$3A76C and $3A7EF..$3A7FA: 24 Static Data bytes and zero Code. SecondaryTransferWorkPointers uses six explicit little-endian words; SecondaryLiteralCommandIndices uses twelve literal bytes. Source explains the finite consumers, copy descriptor physical 117514, immutable origin physical 239120 -> RAM $0500 length 768, paired pointer loads, $071A index domain 0..4, explicit Y=$0A generated-buffer choice, descending twelve-index consumption and builder preservation of $15. Independent RTS/direct-call boundaries are documented. The fresh 260-instruction graph and its operand extents are disjoint from both islands. Evidence reused: analysis/disassembly-round-008/fresh-graph-review.json and analysis/redirect/r007-embedded-upload-data/. RAM addresses describe the copy contract, never ROM aliases or portable execution views. Secondary natural selection remains qualified.

Affected old notes now split the former 562-byte Unknown interval exactly around both tables. The password-input explanation now says remaining1191 executable CHR bytes rather than all1215. No supported execution-view claim or blanket Data workaround is introduced. Adjacent video data retains its independent layout explanation. Unknown game meanings and invocation limits remain explicit.

Full current inventory review reuses valid prior naming/commenting of journey/collision, combat/action/state/display, renderer/queues, audio, credits, mapper/NMI/frame services and resource formats. Every current row/unit, physical dependency, label, operand definition and source location is checked; no classified backlog or concrete affected-old frontier remains. Unknown residuals remain explained, including 538 secondary executable bytes under NES-001. Further natural selection and semantic identities are unresolved meanings, not deferred readability.

Fresh configured verification passes ok=true and byte_identical=true; reading-after.asm is refreshed. Maintained source has 58975 lines. The read-only archive.editorial_status contract reports only final editorial audit pending. No audit, archive, redirect experiments, map/state/toolkit modifications, deletion or publication occurred.

Exact identity hashes:

- input/game.nes: `0e65e078ad6d27adc602243b34e92777bdb0204f07ca5049d92bfc5c16d4e4a6`
- maps/current.json: `7009064f142f75fd2d3fe186a6c79d8d96936a2a8948d42e24d64e94612d9f22`
- analysis/state.json: `7009064f142f75fd2d3fe186a6c79d8d96936a2a8948d42e24d64e94612d9f22`
- commentary/baseline.json: `7009064f142f75fd2d3fe186a6c79d8d96936a2a8948d42e24d64e94612d9f22`
- commentary/phase1-state.json: `7009064f142f75fd2d3fe186a6c79d8d96936a2a8948d42e24d64e94612d9f22`
- commentary/manifest.json: `1b02e45145ded550d8908b73546ee320f4d07e1ee8be98c5860fbbf1254e6a8f`
- commentary/reading-before.asm: `d26db238325dec98bac70270efd76a1d3bbaf62ca02a60ec255aa2d57414e703`
- commentary/source/game.asm: `9e8f3bde6ca56207f127d2353189720db1a94b4ff307bfdca10b1cc16f7131b3`
- commentary/source/symbols.inc: `1ba9d8a07d86913ccc1fa91a5b31674bd4c9200ef2f905ca04694eb14abdc381`
- commentary/source/mapping.json: `7009064f142f75fd2d3fe186a6c79d8d96936a2a8948d42e24d64e94612d9f22`
- commentary/reading-after.asm: `381db7c6475b13a30b7a45ae7fdf543c9b2d8284fb14c352bf79294c2c326c2e`
- commentary/review.json: `9887680f6bb862b7588d59fadcccfa72c07f43bfc60675d96f190453976f6017`

Exact resumable frontier: round008 commentary is complete; coordinator independent acceptance and separate redirect remain. Final editorial audit and archive are pending. No commentary ranges remain.
