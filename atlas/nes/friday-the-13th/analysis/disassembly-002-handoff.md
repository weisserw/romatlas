# Disassembly round 002 handoff

Print this exact report to the user before starting commentary:

ROM classification: 100.00% (65551 / 65552 bytes classified; 1 bytes unknown).

Status **incomplete**: 99.99847449353186% exact; one ambiguous physical $0431:$0432 / CPU $8421 byte60 remains. Accepted 10,897 new unique bytes, comprising 2,273 Static Code (1,016 instruction records) +8,624 Static Data. No proposals rejected except the already excluded lone byte, retained Unknown. Independent semantic/code/data review: analysis/disassembly-002/review.md. Fresh decoder and closed direct-successor/barrier check: independent-decode-check.json. Exact counts, annotation coverage and per-bank report: classification-summary.json; analysis/progress.md.

Current state/map and pass-002 checkpoint SHA256 `d68c16b3d521af3327b123e0343047da477f81f6deeb485ac3c2b0f3f077325d`. Internal validation and stock validation pass; generated/pass-002 byte-identical verification in analysis/pass-002-verification.json. Input ROM SHA unchanged. Previous labels/evidence/views/provenance retained. New annotations all Static, no natural reachability claims. Prior accepted observed coverage remains 4,841 starts /9,936 bytes; saved artificial progression fetches are separate.

Consumed IDs D001-ACTOR-INLINE, D001-RESIDUAL-DATA, R001-STATIC-UTILITIES verified with attempt history; new D002-8421-RESIDUAL deferred. Existing D001-PROGRESSION-CONTRACT verified routes reused; no forced empty gameplay run. Existing R001-REST-FLAGS requires commentary correction. Leads history preserved. Localized single-byte review remains relevant; this is not terminal whole-ROM exhaustion.

**Next commentary must preserve and carry forward the entire previous readable source/history**. commentary/source/game.asm SHA256 `791e2f72240435d12bca59c3bbc502acf6d10251c477d6cf477a7c65bdaaa930` unchanged. Do not regenerate over its sole copy. Prior entire-source readability credit exists at commentary/scope-assessment.md and analysis/commentary-001/scope-check.json; extend/reconcile against the complete resulting current source, including new code/data, rather than replacing reviewed behavior comments with generated scaffold. Fix F871:F879 warning: F874 LDX overwrites N/Z; BPL tests AudioRegisterOffset0/4/8/12, not control sign. Keep F87B command-pointer Data unchanged. Preserve sound-pointer explanations.

Broad late-game progression already verified via corrected timing/ABIs: lake/canoe, forest, cave, Jason, room24 boss, full ending and Start restart. Routes, exact RAM/CPU patches, budgets and captures remain analysis/redirect/round001/ and analysis/scenarios.json. Reuse, do not replay without changed question. Next redirect assesses only remaining ambiguity after full commentary; final editorial/archive gates still pending.

Two existing nonblocking toolkit documentation/schema findings in analysis/toolkit-issues.md; no new issues. No toolkit changes, ROM changes, publication/archive/deletion or competing live writer. Disk ~25GiB free; scratch172KiB.
