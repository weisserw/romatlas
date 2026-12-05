# Round01 commentary handoff — current-source readability complete

Input checkpoint [pass-001-disassembly](pass-001-disassembly-verification.json), map SHA256 `58b3650f0f49c6d3d6a4a51359b76b4a903cb42693591ca74483838dd6ef96ee`. Current map/state and frozen commentary baseline/state are byte-identical. Input ROM unchanged. No structural annotations changed.

Covered all current classified source:17,369 Code bytes in banks4/5/8/9/10/12/13/14/15;49,798 Data bytes;131,072 Image bytes. All1,165 full-ROM scaffold entries and326 meaningful units now reviewed, including honest notes for282 unknown intervals totaling63,921 bytes. No pending current-source readability ranges; [exact remaining list](commentary/remaining.json) is empty. Classification remains75.62% and incomplete; this phase does not supply structural completion or natural execution coverage. [Scope assessment](commentary/readability-assessment.json).

Local source [game.asm](../commentary/source/game.asm), [RAM/hardware symbols](../commentary/source/constants.inc), refreshed [reading copy](../commentary/reading-after.asm), [review inventory](../commentary/review.json). Fresh final [verification](../commentary/verification.json) reports `ok=true, byte_identical=true`; game.asm SHA256 `a5abd4e77f9d03f84cf36538fbfc952fda42b07202143f95abbc662499769f64`, constants.inc `5827c2fcf2ed2b4fecc126674f5006be3f3db6b809902bf4aacc63b14ac96406`. ROM SHA256 remains `6a10a2ec6dfc612f2e3b139f12623ac6bf0c1043710c9a56794719cc59f0d32e`.

Object state/animation/fixed-point motion, collision/probe records, opponent targeting/actions, audio bytecode/envelope/pitch, player input/stage scripts/spawning, background runs, PPU queue, camera rectangles, palette ramps, metasprites, interrupt/mapper wrappers all have mechanical purpose/control-flow prose and named entries. Bank-local and fixed/paired-bank direct targets are symbolized where the context supports them. Shifted object operands preserve slot+2 domains; target fields with overlapping compact layouts retain address-qualified mechanical names.

Examples:
- [integrate_directional_motion](../commentary/source/game.asm:1079).
- [scan_sector_surface_records](../commentary/source/game.asm:3074).
- [choose_opponent_action_candidate](../commentary/source/game.asm:6115).
- [classify_audio_stream_byte](../commentary/source/game.asm:7398).
- [decode_background_stream_control](../commentary/source/game.asm:10598).
- [map_logical_prg_pair](../commentary/source/game.asm:14608).
- [campaign_frame_loop](../commentary/source/game.asm:13200).

[Uncertainties and redirect questions](../commentary/uncertainties.md) carry precise audio/dispatch contracts and bank/data boundaries. Q01: indirect state/decision entry contracts. Q02: bank10/11 audio descriptor/stream boundaries anchored in known decoder consumers. Q03: narrower mixed records near physical$1828d/$1830b without widening prior code rejection. Q04: finalboss activation and ending/credits route. No new runtime experiments were required or claimed. Unknown bytes remain raw and explicitly unknown; routine units spanning gaps do not classify those gaps.

Consistency corrections: fixed$fc3f is an audio-command bank wrapper, not a stage-transition API; $068e/$068f is the separate palette-ready handshake. Post-poll controller bytes distinguish newly pressed from held input. Source avoids invented game-action names and documents mechanical axes/units, sprite linkage and generic record meanings as unresolved.

[Progress](../commentary/progress.md) retains batches and verification. Final editorial audit remains pending for terminal/archive acceptance and was not run. No archive, publication, cleanup/deletion, toolkit edit or ROM change. Disk~28GiB free; scratch96KiB, retained. [Toolkit issues](toolkit-issues.md): no toolkit issues found;0confirmed bugs,0suspected bugs,0missing features,0blockers. Temporary local annotation-script/label collisions were corrected and the final source independently rebuilt; they are not toolkit findings.
