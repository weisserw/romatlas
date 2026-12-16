# Investigation ledger

Round1 disassembly; baseline absent at start, created and byte-identically verified. No prior classifications or ready leads. Local ROM unchanged.

ROM classification: 53.61% (140531 / 262160 bytes classified; 121629 bytes unknown).

[verification](round-001-disassembly-verification.json): ok=true, byte_identical=true; baseline separately verified. [Current internal state](state.json), [portable map](../maps/current.json), [checkpoint map](../maps/round-001-disassembly.json), [generated source](../generated/round-001-disassembly/game.asm). Exact hashes in [summary](round-001/summary-final.json).

Evidence: [RPC transcript](round-001/rpc.jsonl), phase-local reproducible scripts and snapshots in round-001; [static vector decode](round-001/static-decoded.json); [natural startup contexts](round-001/all-contexts.json); observed menu/route decodes, bounded static closure batches routeclosure/routeclosure2, and [uniform runs](round-001/uniform-runs.json). Initial incorrect reset discovery and incorrect CPU address password decode preserved but explicitly superseded; corrected password-routine-correct.json is authoritative. Every new code slice was decoded in explicit view context before annotation. No toolkit source edits.

Uniform data: maximal equal-byte runs >=32 with exact neighbor bytes; inspected bank starts, existing code, bounded references and overlapping static/observed paths. These are visibly repeated table-value storage, generic Data, not guessed fill/table semantics. Other heterogeneous PRG remains unknown pending consumer/boundary evidence. CHR is header-delimited PPU pattern backing classified Image; not recovered asset semantics.

R1-PASSWORD-CONNECTED: verified partial entry contract physical1FB83..1FC3F, bank15 CPUFB73..FC2F, numeric RAM0590..059E, cursor007C wraps15, controller0014&C0 returns. A submits; Start ignored. Both passwords accepted with A from clean snapshot. Exact patch recipes in gameplay/scenarios and *-accepted.py. Static/observed supported slices classified; remaining validator/data dependencies are a ready connected research lead.

R1-ACTOR-TRANSITION: late castle source password accepted, position candidate0034 changed152→168 under Down80. Further Down160, A10 and alternate Gibea right32/down160 did not change scene. Patching0034=200 restores168 after running. This rules out treating0034 alone as authoritative position; does not reject map exits, password route, or other actor contract. Strongest competing interpretation: movement target/render copy vs authoritative actor coordinate. Need inspect actual writers/actor structure before next RAM edit. No unbounded RAM search. Combat, later dungeon/boss and ending deferred for this missing fact. Opening narrative continuation was interrupted, not failed.

R1-DATA-BANKS: PRG0..5 repeated records appear promising; no whole-bank classification from decoding failure or lack of fetches. Inspect map consumer/bank6 and exact non-code boundaries; generic data can be accepted independently of semantic recovery. This is useful redirect research, not a rejection.

Stopping review: pass ends after supported connected closure and bounded gameplay alternatives; not terminal exhaustion. Unsupported hypothesis that single0034 patch would bypass exit was falsified specifically. Password Start test only showed ignored control, corrected A test succeeded. No broad rejected claims or source-guide facts were promoted to structural proof. Promising unknowns remain and belong to redirect; no global exhaustion assertion.

| Space/bank | Code | Data | Unknown |
|---|---:|---:|---:|
| Header | 0 | 16 | 0 |
| PRG 00 | 0 | 185 | 8007 |
| PRG 01 | 0 | 336 | 7856 |
| PRG 02 | 0 | 69 | 8123 |
| PRG 03 | 0 | 625 | 7567 |
| PRG 04 | 0 | 218 | 7974 |
| PRG 05 | 0 | 378 | 7814 |
| PRG 06 | 0 | 126 | 8066 |
| PRG 07 | 0 | 0 | 8192 |
| PRG 08 | 2017 | 38 | 6137 |
| PRG 09 | 186 | 0 | 8006 |
| PRG 10 | 531 | 290 | 7371 |
| PRG 11 | 0 | 0 | 8192 |
| PRG 12 | 536 | 0 | 7656 |
| PRG 13 | 27 | 0 | 8165 |
| PRG 14 | 2130 | 0 | 6062 |
| PRG 15 | 1745 | 6 | 6441 |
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


## Round1 redirect — combined ready batch

