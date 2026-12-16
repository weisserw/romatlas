# Round 1 redirect handoff — combined ready batch

Accepted checkpoint remains pass-001: 331727 / 524304 bytes classified (63.27%), 192577 unknown, zero observed execution bytes. ROM, map/state, commented source and configured binary are unchanged. Redirect proposes 33396 novel bytes (6298 Code, 27098 Data); nothing was annotated in this phase.

Ready leads in [leads.json](leads.json):

- R001: 4695 bytes; bank 30 reset entry, bytecode interpreter and dispatch, native arithmetic, compiler ABI and bounded mixed VM/native continuations.
- R002: 22594 bytes; bank 27 audio engine, 57 length-linked music records and 64 instrument records, with independent endpoints and consumer contracts.
- R003: 4888 bytes; 336 reviewed readable text fragments and the BIOS/title footer. Printable waveform/graphics accidents were rejected.
- R004: 1219 bytes; BIOS services, transfer/callback request producers and explicit stack continuations. General lower-slot banks remain unresolved.

[Contracts and limits](redirect/redirect-001/contracts.md), [findings](redirect/redirect-001/findings.md), [exact manifest](redirect/redirect-001/proposal-manifest.json), [unchanged unknown ledger](redirect/redirect-001/unknown-ledger.json), [identity](redirect/redirect-001/identity.json). Each lead includes physical ranges and a bounded independent verification recipe. Saved graphs retain instruction boundaries, bank contexts, inline barriers and stack returns. Reuse these artifacts; no unchanged runtime replay is needed.

The corrected bank premise uses [documented MMC5 reset mode 3](https://www.nesdev.org/wiki/MMC5) with existing reset registers to establish [31,31,30,31]; audio selections establish [27,28,29,31]. The mapper 5 runtime barrier does not reject static contracts. Native pointer storage at EA0E..EA6C deliberately excludes selector 0, which aliases JMP operand bytes EA0C/EA0D. Pointer-prefix proposals do not assert complete natural selector domains. Synthetic return targets exclude adjacent NOPs. All proposals are Static; none claim observed execution or natural reachability.

Every promising initial avenue received connected investigation: reset through the interpreter and bounded rooted program; audio through request producers, music and instruments; services through transfer producers and callback setup; independent text patterns through a reviewed non-code batch. Actual unresolved prerequisites are localized in contracts.md and the ledger:

- Banked calls may enter RAM at $6000; an immutable upload source and further bank contracts remain missing.
- The callback setter mechanism is resolved, but its caller-supplied argument domain is absent from the rooted VM graph.
- Other bank programs lack supported entry/bank contracts. Supported text fragments were split out instead of rejecting entire banks.
- Remaining fixed-bank NOP/trap/inline gaps and audio edge fragments lack discriminating roles or exact additional bounds.

These are localized deferrals, not terminal exhaustion. Next disassembly should independently review the combined batch, annotate accepted intervals, validate and checkpoint; full current-source commentary and redirect follow.

[Toolkit report](toolkit-issues.md) unchanged: zero confirmed bugs, zero suspected bugs, one missing feature (MMC5 execution). Existing primary emulator.start rejection was reused. RAM patches, snapshots, gameplay and ending visits remain unavailable through the configured debugger; gameplay is not exhausted. Disk: 24 GiB free; reusable scratch 28 KiB; research about 7 MiB. No deletion, publication or toolkit edits. This productive handoff does not require a terminal rejection review.
