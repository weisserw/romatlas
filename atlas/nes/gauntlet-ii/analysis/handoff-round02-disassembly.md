# Round 2 disassembly handoff

Exactly one disassembly pass complete; **incomplete ROM**, next phase full current-source commentary. No commentary/redirect/toolkit change/archive/publication/deletion performed.

ROM classification: 100.00% (262156 / 262160 bytes classified; 4 bytes unknown).

Rounded100.00% is not completion. Accepted16778 new bytes (8855Code,410Text+137inlineData,7376otherData) after independent review of contracts, fixed-bank identities, instruction offsets and non-code boundaries. Retyped32768 already classified CHR bytes Image→Data, zero net:234directory+32037compressed stage records+497uniformFF. Remaining98304CHR Image bytes preserved.

Final checkpoint **round02-disassembly-b**: [verification](round02-disassembly-b-verification.json), [map](../maps/round02-disassembly-b.json), [source](../generated/round02-disassembly-b/game.asm). Configured release map.validate/save/export succeeded; checkpoint generation and fresh reassembly returnedok=true,byte_identical=true. Map/internal state SHA256 `748bd32ff8eaf2b9c069e2c96378be447f8674d83775de0422d3094d4b34bf99`; input SHA256 `4143483afe79c9f2b8acd8f85e3a5e9e62ff244af5e59e7aefe5ab8faf5f5c2b` unchanged. Round02-disassembly-a is a preserved unchanged-input checkpoint after rejected annotation setup; useb.

[Independent semantic review](round02/review.md), [fresh decodes](round02/contract-review.txt), [mechanical checks](round02/independent-check.json), [independent raw-container extent check](round02/container-check.json), [exact counts](round02/counts.json). Mechanical check covers4157 newly decoded instructions,80encoded seed matches and no overlaps; it is not alone a semantic proof. Primary redirect listing/data/consumer artifacts reviewed by reference. Isolated helpers accepted for specific input/output/stack/precondition contracts; no universal live caller requirement. Static provenance preserved.

Exact per-bank Code/Data(includingText)/Unknown: PRG0..12 each0/8192/0; PRG13=2661/5531/0; PRG14=6330/1859/3; PRG15=7652/539/1. Header16Data. CHR0..11 each8192Image/0unknown; CHR12..15 each8192Data/0unknown. Totals Code16643,Data146799,Text410,Image98304;597/597 regions have evidence.

Residual physical122429..122431 (bank14 CPUDE2D..DE2F,A61660) and128836 (bank15 CPUF734,60) remain materially ambiguous tiny stubs. Preceding jump/self-loop and following entry delimit them, but no discriminating entry/consumer/input-output contract proves code or data. Meaningful F3C6/F7DF entry wrappers were accepted separately because they establish downstream preconditions. See localized review in review.md; no arbitrary-PC replay or forced generic Data. This is an easy-gain handoff, not terminal exhaustion; redirect must assess any corrected inference under evidence policy.

All four ready leads verified, histories retained in leads.json; ambiguous-return-stubs remains blocked for specific missing structural evidence. Connected supported batch accepted rather than stopping at original lead boundaries. No unchanged runtime replay; natural coverage remains4060starts/6295contexts, artificial traces separate.

Progression checklist preserved in scenarios.json. Gameplay.md now records corrected request73..76/max-player/6402-permutation semantics and withdraws earlier46-only logical-stage identity. Source: redirect findings, later20RAM, reserved-results and paired-actor recipe. Naturallevel1 and artificial paired-actor combat, treasure and secret visits reused; ending unobserved, local request wrapping not exhaustive absence proof. Preserve prior commentary; **new source needs full commentary and CHR-stage-role correction**, then redirect and eventual editorial audit.

[Toolkit report](toolkit-issues.md): **no toolkit issues found**. Rejected malformed annotation attempts left durable state unchanged; supportedid0 and unique labels corrected them. Disk24GiB free/scratch160KiB. All internal data/assets remain local.