Completed attempt `redirect/r001-contracts-20261212`; [handoff](handoffs/round-001-redirect.md), [validation](redirect/r001-contracts-20261212/validation.json), [proposal summary](redirect/r001-contracts-20261212/proposal-summary.json). Accepted map/source unchanged:140531classified,121629unknown. Proposed71170newunknownbytes=18199Code+52971Data; projectedunknown50459onlyif independently accepted. Exact124unknown intervals/315bank-role-neighbor dispositions retained.

Resolved former0034 barrier using authoritative coordinate writers and terminated door records. Followed password fields/start records/common initialization, all finite spawn/NPC type roots, player entries, persistent handler writes and bounded computed states. Corrected overly broad bank-loss inference: collision probes restore the saved entry pair. Ten tileset/map containers,30 geometry/config entries,door/spawn/class/NPC catalogs,title and ending structures have consumer/boundary proofs; generic patterned data does not require invented game meanings. All productive immediate state targets in the finite graph were followed; no empty workflow cycle is requested.

Source-backed initialized shortcuts observed distinct combat areas, later castle/two arenas,throne boss and actual ending terminal screen. Artificial BD completion bypass and no natural-completion/defeated-boss claim are explicit in gameplay/scenarios. No further blind input or0034 retry. Deferred audio/text/graphics/extra choreography reasons in attempt deferred-avenues.md; this is not terminal exhaustion. Five ready leads retain prior outcomes and new recipes.


## Round 2 disassembly complete — ROM incomplete

ROM classification: 81.67% (214112 / 262160 bytes classified; 48048 bytes unknown).

Unique internal physical byte union; unknown gaps/raw fallback excluded. Added73581bytes:18199Code+55382Data (original71170supportedunion plus2411correctedspawn suffix). All original regions preserved verbatim. Counts include header/CHR structural backing; asset meanings and natural reachability are separate. [Summary](round-002/summary-final.json), [exact unknown complement](round-002/unknown-complement.json), [independent review](round-002/review.md), [decoder validation](round-002/review-validation.json).

Five ready leads consumed/verified as connected structural batches: R1-PASSWORD-CONNECTED, R1-ACTOR-TRANSITION, R1-DATA-BANKS, R1-TITLE-RECORDS, R1-ENDING-CONNECTED. Independent bounded decoder replay8550views/142groups plus finite producer/writer/caller, mapper-return and data-consumer bounds. Original negative-length bank13proposal corrected locally: B692..B695 is code; data1B6A5..1C0102411bytes. Original research artifacts preserved. No toolkit change. Static paths retain Static provenance;628accepted artificial fetch views support Observed slices with explicit edits/bypass provenance, not natural play. No new runtime execution claimed.

Existing successful broad gameplay reviewed/reused: representative sideview movement/jump/fire, latercastle,arenas,throneboss andactualterminalending. No unchanged experiment replay; no newly discriminating ordinary gameplay question remained after finite graph closure. Remaining audio/text/graphics directories need selector/extent/bank contracts and belong to next redirect after readable source; not terminal exhaustion. Produced R2-RESIDUAL-CONTRACTS (deferred to commentary/redirect; concrete starting references in handoff). Current-source commentary still covers old7172code bytes; new source has not received full readability review. No final editorial/completion claim.

Fresh checkpoint [map](../maps/round-002-disassembly.json), [generated source](../generated/round-002-disassembly/game.asm), [verification](round-002-disassembly-verification.json): ok=true,byte_identical=true. State/current/checkpoint SHA3e553190a121ec9845f3cc704288b2d4cb5a977adbf9ec330f64f2e89e71414e; ROM unchanged583d207b3c0c51dbabb5f5243c80d873f9de599a7a1632d9f1fd8c17042e1968. Internal map and stock portable export validate. Historicalbaseline/source/checkpoints/commentary/archive-options preserved.

Toolkit: existing NES-001 one confirmed documentation/API usability bug; zero suspected bugs/missingfeatures,no blocker,no new issues. [Persistent report](toolkit-issues.md). The local proposal-script correction is not a toolkit defect.

