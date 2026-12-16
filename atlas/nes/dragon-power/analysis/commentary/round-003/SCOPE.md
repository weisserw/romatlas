# Round 3 current-source readability assessment

The full current-source scope is complete on pass-003-reviewed, map/state SHA256 5bce75f2ccd9d40874b60908a42454b3d0199aae21694d728893fbd0fa16ea47. The entire previous commentary remains at analysis/round-3/commentary. Preparation/carry already existed on resume;199 exact physical classified intervals and264 earlier units were reused, with concrete changed dependencies corrected rather than redoing sound review.

All589 full-ROM scaffold intervals are reviewed:304 Code,280 Data,one CHR Image andfour explained Unknown intervals. All1513 meaningful units have reviewed summaries and current source locations. No pending classified interval, naming/comment frontier or unreviewed discovered unit remains. Source covers45464 Code bytes,85619 Data bytes including the header,32768 CHR bytes andfive preserved Unknown bytes. The scaffold remains contiguous and unchanged in physical extent.

The assessment included complete new code across all four32KiB physical PRG pages. Effective8KiB contexts are[0,1,2,3],[4,5,6,7],[8,9,10,11],[12,13,14,15]; CPU addresses alone are not identities. Code/data roles and execution/natural reachability remain separate.

| Physical32KiB page | Code | Data | Unknown | Reviewed scope |
|---|---:|---:|---:|---|
|0, physical16..32784|27067|5699|2|NMI/split display, transitions, transient104-type behavior/contact/motion/render protocols,16-byte scene records, scripts, supports, pickups, PPU/material helpers|
|1,32784..65552|3613|29154|1|Map expansion, metatile/attribute queues, reference/camera fixed-point movement, material geometry/nonlocal blocking, transient collision movement|
|2,65552..98320|6547|26219|2|Patch/fade/palette consumers, six-byte transient lists, finite exit predicates, saved-scroll/preset fields, stage/descriptor/background tails|
|3,98320..131088|8237|24531|0|Carried audio review plus record wrapper, score/decimal/status, deterministic helpers, layered/sorted frames, controlled-reference state/contact/material/physics and layout actor consumers|

Data review reused accepted consumer/format and bounded pattern inspections under analysis/redirect/round-002-structural-contracts. Known fields/tables now have specific explanations and operands; mixed containers retain concise generic boundary/uncertainty notes where exact original subdivision remains unknown. No fabricated asset identities or schema were required. CHR retains its reviewed NES2bpp storage explanation; tile identities remain unresolved.

Source explanations cover inputs/state effects, finite table/record domains, page/stack contracts and meaningful control flow, with context-specific RAM, field and routine symbols. There are1042 new functional entry explanations, retained264 prior units and207 new data records. Current source and its local image/configuration assets remain buildable and local. Source locations in review.json point to current physical headers/actual instructions.

Concrete consistency corrections include scene-record0502=Y/0503=X; packed envelope ending9418 before code9419..942A; classified bank-one0A return continuation; shared contact helpers rather than motion;002F reference cooldown rather than a sound request or002E bounded-counter increment; BIT flag semantics; preserved non-stored orbit subtraction, incoming-carry arithmetic and RAM overlaps. Correction records and current note files preserve the reasoning; one-shot edit scripts are history, not resume commands.

The assessment used manual current-source/consumer reading and valid prior review credit, followed by targeted inventory/consistency checks. It is not the toolkit final editorial audit and does not claim that automated checks judge semantic quality. editorial_audit remains pending. No mandatory unchanged whole-source reread was imposed.

Unresolved meanings are documented mechanically in source and commentary/uncertainties.md: original scene/actor/tile/sound identities and natural selector domains, mixed data partitions, descriptor entryY dependencies and the orbit state-four update question. Q3-ORBIT-RETRACTION is a concrete later-redirect question in QUESTIONS.md; no classification proposal was made in commentary.

Fresh configured-toolkit verification passed byte_identical=true; source SHA256 81882bd610a4957489c1b839f5006a185c9723994021c64475cd9c79eb504902. The reading copy is refreshed. final-verification.json and integrity-final.json record the result and unchanged ROM/map/state/configured-binary identities. No final audit, redirect, toolkit edit, cleanup/deletion, publication or archive occurred.

ROM classification remains100.00% when rounded (163851/163856 bytes classified;5 Unknown), therefore incomplete. Residual physical ranges are14429..14430,34292,85825,92149. Local raw-preservation notes retain code-versus-data ambiguity; readability is complete independently of that structural limit.

Source-location metadata corrected after coordinator gate review: all2102 region/unit locations are relative to commentary/source as game.asm:line, and every file/line resolves correctly. checkpoint.py preserves that format. Source prose/bytes unchanged; fresh byte-identical verification and reading-copy refresh passed. See source-location-correction.md. No final audit was run.
