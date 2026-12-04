# Round 001 commentary: interrupted same-phase continuation

**Not ready for redirect. Current-source readability is incomplete.** Continue commentary from this exact frontier; do not begin another phase or prepare a new baseline.

Structural checkpoint pass-001 is unchanged: 163,698 / 262,160 bytes classified (62.44%); 98,462 unknown. Internal and portable maps are unchanged. Commentary's frozen baseline belongs to the same map/state identities.

Readability completed for all classified code in PRG00/02/03/06/07/08/09, totaling 11,093 bytes. Full banks were read, including all scattered classified fragments, not samples. Sound playback/stream commands, scrolling/terrain, HUD buffers/conversion, actor dispatch, input/contact and animation loops received functional notes and consistent mechanical symbols. There are 912 named instruction/control boundaries. Code review records carry bank context and source locations. All classified non-code regions (13,893 data/text bytes, 131,072 CHR bytes) have concise role/format/uncertainty notes. Unknown gaps have explicit boundary uncertainty, with raw bytes remaining opaque.

**Exact remaining scope:** 7,640 code bytes, PRG12 1,405; PRG13 1,614; PRG14 2,664; PRG15 1,957. `analysis/commentary/remaining-code-ranges.json` contains every pending interval and original execution view. Original frozen source starts this frontier at physical 98329 / CPU $8009, `commentary/before/game.asm` near line 7847. Read that full remaining source and complete names/comments in maintained `commentary/source/game.asm`; existing direct edits and frozen before/ must be preserved. This interruption reflects context size, not diminishing research returns or successful phase completion.

Continuation resources: `analysis/commentary/semantic-spans.json` has all interpreted functional anchors. `apply-reviewed.py` is a local editorial transform from the frozen source; it currently handles reviewed banks only. It is not toolkit generation. If extending it, preserve later edits, then run `finish-batch.py` to add non-code notes and rebuild source links. Alternatively edit maintained source directly. Review.json's scaffold must remain intact. Do not blindly mark remaining records reviewed.

Fresh verification passed with `python3 /root/romatlas/scripts/commentary.py verify .`: ok true / byte_identical true; `commentary/verification.json`. The source hashes are game.asm a30b8de19ac7d97840fc003b3cf847e1a485ece05df1188f657907e4e780cec2 and symbols.inc 1be4f5c10f549045cab9ace21442b57201333b297eefe3375b76c29dfb4c938d. `read` refreshed `commentary/reading-after.asm` after the final edits. Repeat both once the remaining banks are finished. Final editorial audit was deliberately not run.

Questions: event-result/season transitions in PRG07 $BD72..$BFA5; dialogue selector/control consumers for PRG10/11; state/animation identities and bank-aware indirect dispatch tables. Mechanical behavior is documented without invented game semantics. Detailed uncertainties: `commentary/uncertainties.md`. Existing disassembly leads remain relevant; no structural annotations changed and no runtime experiments were added.

Toolkit: **no toolkit issues found**, `analysis/toolkit-issues.md`. Input SHA-256 unchanged. Disk 2.3 GiB free; scratch 4 KiB. No toolkit changes, deletion/cleanup, archive, publication or redirect performed.