| Space/bank | Code | Data | Unknown |
|---|---:|---:|---:|
| Header | 0 | 16 | 0 |
| PRG 00 | 0 | 8192 | 0 |
| PRG 01 | 0 | 8192 | 0 |
| PRG 02 | 0 | 8192 | 0 |
| PRG 03 | 0 | 8192 | 0 |
| PRG 04 | 0 | 8192 | 0 |
| PRG 05 | 0 | 8192 | 0 |
| PRG 06 | 1167 | 156 | 6869 |
| PRG 07 | 75 | 0 | 8117 |
| PRG 08 | 2020 | 38 | 6134 |
| PRG 09 | 340 | 2858 | 4994 |
| PRG 10 | 533 | 290 | 7369 |
| PRG 11 | 1083 | 576 | 6533 |
| PRG 12 | 6805 | 404 | 983 |
| PRG 13 | 4988 | 2439 | 765 |
| PRG 14 | 3963 | 1688 | 2541 |
| PRG 15 | 4397 | 52 | 3743 |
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

## Round002 redirect — source contracts, ready batch

Attempt `redirect/r002-source-contracts-20261212` completes the current source-led investigation with48047 unique unknown-byte proposals (9812Code,38235Data), pending independent disassembly. Current accepted214112/unknown48048 remains unchanged. Ordinary direct targets and main/camera/map/HUD continuations, finite text/audio/graphics catalogs, actor/ending state contracts, numeric tables and bounded generic non-code tails are supported in contracts.md and exact manifests. Natural reachability remains separate; saved broad gameplay evidence reused. F965 pointer interpretation corrected to relative Y/X coordinates. Renderer animation indices220..223 fail the record model and are kept as padding-target uncertainty, separate from valid record extent and generic data.83AB22-byte RAM template is stored Data, not falsely native-ROM execution.

Exact actual complement and proposal dispositions are in unknown-ledger.json; input/source identity and boundary checks in validation.json. Single provisional residual0178E3/B8D3 is an excluded-type-zero RTS/data ambiguity, not a terminal exhaustion assessment. All produced handler-state targets are current/proposed code. See continuation-assessment.md for actual closure/reduced-prospect reasons and the compact `handoffs/round-002-redirect.md` for next review. Prior investigations and outcomes preserved; no map/source/toolkit mutation or runtime replay in this phase.


## Round 003 disassembly complete — ROM incomplete

ROM classification: 100.00% (262159 / 262160 bytes classified; 1 bytes unknown).

Exact internal unique physical union; percentage unrounded=99.999618553555%. Rounded100.00% is not completion: physical0178E3..0178E4, PRG11 CPU B8D3 byte60 remains unknown (excluded type0 return-stub/data ambiguity). Added48047 unique bytes,9812Code+38235Data, all Static. All 11620 original regions preserved verbatim; input/toolkit/prior commentary/source and historical checkpoints untouched. [Exact summary](round-003/summary-final.json), [unknown complement](round-003/unknown-complement.json), [primary independent review](round-003/review.md).

Independent configured release decode5606 views/139 bounded groups, exact bank/CPU/physical identities and instruction/role boundaries passed.137 data objects reviewed through actual text/screen/audio/renderer/actor/ending consumers, finite origins/endpoints, stack/mapper contracts and localized numeric/packed pattern checks; [structure validation](round-003/structure-validation.json). Corrected original text parser proof locally: ten linear records exceed256 after F7 transfer; actual executable prefixes stop F7/FE/FF with max250 bytes and cover every callback operand. Sole unselected B8FE/00F90E FE byte receives generic terminator Data, preserving original parse history. F965 is camera-relative Y/X; commentary must correct old pointer wording. RAM83AB22-byte copied template stored Data; renderer indices220..223 are padding targets, outside animation schema. Static utilities supported by coherent actor/PPU/task helper contracts, not pointers or legal decoding alone.

Five ready leads verified with corrections: R1-ACTOR-TRANSITION,R1-DATA-BANKS,R1-TITLE-RECORDS,R1-ENDING-CONNECTED,R2-RESIDUAL-CONTRACTS. No new observation/natural reachability claim. Broad initialized gameplay, later mechanics,boss and terminal ending scenarios reviewed/reused; no unchanged replay. All concrete proposal continuations have bounded supported outcomes; no useful new ordinary gameplay experiment identifies the one-byte role. Remaining inference goes to commentary/redirect after updated readable source; this pass does not assert terminal exhaustion. Current commentary/source intentionally preserved and stale for9812 new code bytes; full current-source readability and final editorial audit remain separate pending gates.

