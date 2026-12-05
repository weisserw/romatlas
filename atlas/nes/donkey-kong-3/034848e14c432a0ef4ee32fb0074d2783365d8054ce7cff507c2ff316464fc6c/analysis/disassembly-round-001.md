# Round 001 disassembly handoff

Exactly one disassembly pass completed. Structural classification is complete; overall workflow remains incomplete pending full current-source commentary/readability and final editorial audit.

ROM classification: 100.00% (24592 / 24592 bytes classified; 0 bytes unknown).

| Physical region | Code | Data/image | Unknown |
|---|---:|---:|---:|
| Header [0,16) | 0 | 16 data | 0 |
| PRG 8 KiB bank0 [16,8208) | 6951 | 1241 data | 0 |
| PRG 8 KiB bank1 [8208,16400) | 3842 | 4350 data | 0 |
| CHR [16400,24592) | 0 | 8192 image | 0 |

Totals: code10793/data5607/image8192, 69 regions. Effective NROM CPU slots [0,1,0,1]; CPU aliases preserved in explicit code views. Static provenance does not assert natural execution. Retained runtime coverage union is at least1568 physical opcode starts including artificial states; full natural execution coverage is unknown.

Verified checkpoint: [map](../maps/pass-001.json), [report](pass-001-verification.json), [source](../generated/pass-001/game.asm). Internal [state](state.json) and portable [current map](../maps/current.json) saved/validated. Baseline verified once. Fresh pass-001 generation and whole-ROM rebuild are byte-identical. ROM SHA256 unchanged: `034848e14c432a0ef4ee32fb0074d2783365d8054ce7cff507c2ff316464fc6c`. Checkpoint map SHA256 `011015b318c91ffb90425201b80c3516dda413c27b0cf76a3f84395917fdc0fb`.

Accepted connected scope: reset/NMI graph plus main/menu/object inline-dispatch handlers; code inspected against exact lengths and overlaps. Naive branch traversal entered adjacent parameter data after known-flag BNE/BPL. Consumer-backed data barriers remove all such overreach. Initial five-word menu slice corrected to eight words after recognizing next independent entry. Large repeated tile/motion/note sequences classified generic data after reference/consumer and boundary checks; finer schema remains unresolved. Evidence: [decoded code](round-001/code-inspection.txt), [data inspection](round-001/data-inspection.txt), [full RPC log](round-001/direct-rpc.jsonl), [initial RPC log](round-001/rpc.jsonl), [ledger](investigation.md), [lead outcomes](leads.json). No unknown-range raw-export fallback counted.

Gameplay: title identifies Donkey Kong 3 (1984), exact revision uncertain. Natural Start/round01 blue arena and spray/up tested. Corrected practical RAM shortcut preserves handler3 prerequisites: restore `game-start.snapshot`, reassert buttons[], patch $60 cursor/$61 previous round/$3B=3; exercise [a,up] for bounded90frames/5Moperations/30s. Cursor9/round1 -> yellow R02; cursor27/round3 -> grey R04; cursor126/round14 -> blue R15. Intact screenshots confirm visits. Direct handler4 route was corrupt, retained as superseded failed attempt. From grey snapshot, $90=1,$43=0,$3B=9 plus same bounds reached GAME OVER. All edits artificial; actual accepted fetches are observation only in those states. Booklet and stage sentinel support cyclic progression, no separate ending/credits route established. [Recipes/checklist](scenarios.json), [research](gameplay.md), durable snapshots and screenshots in round-001.

Stop rationale: every physical byte now has structural evidence; no need further classification pass. Representative distinct systems/layouts/later progression and terminal game-over explored. No terminal investigation-exhaustion claim made. Proceed to commentary across the full current source, then review structural/data inferences and editorial gates. Unresolved: descriptive routine/RAM labels, detailed data schemas and sound/music meanings, exact game revision, natural reachability of all handlers. These do not constitute unknown structural bytes.

Toolkit: **no toolkit issues found**, no blockers; [report](toolkit-issues.md). Initial serve exit143 cause unknown; recovered successful annotations from saved log without baseline reset. Temporary local helper races corrected, not attributed to toolkit. Configured release binary used throughout. No toolkit edits, ROM changes, archive/publication or workspace cleanup.
