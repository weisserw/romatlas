# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 · pass-001 · current classified source reviewed

Read all 260 code spans (34,833 bytes) in compact instruction order and examined the evidence for all 30 data and image spans (141,240 bytes). Recorded 790 code units and 22 named structures. The eight other data spans have local fill notes. All 255 gaps (86,087 bytes) have boundary or uncertainty notes. The 545 original inventory entries remain in physical order. Whole-ROM classification is incomplete and editorial acceptance remains pending.

Added menu score weighting, display stream and RAM launch explanations, Mario movement, terrain and fifty-coin exit, block fit and line-clear handling, race projection, control and audio. Reviewed operand dictionaries by event and used mechanical labels for less certain fields. The local pass-specific notes, branches, names and Python helpers document the working process. They are tied to the frozen pass and write source and review files if rerun. Preserve subsequent manual edits independently.

Verification succeeded after integration and again after label and alias revisions. Final source SHA-256 9798c63554a2e1695a09eb080ea6a384ac57428316cfd2dbb70a7470ee9d448a. [Verification](verification.json) confirms exact rebuild of the workspace ROM. Refreshed [reading copy](reading-after.asm). Checked unit lengths cover each code span and definitions contain no digits. No deferred classified ranges. [Uncertainties](uncertainties.md) gives the redirect questions. No new toolkit issue. NES-01 and NES-02 remain in the [report](../analysis/toolkit-issues.md).