Fresh [checkpoint map](../maps/round-003-disassembly.json), [generated assembly](../generated/round-003-disassembly/game.asm), [verification](round-003-disassembly-verification.json): ok=true,byte_identical=true. Internal map validation passed. State/current/checkpoint SHA6bd822496e2027caeb977f527553ba63893baddb6d8728dd085e95014baa0d37; ROM unchanged583d207b3c0c51dbabb5f5243c80d873f9de599a7a1632d9f1fd8c17042e1968.

Toolkit: no new issues; existing NES-001 one confirmed documentation/API usability bug,zero suspected/missing features,no blocker. [Persistent report](toolkit-issues.md). Local missing cpu field in first rejected annotation request was corrected before mutation; not a toolkit defect. No toolkit edits,archive,publication or deletion. Disk24GiB free;scratch4KiB.

| Space/bank | Code | Data | Unknown |
|---|---:|---:|---:|
| Header | 0 | 16 | 0 |
| PRG 00 | 0 | 8192 | 0 |
| PRG 01 | 0 | 8192 | 0 |
| PRG 02 | 0 | 8192 | 0 |
| PRG 03 | 0 | 8192 | 0 |
| PRG 04 | 0 | 8192 | 0 |
| PRG 05 | 0 | 8192 | 0 |
| PRG 06 | 4411 | 3781 | 0 |
| PRG 07 | 1189 | 7003 | 0 |
| PRG 08 | 2239 | 5953 | 0 |
| PRG 09 | 340 | 7852 | 0 |
| PRG 10 | 594 | 7598 | 0 |
| PRG 11 | 1228 | 6963 | 1 |
| PRG 12 | 7520 | 672 | 0 |
| PRG 13 | 5580 | 2612 | 0 |
| PRG 14 | 5809 | 2383 | 0 |
| PRG 15 | 6273 | 1919 | 0 |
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


## Round004 disassembly — structural classification complete; final gates pending

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Added exactly1Static Code byte [96483,96484), CPU B8D3, PRG11 context[10,11,14,15], EndingNullHandler. No observed or natural-use claim. Independent primary procedure-directory/stack/no-op/same-directory return-stub/boundary constraints jointly support the role; strongest inert-placeholder competitor reviewed in [review](round-004/review.md). Earlier exclusion evidence applies to natural dispatcher lookup, not static procedure role. Exact configured decode and physical bounds checked in [primary validation](round-004/primary-validation.json). All original annotations preserved verbatim. Exact complement empty; [unique counts/per-bank/identities](round-004/summary-final.json). Broad initialized later gameplay/boss/terminal scenarios reused; no unchanged replay.

Fresh checkpoint maps/round-004-disassembly.json; generated/round-004-disassembly/game.asm; [verification](round-004-disassembly-verification.json) ok=true,byte_identical=true. State/current/checkpoint SHA612ae4563efa4453a025c14a319a1a1680b39e4ee8d6a316dce7681706ea3b4c. Input, configured binary, prior source/baseline and archive-options unchanged. No final completion claim: current-source commentary must incorporate the new byte and correct old type0/StartTask prose, then final editorial audit and verification.

Toolkit: existing NES-001 one confirmed documentation/API usabilitybug,zero suspected/missingfeatures,no blocker,no newissues; [report](toolkit-issues.md). Disk24GiBfree,scratch absent. No toolkit edits,publication,archive or deletion.

| Space/bank | Code | Data | Unknown |
|---|---:|---:|---:|
| Header | 0 | 16 | 0 |
| PRG 00 | 0 | 8192 | 0 |
| PRG 01 | 0 | 8192 | 0 |
| PRG 02 | 0 | 8192 | 0 |
| PRG 03 | 0 | 8192 | 0 |
| PRG 04 | 0 | 8192 | 0 |
| PRG 05 | 0 | 8192 | 0 |
| PRG 06 | 4411 | 3781 | 0 |
| PRG 07 | 1189 | 7003 | 0 |
| PRG 08 | 2239 | 5953 | 0 |
| PRG 09 | 340 | 7852 | 0 |
| PRG 10 | 594 | 7598 | 0 |
| PRG 11 | 1229 | 6963 | 0 |
| PRG 12 | 7520 | 672 | 0 |
| PRG 13 | 5580 | 2612 | 0 |
| PRG 14 | 5809 | 2383 | 0 |
| PRG 15 | 6273 | 1919 | 0 |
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
