# Disassembly round 01 handoff

**Incomplete. ROM classification: 84.04% (220315 / 262160 bytes classified; 41845 bytes unknown).**

Phase complete: one substantive disassembly pass, not terminal investigation exhaustion. Next phase: commentary against the full current source, then redirect for R01-L001–003. No consumed lead IDs (initial ledger empty); produced R01-L001, R01-L002, R01-L003. No toolkit edits, publishing, archive or cleanup; ROM unchanged.

## Checkpoint and verification

- Internal map: [state.json](state.json), portable export [current.json](../maps/current.json), immutable checkpoint [pass-001.json](../maps/pass-001.json).
- Generated source: [game.asm](../generated/pass-001/game.asm); [verification](pass-001-verification.json): map validation OK, generated assembly rebuilt byte-identically; SHA256 b58e7a798304ada6c01098dd790eb3a784fbb49f95eb114e1114cbc3d0161312; checkpoint map SHA256 ec4071d6be107e8f55b31fb85a3cc43f84745d80f1917c48eebd4fa31ad1a3e3.
- Baseline established once and verified: baseline-verification.json. Raw fallback does not classify bytes. Source readability/editorial work remains for commentary; generic region labels and incbins are not final readable restoration.

## Structural evidence

7096 code bytes, 82147 data bytes, 131072 CHR image bytes; 442 regions, all with evidence strings. Exact unique-byte counts include the 16-byte header. Unknown complement has 153 physical intervals in [counts.json](round01/counts.json); no unknown/raw fallback counted.

Full CHR montage ([chr.png](round01/chr.png)) establishes coherent sprites/scenery/fonts across all 8192 tiles. PRG0–7 payloads are patterned resource data; PRG8–9 contain nested pointers and repeated sprite-like records. Whole payload byte-pattern inspection and available graph were checked, without claiming exact record schemas. Independently identified last64-byte replicated reset/RTI/vector stubs were separated from data, not swallowed by blanket resource annotations. resources.py and sprite-resources.py preserve exact role/boundary reasoning. FF intervals are generic data, not asserted original fill semantics.

Accepted boot/gameplay instruction fetches seed direct static closure; game-candidates.json contains 3278 unique instructions / 6936 bytes before replicated stubs. No BRK/KIL candidates; indirect and mapper boundaries stop inference. classification-groups.json and game-annotation-groups.json preserve annotations; overlap exclusions remain local. Effective physical 8 KiB banks and CPU views retained; artificial scenario execution is not natural reachability. Code annotations are structural claims, not proof every branch naturally executes.

## Gameplay and execution

Demon Sword title confirmed. Source instructions and RAM hypotheses recorded with URLs in [gameplay.md](gameplay.md); replay recipes/status checklist in [scenarios.json](scenarios.json). Natural Bamboo Forest start, sword/darts, directional jump/movement and pause exercised. NES requires full `buttons` arrays; prior button/pressed attempts were no-ops and are not gameplay evidence.

Artificial RAM stage domain 0..6 independently confirmed by INC/CMP 7/wrap code. DDF5-only restarts switched banks but left stale scenery; earlier DDEE initialization includes E455 and produced distinct stage2 temple and stage6 fortress scenes with movement/sword inputs. HUD remains imperfect, so no fidelity claim. Stage4 and bosses/gates/other stages remain attempted/deferred as specifically recorded. Practical final-completion entry DF1A ran 3 traced frames and two 180-frame captures, showing a distinct transition but no confirmed ending/credits. Process ended143 during third wait before trace export; no pending runtime work or claimed ending success.

Saved context pages establish at least 2477 unique physical instruction starts, including at least 1883 from natural scenarios. Several contexts pages were limited to 1000 of larger totals; these are lower bounds, not full execution coverage. Trace detail dropped after bounded capacity; available summaries report aggregate_dropped 0. Tracing-disabled travel plus short useful captures used after expensive full startup traces. Durable snapshots include initialized correct-game and fixed-stage2/6; import in a fresh server after map.load/emulator.start and reassert intended buttons.

## Remaining work and phase frontier

Unknown bytes concentrate in PRG 10–15. Direct graph is now classified; useful next steps require dispatcher/selector boundaries, stage-dependent initialization and final-script state. Leads contain concrete addresses, artifacts and discriminating recipes. No terminal exhaustion/rejection review asserted: these questions go to redirect, not another blind replay. Generic resource semantics may be refined during commentary without holding classification hostage to exact original layouts.

[Toolkit issues](toolkit-issues.md): one confirmed documentation/API validation issue NES-001 (shared input example silently ignored on NES), workaround proven; no toolkit changes, no blocker. No other confirmed/suspected bugs or missing features. Repeated empty discovery pagination was a local driver mistake, corrected; 89 MiB RPC history retained as scratch. Selected evidence is referenced above; all intermediate/scratch records preserved. Disk remained about 1.1 GiB free after bounded work.

## Per-bank counts

Data/image column includes CHR Image classifications. Each bank is physical 8 KiB; header separate.

| Bank | Code | Data/image | Unknown |
|---|---:|---:|---:|
| Header | 0 | 16 | 0 |
| PRG 00 | 0 | 8192 | 0 |
| PRG 01 | 32 | 8160 | 0 |
| PRG 02 | 0 | 8192 | 0 |
| PRG 03 | 32 | 8160 | 0 |
| PRG 04 | 0 | 8192 | 0 |
| PRG 05 | 32 | 8160 | 0 |
| PRG 06 | 0 | 8192 | 0 |
| PRG 07 | 32 | 8160 | 0 |
| PRG 08 | 0 | 8192 | 0 |
| PRG 09 | 32 | 8160 | 0 |
| PRG 10 | 973 | 0 | 7219 |
| PRG 11 | 0 | 0 | 8192 |
| PRG 12 | 799 | 0 | 7393 |
| PRG 13 | 1183 | 0 | 7009 |
| PRG 14 | 3076 | 0 | 5116 |
| PRG 15 | 905 | 371 | 6916 |
| CHR 00 | 0 | 8192 | 0 |
| CHR 01 | 0 | 8192 | 0 |
| CHR 02 | 0 | 8192 | 0 |
| CHR 03 | 0 | 8192 | 0 |
| CHR 04 | 0 | 8192 | 0 |
| CHR 05 | 0 | 8192 | 0 |
| CHR 06 | 0 | 8192 | 0 |
| CHR 07 | 0 | 8192 | 0 |
| CHR 08 | 0 | 8192 | 0 |
| CHR 09 | 0 | 8192 | 0 |
| CHR 10 | 0 | 8192 | 0 |
| CHR 11 | 0 | 8192 | 0 |
| CHR 12 | 0 | 8192 | 0 |
| CHR 13 | 0 | 8192 | 0 |
| CHR 14 | 0 | 8192 | 0 |
| CHR 15 | 0 | 8192 | 0 |
