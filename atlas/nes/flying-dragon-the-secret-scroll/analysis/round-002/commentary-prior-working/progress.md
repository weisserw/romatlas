# Round 1 commentary

Current-source readability complete. Read all 6,499 original source lines and described 328 code fragments, 35 data regions and 278 unknown extents. Named 683 resolved entries/branches and supplied hardware, shared RAM, audio state, actor field and lookup symbols while retaining explicit instruction widths. Added compact reviewed units and source locations to the full-ROM scaffold; frozen baseline preserved.

Covered all currently classified source: 9,174 code bytes and 50,964 data bytes. Mechanical explanations include bank-call argument/result preservation, stack-based inline dispatch, controller history filtering, PPU packet records/queue, CHR page upload caching, note/envelope/channel ownership, text pacing, password wrap, sprite composition, graph selection and actor script records. Classification remains incomplete: 70,950 unknown bytes.

No remaining current-source readability ranges. Deferred meanings and unknown structure are recorded in uncertainties.md and local source comments; final editorial acceptance remains pending. No final audit run. Two coherent batches verified byte-identical; final verification and reading-copy refresh are recorded in the handoff.

No toolkit issues found; no toolkit, ROM, structural map or internal-state edits. Source/assets remain local.

Final verification: byte_identical=true; source SHA256 `b23980afa05c216bf8f54bab9f782160de2098fd16285a7c75e32518d5167469`. Reading copy refreshed. An intermediate data-label CPU/physical alias error was caught and corrected before the final pass. [Handoff](../analysis/handoffs/round-001-commentary.md).
