# Handoff: commentary, round 3

ROM classification: 100.00% (163856 / 163856 bytes classified; 0 bytes unknown).
3 of these bytes are data by authorized fallback and not proven. 163853 are classified on evidence.

## Scope
Reconciliation of the commentary with pass-004 (map sha256 0fc295f4...). The map changed only at 5:A931, 6:A931 and 7:F0BD, so only these places were reviewed. The review of everything else carries over from the final pass on pass-003. There was no full reread.

## Result
- Previous commentary preserved in analysis/round-2/commentary (69 files, compared by hash before the new baseline was made).
- Source: three comments and their end-of-line notes rewritten. No other line differs. The bytes are plain `.byte` data without a label.
- Copied map (source/mapping.json): the three regions differ in kind, provenance and evidence.
- Review: 2239 regions and 2944 units, as before. Three entries changed. 63 other entries differ only in line numbers.
- Tools: clist.py takes the kind of every item from the map and stops at a mismatch. build_source.py and make_review.py have a branch for the fallback bytes. analysis/regions.json is unchanged and still lists them as code.
- uncertainties.md, progress.md and editorial-audit.md updated. `editorial_audit` is reviewed.

## Verification
- `verify`, `read` and `audit` pass, byte_identical true.
- Review inventory equals the pass-004 scaffold in ids, offsets, lengths, kinds and evidence copies.
- Archive trial in a temporary directory, now removed: the rendered recipe equals commentary/source (15 files). Nothing was archived.

## Limits
- The meaning of the three bytes is unknown. Leftover code is the more likely reading. A caller, a reader or build information would reopen the question.
- The other limits in commentary/editorial-audit.md still apply.

## For the coordinator
archive-options.json needs these additions, because the archive command stops at Markdown files it does not know:
- documents: analysis/handoff-disassembly-r3.md, analysis/handoff-commentary-r3.md
- omitted_documents: AGENTS.md, editorial-audit.md, progress.md, prompt.md, uncertainties.md and workflow.md in analysis/round-2/commentary/

No commentary work is left.
