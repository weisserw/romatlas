# Round 2 disassembly handoff

- Scope: one disassembly pass on pass-001: verify/apply ready redirect leads L-010..L-016, review residual ledger, S14 gameplay shortcuts.
- Checkpoint: **pass-002** (maps/pass-002.json, generated/pass-002). Verification analysis/pass-002-verification.json: ok,
  byte_identical true, map sha256 1089e01a...5605. Store analysis/state.json = maps/current.json (CLI map validate ok).
  Pre-pass backup: analysis/r2/state.pass-001.json.

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Per-bank (8K PRG, Code/Data/Text/Padding; unknown 0 everywhere): 00 4/4891/0/3297; 01 1705/3020/0/3467; 02 4/7917/0/271;
03 0/8062/0/130; 04 216/4826/275/2875; 05 3215/3504/0/1473; 06 4/8188/0/0; 07 1964/5848/0/380; 08 424/3474/1382/2912;
09 0/7299/0/893; 10 201/3029/4017/945; 11 402/4218/2084/1488; 12 3314/4878/0/0; 13 0/8192/0/0; 14 7626/566/0/0; 15 7508/673/11/0.
Header 16 Data; CHR 131072 Image. Totals: Code 26587, Data 78601, Text 7769, Padding 18131, Image 131072.

## Lead outcomes
- L-010 verified: toolkit discover_context + JSR/fallthrough closure (analysis/r2/l010c.py) = 1178 B code in 10 regions (ids 1031-1040),
  incl. replacements of generic Data 901 ($BA3B) and 955 ($89AE); id 566 shrunk; Text id 1041 $ECF5-$ECFF. Static only.
- L-011 verified: 12 Code fragments (ids 1042-1053; conf 0.55, reachability unresolved; incl. Joy2 ending shortcut $C237, $C18D
  replacing Data 1014); $876F-$8770 Data (id 1054).
- L-012 (5484 B), L-013 (2486), L-014 (2008), L-015 (1882, conf 0.6), L-016 (125 Data + 7 Padding) verified: unknown gaps inside
  the delimited structures annotated; existing regions preserved.
- Residual 649 B: 25 gaps hex-reviewed -> generic Data conf 0.6 (analysis/r2/apply_resid.py has per-gap rationale).

## Gameplay (scenarios.json S14, artificial)
Inn save reached (PRG-RAM $6004-$603D written, 2 gold paid); battle victory reached ($5C=$7F; Exp 0->1, treasure box);
guild level-up not reached (Guild_LevelUp step/Joy1Pressed contract unknown). Natural reachability not claimed.

## Changed ranges vs pass-001 (for commentary carry-over)
Full list: analysis/r2/changed_ranges.txt and analysis/r2/changes.json (357 edits with lead, id, phys range).
- Removed: id 901 (0x0fa4b-0x0fa54), 955 (0x189be-0x189c8), 1014 (0x1c19d-0x1c1a5) -> now Code ids 1034, 1037, 1042.
- Modified: id 566 now 0x1eb7c-0x1ed04 (was to 0x1ed07); new Text 0x1ed05-0x1ed0f.
- New Code: 0x0be65-0x0bf75, 0x0f8dc-0x0f909, 0x0f9cd-0x0fa37, 0x0fa4b-0x0fa54, 0x17c10-0x17da1, 0x188b5-0x1890d, 0x189be-0x189c8,
  0x1f83d-0x1f85e, 0x1f864-0x1f868, 0x1f881-0x1f949, 0x1c19d-0x1c1a5, 0x1c247-0x1c255, 0x1c6a6-0x1c6c3, 0x1d3e2-0x1d3e3,
  0x1d5f1-0x1d5f2, 0x1e3f7-0x1e3f8, 0x1e9d5-0x1e9d6, 0x0aed6-0x0aefb, 0x0f836-0x0f839, 0x11c57-0x11c5a, 0x18189, 0x18781-0x18793.
- All other pass-001 regions unchanged (same ids/ranges); new Data/Padding regions only fill former unknown gaps.

## New leads / unresolved / deferred
- L-017 (commentary): names/comments for new handlers (EffectHandlers, SndControlHandlers 0-2/8, StoryVblankJobs, EventSprite/Event62
  jobs, bank-5 $BC00 equipment stats, L-011 fragments); optional merge of gap Data with neighbours into named structures.
- Unresolved: reachability of L-011 fragments; specific roles of conf-0.6 residual/L-015 data; guild level-up contract; editorial audit.
- Toolkit: TK-003 addendum (discovery stops at indirect/indexed stores too). No toolkit changes. Server stopped; scratch in traces/scratch/r2.
