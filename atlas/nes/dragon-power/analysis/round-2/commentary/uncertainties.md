# Commentary uncertainties

All interpretations are static. Mapper 66 runtime remains unsupported (NES-001); no observed fetches or natural gameplay routes are asserted.

The banked return convention is established mechanically: saved selector below the JSR address, trampoline adds one to the popped address and switches bank before the indirect jump. This does not establish every table selector or every callee's return behavior.

Concrete redirect work remains in the disassembly round-001 handoff: bank-one selector $0A (caller $8C8E), bank-three selector 4 and the record consumer (caller $98FF), and NMI selector 5/table bounds ($802D onward). Consumer aliases in source do not classify these unknown table extents. Ranges and independent structural questions remain as recorded there; commentary introduced no classifications.

Startup clears many RAM locations whose game meaning is unresolved. Names cover established pointer, selector, palette, scroll, DMA and transient-array roles; unrelated bytes retain numeric addresses. The warm-start comparison uses the first four mapper selector bytes as a signature; the original meaning of retained seeded fields is unknown.

Transient object state $0A writes $FF to the offset-selected flag byte; other active states clear its high bit. The game object type and complete record layout remain unknown. Palette staging holds one universal entry and eight three-color groups. CHR is NES 2bpp pattern storage; tile identities and runtime selection remain unknown.

Generic uniform data keeps the earlier bounded boundary/reference review, without claiming fill purpose or original object layout. Every unknown physical interval has a local raw-preservation note. Unknown classification totals 128176 bytes; readable preservation is not structural completion.
