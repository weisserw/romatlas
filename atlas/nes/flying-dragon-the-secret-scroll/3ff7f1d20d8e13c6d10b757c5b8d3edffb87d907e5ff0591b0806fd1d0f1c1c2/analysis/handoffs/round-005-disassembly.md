# Round005 disassembly handoff

**One substantial disassembly pass complete. Full current-source commentary next; ROM classification and final editorial acceptance remain incomplete.**

ROM classification: 96.14% (126026 / 131088 bytes classified; 5062 bytes unknown).

35634 Code + 90392 Data. Gain 3237 = 1954 Code + 1283 Data, in 102 Static annotations. All prior regions unchanged. Fresh checkpoint **round-005-disassembly**, [verification](../round-005-disassembly-verification.json), byte_identical=true. Map/state SHA256 **bea9f662d7ab62090f968386bef1eafe203c27e7c274c5f3c63e8534f9d20a03**. ROM unchanged: **3ff7f1d20d8e13c6d10b757c5b8d3edffb87d907e5ff0591b0806fd1d0f1c1c2**. [Counts/per-bank](../round-005/classification-report.json), [exact 5062-byte residual](../round-005/unknown-complement.json), [ledger](../round-005/unknown-ledger.json).

[Independent review](../round-005/independent-review.md), [fresh 895 new / 16568 existing instruction audit](../round-005/instruction-audit.json), [fresh primary](../round-005/independent-primary.json), [additional primary](../round-005/additional-primary.json). Reviewed role/stack/bank contracts and all 1284 proposed Data bytes plus 72 bounded windows. No overlap, direct-control, operand or endpoint conflicts.

Material correction: proposed 13FD7+20 contains B4 then 19 FF. Accept **13FD8+19**; leave 13FD7 B4 Unknown; exclude following 13FEB A5. Redirect's purported homogeneous 13FD7 correction was wrong; its preserved history is superseded by immutable bytes. AF59 actual 17999 words **B98F/B511/B9EB** confirmed. Supported GraphNode=PhaseComparisonCounter=0, GraphState=0, BE=0, BF=6 and valid stack yield finite B98F helpers and C030 bank restoration, so 1AF69 RTS accepted without a universal wrapper return or natural caller claim. B9C9 clears eight bytes **63..6A** (base60 with initialX3), then B98F writes GraphState; do not describe that workspace as60..67.

Commentary scope: all 1954 new Code / 1283 new Data and affected dependencies. StoryState entries 808E/80CD/823B; 84B9/84EE text suffixes; 8626 mask; 866E palette; 86C5/86D9 tile helpers; 8D30 graph with actual 5/19/10-way inline tables, finite PPU/OAM helpers and fixed F790; bank6 phase/reset 8532/8543/85AF/AEA6, AF90 two-byte LDA0, AFDD/AFEB, AFC0/AFCE/8576; E107 six-pointer PPU selection; 0360 record pair192CC/19469. Second clock field compares/stores **without increment**. Preserve CE5E/CEC5/CF4F/AF8F mixed seams. Generic Data has bounded inspection without codec, ownership, generator or global-domain claims.

Prior complete source remains unchanged at commentary/source/game.asm, SHA256 **1d7595c4b062da99c9c6c44c1b00124e785ab3ddb74f6ae7ab1e77c90f891eab**, with immutable verification analysis/round-004-commentary-verification.json. New map requires full current-source commentary; final editorial audit pending.

No supported ordinary connected continuation was omitted: fresh direct-target closure resolves all new direct targets to existing/new starts. Residual BC40 calls9076/tails8A03 inside accepted operands; BCB5 anomalous ADC(E8),Y; 94C1 selected-service/overlap; 9B0E operand-based lookup; 941A custom stack; bank5 opcode4/E220; other DE88 selected headers and mixed signatures retain actual localized barriers. Revisit reasoning in redirect; this is not terminal exhaustion.

Broad gameplay history retains artificial stages7/13 and both terminal visits; stage3/17 alternatives were partial with no visible player. New phase fields do not establish a distinct player initializer, so no unchanged replay or arbitrary RAM brute force. Existing scenarios/gameplay evidence preserved; no new fetches or reachability claims.

No toolkit issues found: 0 confirmed bugs, 0 suspected bugs, 0 grounded missing features; no blocker. [Persistent report](../toolkit-issues.md). Configured binary unchanged. No toolkit/ROM/source edits, publishing, archive, deletion or cleanup. No owned active runs; all state/source/assets/traces local. Disk free25GiB.
