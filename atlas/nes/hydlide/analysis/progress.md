# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 · disassembly active

Input is initialized workspace 40535404b1a1, no prior checkpoint or incoming leads.

### Pass 001, structural classification complete, editorial review pending

ROM classification: 100.00% (40976 / 40976 bytes classified; 0 bytes unknown).

Hydlide NROM, header 0/16/0, PRG0 6895/1297/0, PRG1 7567/625/0, PRG2 6954/1238/0, PRG3 396/7796/0, CHR 0/8192/0 (code/data/unknown). Total 21812 code and 19164 data. All 151 regions have structural evidence, Static provenance. No incoming leads. Verified vectors, seven handler tables, sound stubs, room and encounter stream extents and data gaps. Six retained trace samples cover 3128 PRG instruction starts spanning 6081 bytes, including artificial Dragon, Varalys and victory scenarios. No natural completion claim. [Evidence and open questions](investigation.md), [routes](scenarios.json), [game research](gameplay.md).

[Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) byte-identical. Internal map validated and saved, exported maps/current.json matches [checkpoint](../maps/pass-001.json). [Source](../generated/pass-001/game.asm) requires full commentary and independent structural review. No residual ranges, no pending lead IDs. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 1 · commentary active

Input pass-001, map 28f1250fe06e, 151 regions, no incoming leads. Classification percentage reported to user.

## Round 1 · commentary handoff

[Current-source review](../commentary/progress.md) complete on pass-001, physical [0,40976). All 151 scaffold entries and 472 source units reviewed. [Verification](../commentary/verification.json) byte-identical and reading copy refreshed. No remaining readability ranges. No map edits, new traces or audit. Final editorial acceptance pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

Redirect correction to check against scenarios.json and update in gameplay and investigation records. The earlier Varalys interpretation conflicts with the item writers and reward names. Fixed PRG [0,1,2,3], $CAE6 tests $60–62, the jewel, ring and ruby. $939D combines the fairy flags $64–66 for a separate gate. See [supporting paths](../commentary/uncertainties.md). Other semantic limits include unconfirmed pulse wrapper use and sprite variants. No new structural leads or unknown bytes.

Local editorial aids analysis/editorial.py, analysis/labels.txt and analysis/render_editorial.py describe the initial conversion. The maintained deliverable is commentary/source with review.json. Do not reapply the initial conversion over later edits.

## Round 1 · redirect active

Input pass-001 and verified commentary 7816845fff92, no open structural leads. Check treasure flags, review other uncertainties and independent structural evidence.

## Round 1 · redirect handoff

Pass-001 28f1250fe06e, verified source 7816845fff92. [Independent checks](redirect/r01-7816845fff92/findings.md) confirmed all seven tables, streams, isolated wrappers and exact partition. Corrected treasure attribution in gameplay, investigation and scenario notes by comparing writers, reward rows, placement and password tests. No new runtime experiments. Selector and natural route limits remain documented. No source fixes identified. [Leads](leads.json) added/updated/ready none, zero proposed or newly accepted bytes. 40976 classified, 0 unknown. No further actionable structural avenue. Separate final acceptance pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 1 · final acceptance active

Input pass-001, commentary 7816845fff92 and redirect r01-7816845fff92. No lead IDs pending.

## Round 1 · terminal handoff, whole ROM complete

ROM classification: 100.00% (40976 / 40976 bytes classified; 0 bytes unknown).

Final structural checkpoint [pass-001](pass-001-verification.json), 21812 code and 19164 non-code. Internal store and portable map both validated with the configured release binary. They match the checkpoint and frozen commentary inputs (SHA-256 prefix 28f1250fe06e). Baseline and checkpoint images compared byte for byte with unchanged input. Re-ran [redirect checks](redirect/r01-7816845fff92/findings.md). No [lead IDs](leads.json) consumed, produced or outstanding. Varalys placement checks jewel, ring and ruby. Retained traces cover 6081 code bytes, including artificial boss and ending routes. Natural completion remains unverified.

[Editorial acceptance](../commentary/editorial-audit.md) resolved movement and scrolling explanations and split the wave review. Independently checked that 473 reviewed units exactly cover the 151 regions and point to current source labels. [Audit](../commentary/audit.json) and [verification](../commentary/verification.json) passed on [source](../commentary/source/game.asm) 737dfc95a9c3 with byte-identical rebuild. [Reading copy](../commentary/reading-after.asm) matches current source. [Interpretation limits](../commentary/uncertainties.md) remain for some sprite variants and natural use of sound wrappers. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

Checked archive.py selection against both document trees. [Archive options](../archive-options.json) select the redirect findings in addition to the standard records. No disposable Markdown to omit. [US cartridge record](https://nescartdb.com/profile/view/2940/hydlide) matches both chip CRCs and identifies the 1989 release. The [manual](https://www.digitpress.com/library/manuals/nes/Hylide.pdf) and gameplay notes support the attack and defense description. No archive, cleanup or publication performed.
