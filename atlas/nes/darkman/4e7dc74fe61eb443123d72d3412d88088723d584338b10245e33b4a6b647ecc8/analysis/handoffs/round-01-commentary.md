# Round 1 - commentary handoff

## Scope covered
Prepared with `python3 /root/romatlas/scripts/commentary.py prepare .` (fresh; byte-identical
baseline, 1079 regions) from checkpoint pass-001 (maps/pass-001.json, map_sha256 0542e7bc...).
All classified source was brought to the naming/comment standard in one pass:
- Fixed bank 7: core services, NMI VRAM request system, HUD (bars, clock, sprite HUD, balance
  meter), section map engine (columns/rows, attributes, animated tiles, map events), sprite
  layout drawers, collision probes, far-call/sound trampolines, demo playback, main loop,
  stage sequencer, NMI/IRQ, reset/MMC1 stub (+ copies in banks 0-6).
- Bank 0 front end (intro, title menu, story, briefing, hi-score/name entry, game over).
- Bank 1 platform engine and player (control schemes, 16 player states, shots, section loop).
- Bank 2 photo minigame; bank 3 helicopter rope stage; bank 4 object system (53 types, init/
  update tables, per-phase state tables, collision boxes); bank 5 (stub only); bank 6 sound
  driver structure.
- RAM: all 753 referenced addresses symbolic; object table documented as 10-slot arrays.
- Every data region has a role/evidence note; every unknown gap a boundary note.

## Readability / scope assessment
Complete for current classified source at the routine/data-structure level:
471/471 routines descriptively named (0 fallback names), 335 with own block comments and
136 covered by group comments; 1707 branch targets labelled (~100 generic @skip remain);
0 numeric RAM operands; 120 ROM data refs keep generic Tbl_/Loc_ names (role unresolved).
Depth is uneven: fighting-enemy phases (bank 4), rope physics (bank 3) and sound-driver
internals (bank 6) are summarised per routine/phase rather than per branch. No classified
range was left unreviewed. Remaining unreviewed ranges: none.

## Verification / artifacts
- `commentary.py verify .` -> ok=true, byte_identical=true, source sha256 7a532813e50c6e4b...
  (commentary/verification-round01.json).
