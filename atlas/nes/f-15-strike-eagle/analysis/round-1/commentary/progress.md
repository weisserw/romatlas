# Commentary progress

## Round 1 commentary pass (2026-12-09, baseline pass-001)

Prepared with `commentary.py prepare` from maps/current.json (= pass-001,
map sha256 7e4beed1...588a), baseline verified byte-identical.

### Scope covered
All classified source in `source/game.asm` (849 code regions, 95 data regions,
32 CHR image regions):
- Every routine entry (398: JSR/JMP targets, jump-table and continuation targets,
  NMI handler pointers, vectors) has a descriptive name and a header comment.
  No `Sub_XXXX` placeholders remain.
- 1605 branch/jump targets have symbolic local labels (`@loop`, `@not_05`,
  `@clear_40`, `@return`, ...; derived from the controlling test).  All branch/JSR/JMP
  operands are symbolic.  Cross-bank calls are bound to a bank by the preceding
  bank selection, a unique code start at the target, a manual binding
  (MissionLoop, cut-scene players) or, for bank-18 calls into $A000-$BFFF, the
  screen-system bank 17; such operands carry a `; bank N` comment.
- 125 RAM variables, all PPU/APU/MMC3 registers and 16 ROM tables are named
  and used in operands; RAM whose role is unknown stays numeric.
- Block comments inside the large routines (FlightModel, UpdateEnemyAI,
  UpdateCombatObjects, FlightControls, ScreenNmi, MissionLoop) and automatic
  "Substep n." markers in the 84 ScreenSubstep dispatch chains of the menu code.
- Every data region has a boundary/role note: format where known (sound command
  table, score table, palettes, cockpit image, DMC sample block, PCM banks,
  screen data banks, enemy graphics banks 6/14), otherwise the consuming
  routines found by absolute-address search, or an explicit "no reader found".
- Phase-1 observed/static-only provenance is kept as one-line markers inside
  routines (`; -- static-only (not observed) from here; physical a..b --`).
- review.json: all 976 scaffold entries reviewed with summary and source line;
  399 routine units and 16 table units added.  editorial_audit left pending.

### Method
Source is generated from the frozen `before/game.asm` by
analysis/commentary-generator/gen.py plus the notes database
(notes_b30.py, notes_b31.py, notes_banked.py); review.py fills review.json.
Edits should go into the notes files and be regenerated (or the source edited by
hand afterwards, after which the generator must not be rerun).

### Verification
`commentary.py verify`: byte_identical = true (see verification.json).
Reading copy refreshed with `commentary.py read` (reading-after.asm).

### Depth
Fixed banks 30/31, bank 18 (front end) and bank 17 were read instruction by
instruction or block by block.  Banks 1, 3, 5, 16 and 7 were documented from
data-flow summaries plus targeted reading of the largest routines; their
smaller helpers have tentative names noted as such.  See uncertainties.md.


## Round 1 commentary, part 2
Scope: block-level commentary for the routines left header-only in part 1, record
field symbols and flight zero-page names, plus a quick scan of the remaining source.
- Bank 1: SpawnEnemy/PlaceEnemy (was InitEnemies), LaunchThreat (was
  UpdateEnemyThreats; falls through into ThreatCooldown, was GetAggression),
  UpdateThrottleMarker + UpdatePanelEvents + PanelEvent_* handlers + UpdateMapCursor
  (was UpdateWeaponDisplay/WeaponDisplay_*; handler table PanelEventHandlers $B3D5),
  UpdateHudValues, UpdateEnemyDelay (was CheckRunwayApproach).
- Bank 3 renderer $A000-$BF65 read and renamed (tile plotting into ViewTileBuf vs
  sprite emission, aspect selection, horizon slopes, gunsight/lock box, actor
  projection and nearest-first drawing).
- Bank 5 $A183-$A690: Cutscene_Rearm (not an NMI), CutsceneNmi_Upload1-4,
  CutsceneNmi_Attributes/Palettes/ShowFrame, EndScene_* (new entries $A27E, $A37A,
  $A396 from the NMI pointer immediates).
- Bank 17: ScreenState_DrawFrame, PasswordEntryStep/NameEntryStep (character grids),
  CheckReservedName (was StoreEnteredChar).
- Renamed for accuracy: FireGun/CheckGunHits/GunHitTest (were *Missile*), GunAmmo,
  DecoySelect, DropDecoy (was SelectWeapon).
- Symbols: OBJ_* field constants used in `ldy #` before (ObjPtr),Y; ObjSlot* and
  Actor* fields with `field+$10*n` aliases; ~90 more zero-page/work RAM names.
- Quick scan additions: VectorToAngle, UpdateTargetArrow, FlightNmi_Main,
  RunCutsceneScript block comments.
- Generator: gen.py gained ALIAS/CONST support; new notes file notes_p2.py.
Verification: `commentary.py verify` byte_identical = true; reading copy refreshed.
