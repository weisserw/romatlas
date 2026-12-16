# Commentary uncertainties — round001

Current-source explanations cover established mechanics; these questions remain research, not skipped editorial work.

- Object descriptor, collision and animation callbacks: bank7 uses dimensions at descriptor offsets$0C/$0D, a collision-list pointer at6, a callback at$10 and six-byte collision records. The complete handler domain and individual object/attack identities are unresolved. Indirect dispatch boundaries remain explicit; pointers do not classify targets.
- RAM execution origin: bank10's screen helper supplies PPU source$18B7 to fixed-bank `ReadPpuBlockToRam`, then jumps to RAM$0300. The helper selects CHR banks and copies exactly$300 PPU bytes to RAM$0300..$05FF, with dummy reads and source/destination carry handling. This is a concrete transfer contract, but an immutable CHR-ROM backing identity and the exact uploaded instruction extent still need proof. CPU address$0300 alone is not a ROM origin.
- Password UI remains an open contract. Classified PPU queue/readback helpers are now readable, but the14-cell representation and validation are not identified. Review bank10$9000 and the saved clean password snapshot with bounded filtered writes/PPU consumers; no speculative patch is justified by the helper names.
- `TestProgressionBit` splits an index into byte/mask and reads progression bytes at$077E. Map neighbor selection and markers use this predicate. Exact stage/unlock numbering is tentative, and write/initialization consumers are still needed before a safe progression shortcut.
- Player motion, attacks, terrain and camera mechanics have coherent static descriptions. Numeric movement states, terrain categories and several item/character statistic fields still lack exact game names; source uses those established mechanics and ordinary tentative prose. Shared scratch aliases describe consumer-local roles and may change meaning between calls.
- Audio uses PPU/CHR-backed stream refill buffers, commands, durations and channel-pair state. Song/effect identities and unclassified command continuations remain unresolved.
- The54 uniform non-code runs retain the prior boundary/adjacent-format/reference inspection. They are not asserted to be padding or complete tables. CHR storage is NES pattern graphics; scene/tile identity is unresolved. All180 raw PRG intervals remain structurally unknown with exact boundary notes.

No structural map changes were made during commentary. Full classification, natural gameplay coverage, current-source readability and final editorial/archive acceptance remain separate.
