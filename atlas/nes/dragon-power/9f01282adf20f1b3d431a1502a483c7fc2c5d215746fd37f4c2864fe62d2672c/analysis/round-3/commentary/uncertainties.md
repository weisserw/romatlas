# Commentary uncertainties

All interpretations are static. Mapper 66 runtime remains unavailable (NES-001 in analysis/toolkit-issues.md). No execution, naturally selected route or full compatibility claim follows. Physical PRG identity and CPU aliases remain separate; each page N has effective banks [4N,4N+1,4N+2,4N+3] until mapper writes.

Round2 resolves the earlier NMI table prefix, bank-one selector 0A and page-three four-byte sound record consumer. The NMI table has nine accepted words, actor handler/render tables have 31 words, and the ordinary stage table has 128 words. Table capacity does not prove a complete natural selector domain. Other dispatcher tables, pending calls and unclassified successors remain redirect questions under analysis/disassembly/round-002/REVIEW.md and analysis/redirect/round-001-static-continuations/FRONTIER.md.

Actor arrays have ten parallel slots. Types are active when negative and doubled for dispatch; vertical position wraps at F0 while horizontal position uses ordinary byte carry. Exact actor identities and scene meanings remain uncertain; descriptions state movement, timers, bounds and flag effects without inventing identities. Shared scratch bytes are reused across actors, rendering, stage records and audio.

Audio slots are twenty bytes, six total. The four-byte stream header precedes two-byte command slots, but FF ends with one byte. FD records a repeat index; finite Bn commands may fall through; BF repeats unconditionally. Page-three 92B2 can discard its return address and return from its caller when a higher-priority slot suppresses the channel. The continuation is supported only on the preserving branch. Exact sound identities and unaccepted record/stream domains remain unknown.

Stage handler words at page-two E9B4 stop at EAB4. The latter table feeds background coordinate/tile streams and must never become code roots. Background streams terminate tile runs with FF and whole objects with FF in coordinate position. PPU streams use two destination bytes, literal bytes, FB/count/value runs and FB00 termination. Generic bytes at physical 71023..71036 have palette-like values but no established palette schema.

The page-one FDAF..FEB8 repeated-byte initializer container has three consumer bases, with separate original table extents unresolved. Audio envelope data at page-three 93D1..942A has packed-nibble consumers, without complete subtable extents. The sprite container at B6FA..BAAA has 31 type words, shared state pointers and finite stride-four frames ending 80. The D2D2 cell has no established frame target; no target or type-31 entry was invented.

Controller serial mechanics and edge generation are established. Mode filters synthesize/retain particular bits; game meanings beyond mechanical direction/action roles remain tentative. Startup clears many unrelated RAM bytes whose meanings are unknown. Previously reviewed uniform data retains its bounded pattern/reference inspection without inventing original object layouts. CHR is NES 2bpp storage; individual tile identities and selection during gameplay remain unknown.

111679 bytes remain structurally Unknown, each retained locally with an explicit boundary note. Readability of that preservation does not establish classification. No remaining classified-source readability range is deferred.