- Authoritative source: commentary/source/game.asm (rendered by tools/cm.py from
  commentary/before/game.asm + commentary/annotations/*.txt; re-render after annotation edits).
- Reading copy (refreshed): commentary/reading-after.asm. Frozen baseline: commentary/reading-before.asm.
- Inventory: commentary/review.json (1079 entries reviewed, 917 units; editorial_audit pending).
- Notes: commentary/progress.md, commentary/uncertainties.md. Tools: tools/cm.py, tools/cm_review.py.

## Examples
- `FlushVramRequests` ($C353): documents all NMI upload request types; RAM buffers named
  (VramColA..D, VramBlock8, VramStrip, HealthBar/TimerBar, VramRead A/B).
- `DrawObject` ($DDFF) + `SpriteFormatTable` (.lobytes/.hibytes) + 8 layout drawers.
- `ObjUpdateTable`/`ObjInitTable` rendered as `.addr ObjUpdate_TypeNN` lists; fighting enemy
  design documented once (hit points, stagger, knock-out, phase tables).
- `PlayGame`/`StageTable`/`UpdatePlayerAfterStage`: stage types 0/1/2 and life/continue flow.
- NMI soft reset: holding Select+Start+Left on pad 2 calls SoftReset.

## Unresolved meanings
See commentary/uncertainties.md: object type identities (bosses probably 49-52), control
scheme per section, TimerSet vs mask time, HudMode 0, map event visuals, several flag consumers,
sound-driver per-channel arrays and order-list commands >= $F5, rope physics variables,
two fixed-bank reads of the switched bank ($B279/$B2B9) and `jsr $8000` bank context.

## Structural questions for redirect (evidence-policy: consumer-anchored claims)
Q1. 54 phase-1 unknown chunks (843 bytes) are read by identified code through indexed or
absolute loads. Each has a concrete consumer and often a bounded index domain (e.g. loop
counts, SectionIndex range 0-15, slot 1-8), which may justify data classification (generic
or specific tables) with exact bounds. Bounded check: for each, confirm the consumer's index
range covers the chunk and that no code path executes it. List (physical range, bank, CPU,
referenced addresses, consumer instructions):
    0x0033D-0x00344 (7 B) bank0 cpu $832D  refs $832D  from $8225,$82DB,$82F9
    0x00D88-0x00DAA (34 B) bank0 cpu $8D78  refs $8D78,$8D84,$8D90,$8D91  from $8D39,$8D3E,$8D4A,$8D4F
    0x01026-0x0102B (5 B) bank0 cpu $9016  refs $9016  from $8FAD
    0x011E2-0x01240 (94 B) bank0 cpu $91D2  refs $91D8,$9204  from $90B4,$90D6,$90F5,$9100
    0x013D1-0x013E1 (16 B) bank0 cpu $93C1  refs $93C1  from $93AB
    0x0406D-0x0407D (16 B) bank1 cpu $805D  refs $805D  from $8056
    0x04CFF-0x04D03 (4 B) bank1 cpu $8CEF  refs $8CEF  from $8CD3
    0x04DB1-0x04DBA (9 B) bank1 cpu $8DA1  refs $8DA1,$8DA5  from $8D7B,$8DD5
    0x04F68-0x04F6C (4 B) bank1 cpu $8F58  refs $8F58  from $8F51
    0x06F31-0x06F32 (1 B) bank1 cpu $AF21  refs $AF21  from $ADFE
    0x06F41-0x06F43 (2 B) bank1 cpu $AF31  refs $AF31  from $AE7A
    0x081BF-0x081CF (16 B) bank2 cpu $81AF  refs $81AF  from $81A8
    0x083C8-0x083DC (20 B) bank2 cpu $83B8  refs $83B8,$83B9  from $8388,$838E,$8397,$839D
    0x08473-0x08482 (15 B) bank2 cpu $8463  refs $8463,$8468,$846D  from $8450,$8456,$845C
    0x0852F-0x08543 (20 B) bank2 cpu $851F  refs $851F,$8520  from $8505,$850A
    0x085B7-0x085D9 (34 B) bank2 cpu $85A7  refs $85A7,$85A8  from $858D,$8592
    0x08B90-0x08B96 (6 B) bank2 cpu $8B80  refs $8B80,$8B83  from $8B25,$8B66
    0x08C01-0x08C07 (6 B) bank2 cpu $8BF1  refs $8BF1,$8BF4  from $8B92,$8BD7
    0x08C36-0x08C3E (8 B) bank2 cpu $8C26  refs $8C26  from $8C14
    0x08C60-0x08C68 (8 B) bank2 cpu $8C50  refs $8C50  from $8C3E
    0x08EDF-0x08EFB (28 B) bank2 cpu $8ECF  refs $8ECF  from $8EBD
    0x093A3-0x093B3 (16 B) bank2 cpu $9393  refs $9393,$939B  from $935A,$9388
    0x0C281-0x0C28D (12 B) bank3 cpu $8271  refs $8271,$8272,$8275,$8276,$8279,$827A  from $824F,$8254,$8259,$825E
    0x0C3D5-0x0C3D9 (4 B) bank3 cpu $83C5  refs $83C5  from $836C
    0x0CDBA-0x0CDED (51 B) bank3 cpu $8DAA  refs $8DAA,$8DAB,$8DC8  from $89C6,$89D3,$89DA,$8D49
    0x109F6-0x109F8 (2 B) bank4 cpu $89E6  refs $89E6  from $89DF
    0x10F26-0x10F2A (4 B) bank4 cpu $8F16  refs $8F16  from $8F0B
    0x110FD-0x11109 (12 B) bank4 cpu $90ED  refs $90ED,$90F3  from $90BA,$90C8
    0x1115B-0x1116F (20 B) bank4 cpu $914B  refs $914B,$914C  from $912E,$9135
    0x11420-0x11430 (16 B) bank4 cpu $9410  refs $9410,$9411  from $938B,$9392
    0x114D0-0x114D4 (4 B) bank4 cpu $94C0  refs $94C0  from $9455
    0x11618-0x11620 (8 B) bank4 cpu $9608  refs $9608,$960C  from $959A,$95A8
    0x116AB-0x116BB (16 B) bank4 cpu $969B  refs $969B,$96A3  from $961F,$9625
    0x11879-0x1188B (18 B) bank4 cpu $9869  refs $9869,$9872  from $983B,$9841
    0x11A82-0x11A84 (2 B) bank4 cpu $9A72  refs $9A72  from $9A3D
    0x11BFD-0x11BFF (2 B) bank4 cpu $9BED  refs $9BED  from $9B13
    0x11C2E-0x11C3B (13 B) bank4 cpu $9C1E  refs $9C1F,$9C29  from $9B54,$9BC8
    0x12475-0x12479 (4 B) bank4 cpu $A465  refs $A465  from $A40A
    0x135EA-0x135EE (4 B) bank4 cpu $B5DA  refs $B5DA  from $B57F
    0x13E17-0x13E18 (1 B) bank4 cpu $BE07  refs $BE07  from $BDD0
    0x13EAA-0x13EB2 (8 B) bank4 cpu $BE9A  refs $BE9A,$BE9E  from $BE78,$BE7E
    0x18F5F-0x18FE4 (133 B) bank6 cpu $8F4F  refs $8F7D,$8F7E  from $85AB,$85B0
    0x1CABD-0x1CAE4 (39 B) bank7 cpu $CAAD  refs $CAAD,$CAAE,$CACD,$CACE  from $C9D7,$C9DC,$CA10,$CA15
    0x1CC89-0x1CC91 (8 B) bank7 cpu $CC79  refs $CC79,$CC7D  from $CC5F,$CC65
    0x1CD7F-0x1CD89 (10 B) bank7 cpu $CD6F  refs $CD6F  from $CC8D,$D094
    0x1CE85-0x1CE8A (5 B) bank7 cpu $CE75  refs $CE75  from $CE4C
    0x1CEED-0x1CEEE (1 B) bank7 cpu $CEDD  refs $CEDD  from $CEA0
    0x1CF03-0x1CF0E (11 B) bank7 cpu $CEF3  refs $CEF3  from $CCE3
    0x1D0E3-0x1D0EB (8 B) bank7 cpu $D0D3  refs $D0D3,$D0D7  from $D0B9,$D0BF
    0x1D508-0x1D51D (21 B) bank7 cpu $D4F8  refs $D4FC,$D50C  from $D16F,$D1DD
    0x1D5BC-0x1D5CD (17 B) bank7 cpu $D5AC  refs $D5AC,$D5AD,$D5BC  from $A8F1,$A8F6,$A9F1,$A9F6
    0x1D8F3-0x1D8FB (8 B) bank7 cpu $D8E3  refs $D8E3  from $D8B7,$D8C6
    0x1F1CC-0x1F1D4 (8 B) bank7 cpu $F1BC  refs $F1BC,$F1BD  from $F198,$F19D
    0x1F2E0-0x1F2E4 (4 B) bank7 cpu $F2D0  refs $F2D0  from $F2F6
    total bytes in referenced unknown chunks 843
Q2. Bank 6 `ReadOrderList` command handlers: the 29 unknown bytes at $8430 (0x18440) follow
the $F0-$F4 handlers; the split tables $8747/$874D have entries for further commands. Decode
the table entries and test whether they point into $8430 (lead L001).
Q3. Bank 4 $B07E (61 bytes) after ProbeSwingSurroundings4 and bank 1 $8FBD (46 bytes) after the
player state handlers: look for jump-table or state-table references (none found statically).
Q4. Fixed-bank `jsr $8000` in InitSectionMap ($D200): callers are RunPlatformSection (bank 1)
and possibly bank 3; a trace of the caller bank would confirm the bank-1 InitPlayer entry.

## Deferred work
- Per-branch naming depth in bank 4 enemy phases, bank 3 rope physics, bank 6 driver.
- Specific labels for the 120 generic Tbl_/Loc_ data references.
- Final editorial audit (`commentary.py audit`) at final acceptance only.

## Toolkit findings
No toolkit issues found in this commentary pass (prepare/verify/read worked as documented);
analysis/toolkit-issues.md unchanged (NES-001..003 from disassembly remain).
