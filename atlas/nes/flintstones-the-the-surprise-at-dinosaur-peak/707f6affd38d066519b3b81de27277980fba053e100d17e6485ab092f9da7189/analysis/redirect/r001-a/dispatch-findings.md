# Dispatch structural contracts (proposals only)

Primary sources: maintained game.asm indirect consumers; *-reviewed-targets.json, *-new-decodes.json, and *-discovery.json preserve immutable decoder results. Ordinary handler caller view[12,13,14,15] comes from combined-contexts.json actual offset122282. Script helper explicitly pushes38→effective8/9; mapper4 128KiB masks physical bank indices low4bits, not raw register identity.

Player action: caller950F loads action intoY and bypasses zero. High base9A04 lies inside JMP operand; real high table starts9A05, low base9A0E overlaps preceding high table but real lows9A0F..9A19. Table20 bytes9A05..9A19 encodes indices1..10; initial extraction1..9 omitted last duplicateA7DA, no distinct handler omitted. Code at9A19 anchors end. Do not classify invalid index0 operand bytes as data. Candidate table base9E49 similarly aliases two JMP operand bytes; actual4 records9E4B..9E53, indices1..4 produced by selector9DFD; entry0 is not an actual table record. Handler9E53 anchors endpoint.

Effect: split6-entry tablesAFD1..AFD7 andAFD7..AFDD; no dummy prefix. Entries0/2 shareB021; handlers pass actorX and state arrays. Following extra bytesAFDD..B021 are not automatically part of this table.

Script commands:26 pairs8EF6..8F2A. Consumer dispatches byte>=E0; E0..F9 produce these aligned entries and coherent handlers with ScriptActorSlot/channel conventions, advancing streamY and carry boundary. FA..FF would read handler bytes; no intended command-domain claim for those values. Exact table end is independent first handler8F2A and complete adjacent pointer consistency. Motion table9389..9391 has4 pairs, first target9391 isRTS; other3 targets share Y actor/state mechanics. Wider masked mode domain is not a table-extent proof.

Ordinary actors: types02..5F. Low baseDFD0 and high baseE02E alias two previous bytes; real94 low bytesDFD2..E030 and94 high bytesE030..E08E. Every valid entry resolves coherent handler in12/13 or fixed14; zero/one belong separate player/effect dispatcher family. Several type ranges intentionally share805E/8E5F/8FDC/9258 handlers. Actual bank12 prefix before805E remains data/code boundary question, not an inferred routine at8000.

Extended actors:44 pairsF0A1..F0F9 before independently decoded helperF0F9. Types60..6B explicitly push38/effective8/9; types6C..8B inherit caller bank, observed12/13; typeFF aliases entry31 due8-bit ASL index wrap. First12 and remaining32 must not share one blind bank assumption.44-entry extent supported aligned complete pointer block and following coherent helper start, not proof every actor type selected. Type8C..FE behavior not inferred; there is no sweep.

Graph closure crosses proven RAM indexed writes; balanced-stack pure call contracts tracked separately. Detailed contract candidates/frontier will be reviewed before ready lead publication. Structural code proposals remainStatic; natural reachability not asserted.
