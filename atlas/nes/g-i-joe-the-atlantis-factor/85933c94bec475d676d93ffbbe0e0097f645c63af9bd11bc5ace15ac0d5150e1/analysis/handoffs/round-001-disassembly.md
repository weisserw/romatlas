# Round001 disassembly

Status: one bounded productive pass complete; ROM incomplete. Next phase: full current-source commentary, then redirect; not terminal exhaustion.

ROM classification: 71.32% (280445 / 393232 bytes classified; 112787 bytes unknown).

Checkpoint `pass-001`: maps/pass-001.json,generated/pass-001,analysis/pass-001-verification.json. map.validate and whole-file byte-identical rebuild passed; input hash unchanged. Internal state and maps/current saved.15058 Code,3243 Data,262144 CHR Image;272351 Static/8094 Observed bytes. All793 regions evidence annotated; readability gate pending commentary. Exact180 residual PRG intervals and per-bank code/data/unknown in analysis/round-001/classification-summary.json and progress.md. Actual regions=793.

Scope/evidence: reset$F336 validated; bank-aware accepted roots + bounded static paths, no pointer-only code or mapper context carry across barriers. Generic54 uniform runs3221bytes after adjacent-format/reference/conflict checks. Large stage-matrix bytes remain unknown, not rejected merely for unknown semantics.6200 saved contexts, unique instruction starts by space {'ram': 167, 'rom': 4897}; RAM$0300 origin unresolved. All code is not claimed observed.

Gameplay natural: title/intro/worldmap; Up30f,A30f selects first route; character menu END starts briefing; A3f/release120f reaches Route01 action3446. Trace20f Right+A+B, then untraced180f Right+B ->3646. Clean/action snapshots and RAM saved. Title snapshot1107 ->Down3/release3/Start3/release60 ->password1176. A/B3f edits first grid,Right3/A3 moves character tocell2. Detailed scenarios.json/gameplay.md cite exact routes/screens/guide URLs. Later area,boss,ending deferred: attempted published near-final password shortcut but safe encoding/validation contract unresolved; no RAM/register edits done.

Leads: R001-password-contract inspect bank10$9000 physical$15010 and DB22/DB59; internal2KiB has no clear persistent14-grid array; Write1f trace tail dominated$B4,so filter hot writes or inspect PPU nametable consumer. Clean password-snapshot available; start emulator/import/reassert[]. R001-stage-data-matrices inspect larger bounded patterned slices of banks0-5 (generic data allowed without exact semantics). R001-indirect-dispatch at116203/129514/59197 has context roots and static barriers. R001-ram-upload needs immutable copy-origin proof. R001-late-game-progression use sourced near-final password or established stage contract, not arbitrary state brute force. leads.json records evidence,results,retry rationale.

Recovery: bridge57310 crashed on partial request; saved6200 roots retained, daemon3406 map.load lastcheckpoint then missing104 ranges2137bytes restored deterministically, no replay. Final checkpoint includes all recovery+noncode+static additions. Bridge3406 live finalmap/password1177; snapshots and roots durable. No toolkit issues found: analysis/toolkit-issues.md. No toolkit edits/downloads/publication/archive/deletion.
