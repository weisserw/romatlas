# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 commentary (2026-12-10), baseline pass-001c

Baseline: prepared with `scripts/commentary.py prepare` from analysis/state.json and
maps/current.json (both equal to maps/pass-001c.json, sha256 8136d16b...). before/ and
reading-before.asm are frozen; baseline-verification.json is byte-identical.

### How the source is produced
- source/game.asm is built by commentary/tools/annotate.py (`build` or `review`) from the
  frozen before/game.asm, the frozen before/mapping.json and the curated notes in
  commentary/notes/*.txt (plus notes/HEADER.asm). All names and comments live in the notes,
  keyed by `bank:cpu` (physical offset = 16 + bank*$2000 + (cpu & $1FFF)), so a later map
  change can carry them by physical range. Do not hand-edit source/game.asm unless you also
  stop using the builder; rebuilding overwrites it.
- Instructions are never re-encoded: operands keep their a:/z: size prefixes and every build
  is checked with `scripts/commentary.py verify`.
- Automatic parts: branch/JMP labels inside a routine are cheap locals (@...) named from the
  branch condition (e.g. @PauseFlag_zero), @loop for backward targets, @join for merge
  points, @long_branch for JMP trampolines; RAM/hardware/mapper symbols with array offsets;
  STATE_*, BTN_*, PRG_BANK*, SND_* immediates where the consumer identifies them; data labels
  for classified counted tables; boundary notes for every unclassified range (with lead and
  consumer list).
- `annotate.py list <bank>` and `annotate.py summary <bank>` print compact reading aids.

### Scope covered
All 451 classified code regions (27,610 bytes, 417 global labels incl. data), all 159 data
regions, 32 CHR units and 172 unclassified ranges. Every routine entry has a descriptive name;
meaningful routines have block comments (purpose, inputs/outputs, state, banks); key branches in
the large race routines have named labels; 335 RAM symbols (arrays with sizes) and 45 constants.
review.json: all 814 scaffold entries status=reviewed with summaries and source locations; 321
routine units. editorial_audit stays pending (final acceptance only).

### Interpretations established or changed
- Game-state map (STATE_* constants), including race end transitions: RaceEndReason ($72) 1 ->
  state 14, 2-4 -> 22, practice -> 13, demo -> 6; qualifying lap -> 4, or 24 when slower than
  QualifyTime. The race ends on the sixth completed lap (UpdateScrollAndProgress, $FA94).
- $70 = ChampionshipMode (not "qualify flag"), $5F = RaceSession, $06D4 = Gear (1-3),
  $06BC = RevBand, $0367 = AutoTransmission, $0632/$0620/$0631 = trackside (pit-lane, tentative)
  sequence, $0500-$053F = roadside objects during the race (menus reuse it).
- $0518 is RestoreGameFlag only on the options screen (bank 6); the entry screens use it as
  the grid cursor X; bank-specific RAM names are used for these overlaps.

### Unresolved dependencies / deferred
- Screens 5, 9, 11, 17-20 named by number only; their build handlers are commented
  mechanically. Many frame handlers of those states lie in unclassified bytes.
- Sound-effect work variables $07A2-$07DF and several channel arrays keep address names.
- Pointer/word tables used by indirect jumps (NmiStateTable $C20F, NmiMenuHandlerTable $C4D9,
  bank-3 BgPatch tables $AD84/$AE54, SoundDriverCall vectors $810D/$8113) are unclassified;
  their entries are documented in comments only.

### Verification
`scripts/commentary.py verify`: ok, byte_identical true (commentary/verification.json).
Reading copy refreshed with `scripts/commentary.py read` (reading-after.asm).
