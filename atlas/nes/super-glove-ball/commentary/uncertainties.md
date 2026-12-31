# Round 1 interpretation limits

The commentary follows the verified physical partition and [pass evidence](../analysis/investigation.md). Static handler contracts do not establish natural play. Actor names describe movement, collision and initialization where exact on-screen identities remain uncertain. Hardware peripheral behavior, hidden input routes, later rooms, ending and score-entry routes were not independently exercised in this phase.

Three generic data ranges have useful local interpretations without a change of structural kind.

- [98320,98378) on simulation page six, physical banks [12,13,14,15]. Source lines 5978 and 15876 show two count-prefixed packets of 6 and 46 payload bytes and two little-endian pointers. The serial loop sends each count and its payload. The peripheral protocol and exact command effects remain uncertain.
- [108551,108558) in the same window. ContactAxis at line 9403 is indexed from one byte earlier by a nonzero three-bit contact mask. Nonzero entries select an axis. The following countdown preserves signs while clearing the two other magnitudes.
- [119447,119451) in fixed PRG. RoomNumberBases at line 14455 sits just before the update handler words. The panel formatter bypasses subtraction at level zero and uses a biased index otherwise.

Remaining limits include the intended use of the unreferenced symmetric ramp in fixed PRG, auxiliary room list meanings, exact subdivisions inside the music and graphics blocks, and hidden sequence entry three. The title compares three peripheral and three pad sequences. A seventh directory entry and a separate latch-setting routine do not establish another active route. The transfer crossing the logo sprite data and story code is a read of those bytes as graphics and leaves their primary roles intact. No unresolved structural boundary emerged from these checks.
