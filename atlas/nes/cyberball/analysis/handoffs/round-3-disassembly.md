# Round 3 disassembly handoff (pass-003)

Status: pass complete (all ready leads consumed); ROM incomplete overall (8839 B Static-only code,
commentary carry-forward). Input pass-002; no gameplay run (milestones all visited/unavailable).
Checkpoint: pass-003 - maps/pass-003.json (= maps/current.json = analysis/state.json), generated/pass-003,
analysis/pass-003-verification.json: ok, byte_identical true, map sha256 5d50f0ad...
ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).
Totals (1314 regions): Code 34252 (Observed 25413 / Static 8839), Data 95506, Padding 1330, Image 131072.
No byte changed kind. Per bank: analysis/progress.md. Tools: analysis/tools/round3/ (build.py reads
pass-002 state - rerun only against maps/pass-002.json; apply.py; stats.py).

## Lead outcomes
- R2-1 verified/applied: 125 B Static->Observed (artificial e9; natural reachability not claimed).
- R2-4 verified/applied (evidence text only, same bounds). Correction: $92FB (phys 103179) is an
  SfxScripts step-handler target (word at $9131, phys 102721) and $F5AE (128446, IRQ) is the IRQ
  vector target -> 22 islands / 743 B truly unreferenced. Commentary part (no-caller list incl. $AE41,
  $C620, $D4CE, $E40A, $EDE8, $EE33-$EE56, $EEB3-$EEFD, $EF74, $F5BD, $F5D0, $F715; helper library note)
  still to do; do NOT list $92FB as caller-less.
- R2-5 verified/applied: 47 x 1 KiB NtPage* pages, every one with a consumer.
- R2-2, R2-3: commentary-only, passed to commentary (recipes in analysis/leads.json).

## Changed physical ranges (commentary carry-forward)
Full list (84 regions): analysis/evidence/round3/changed-ranges.txt.
- R2-1 splits (bank 14): 116835..116866 (whole region now Observed); 117409..117420 (Observed);
  117443..117600 -> Obs 117443..117451, St 117452..117466, Obs 117467..117481, St 117482..117600;
  120323..120396 -> Obs 120323..120351, St 120352..120396; 121010..121057 (OfferRobotUpgrade body)
  -> Obs 121010..121013, St 121014..121016, Obs 121017..121020, St 121021..121037, Obs 121038..121057.
  Generated source will show new "(Observed/Static code from physical ...)" markers there.
- R2-4: evidence-only on 24 regions (ids 40,1118,330,418,680,757,761,763,773,863,865,873,876,918,
  920,922,924,926,928,930,975,981,983,987); no bound change.
- R2-5: old Data regions 16..40975 (banks 0-4 + bank 5 $A000 page) and 43024..49167 replaced by 1 KiB
  pages starting at 16 + 1024*k. New map labels (all new; none exist in commentary/annotations.txt):
  bank 0 NtPageRunPlays0-7; bank 1 NtPageRunPlays8, NtPagePassPlays0-6; bank 2 NtPageOptionPlays0-7;
  bank 3 NtPageOptionPlays8-9, NtPageDefense0-2, NtPageReserveQb, NtPageOptions, NtPageHalftime;
  bank 4 NtPageCredits, NtPageCreditsReveal, NtPageOffenseRookie, NtPageDefenseRookie,
  NtPageOffenseAdvanced, NtPageDefenseAdvanced, NtPageUpgradeOffer, NtPagePeriodEnd;
  bank 5 NtPageDefenseGoalLine ($A000), NtPageTitle, NtPageField0, NtPageField1, NtPageClockSpeed ($B400),
  NtPageTeamSelectA, NtPageTeamSelectB.
  Commentary reconciliation: dnotes at 16/8208/16400/24592/32784/40976/43024 still anchor region starts,
  but "Individual screens are not split out" (dnote 16) is now false; dnote 40976 calls $A000 the
  "ROOKIE defense page" (consumer is SelectDefenseGoalLine) and dnote 43024 calls $B400 "team select"
  (consumer ChooseClockSpeed, shows ShowTeamSelectScreen) - reconcile wording. Labels are consumer-
  routine names; run/pass/option play-book kinds stay as tentative as the routine names are.
  No other map label added/renamed; existing IRQ label unchanged.

## Unresolved / next
- 8839 B Static code (743 B unreferenced islands, rest statically connected); observing more changes
  provenance only (TK-002 trace speed).
- Consumers of ScreenBaseAddrs/ScreenAttrAddrs and bank 5 $A749-$A7FF (generic data, none in code).
- Whether the sfx effect containing handler $92FB is ever started (natural reachability only).
Toolkit: no new issues (TK-001..TK-003, analysis/toolkit-issues.md). No server left running; scratch removed.
