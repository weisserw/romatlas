# Round 1 semantic limits

Current-source mechanical commentary covers every classified fragment. Names describe the established operation; they do not recover original names or establish natural reachability. In 718 continuation fragments, the exact game-level purpose remains unresolved and is stated beside the code. Their inputs, writes, pointer use, calls and branch outcomes are explained locally. Short returns retain the caller-defined result meaning. Ninety-four larger behavior units have specific algorithm comments. This is current-source readability coverage, not final editorial/archive acceptance.

- Lower-bank map/record formats remain incomplete. `FindVillageMapRecord`, `LookupVillageMapCell`, `ProbeCastleStrip` and `ScanCastleStripRecords` expose the consumers without claiming unsupported table extents. Follow R1-001 from analysis/leads.json; correlate the three-byte record scanner and the ordered strip scanner against physical backing in their entry bank views.
- Natural Mina/ending and transformation progression remain unresolved. `HandleStatusSceneExit` explains the supported round/timeout decisions; threshold counters and room flags do not identify the natural selector contract. Follow R1-002 using the existing actual-start snapshot and recorded scenarios rather than repeating failed movement recipes.
- Fixed-bank object/scene dispatch has unresolved consumers and residual regions (R1-003). `CallDispatchPointer`, the descriptor readers and the object event/collision helpers establish useful mechanics. A numeric target in a pointer table still does not prove code or a complete table extent.
- `Ram_*` bytes and `PrgRead_*` addresses have stable identities but unresolved semantics. Scratch storage is shared; pointer-like use does not justify a single global variable type. `ObjectLookupScratch` is intentionally neutral because its bytes are reused.
- Object axis names are neutral. Field offsets describe record mechanics; a source-level position field does not by itself establish screen orientation, fixed-point units or a complete object schema. Scene zero retains an unresolved name. Button masks follow the local serial assembly, not external guide prose.
- The generic non-code interiors reuse analysis/round1/uniform-reference-review.json. Their uniform bytes and trimmed boundaries are supported; fill purpose and original generator are not. CHR is NES pattern-plane storage; no individual asset layout or CHR bank selection semantics are claimed.
- All 264 unknown physical intervals remain verbatim with boundary/role notes. No commentary edit changes the classification, boundaries or phase-1 reachability claims.

Use source/game.asm and source/symbols.inc as the editable local source. reading-after.asm is refreshed from them. review.json anchors every physical interval and the 94 meaningful units. The annotated source/assets must remain local.

## Round 2 current-source interpretation limits

Map scene and record structures are now explained in source: physical $002E0B..$003279 (fragmented accepted code), $003A5A..$003DF5 (records/split pointers), and graphics $01B037..$01B45F (eight 131-byte panel images). Category IDs and record identifiers retain mechanical names; source flags $0768..$076A are category, auxiliary selector and interaction flags, with shared use by village/fixed-bank handlers. Individual category meanings and natural selection of every encoded record are unresolved. No linear decoding into gaps is implied.

Castle transformation code at accepted fragments in $008281..$008FD7 now explains signed velocity acceleration, drag, strip membership and scaled object fields. $D0/$D1 are named transformation X/Y velocity; scratch and reused pointers retain neutral names. The independent helper $01D867..$01D8A3 transfers source fields 1..6 into active-object fields 3..8 after lookup. These mechanics do not prove that every artificially visited transformation state is naturally reachable.

Village grid and metacells: $00ED56..$00F196 contains 32 row pointers and a 32x32 grid. $01F5A4..$01F9A6 contains exactly 54 pointers and 54 seventeen-byte records. The six-bit selector mask alone cannot establish ten extra records; byte-zero value 4 and the high grid-cell flags remain unresolved. Use the already retained table-evidence and data-review results rather than treating these semantic questions as absent structural proof.

Castle strips at $0162F0..$017FA1 have HIGH-before-LOW split pointers and conditional three-byte lists. A negative-flag record with bound $FF does not end a list; source now explains the distinction. Exact property meanings remain partial. Constant tails close independently bounded structures at $003DF5, $017FA1 and $01B45F through bank endpoints, without claiming the original generator's fill purpose.

Status paths now explain message setup, decimal score rendering and special-result bounds at accepted fragments in $010010..$010616; meanings of some message IDs and auxiliary counters remain unresolved. Seven fixed-bank interaction pointers are explained at $01C763..$01C771. Handler entry banks remain per physical fragment; mapper selector 5 is not an effective bank index.

Redirect can inspect concrete remaining mixed-bank indirect selectors using the round2 unknown complement and accepted-code-contexts. This pass raises no new ready structural proposal and does not repeat prior artificial scene/ending captures. Existing analysis/leads.json and redirect/attempt-001 retain the substantive leads/history. All current readability ranges are complete; final editorial acceptance and the remaining 93,974 unknown bytes are separate gates.


## Round3 local contracts and remaining meanings

All 233 additions are explained in source and physical-range review units; no classified readability range remains pending. Classification is separate: 35,481 bytes across 234 current unknown spans retain explicit boundary notes.

Map categories, marker icons and some record fields remain unnamed. The four-byte rows, grid, paired coordinates and eight-way dispatch have established consumer formats; no natural category-domain claim follows. MapSearchRadius replaces the earlier misleading RoundSelector name because the shared clipper uses it as an X/Y search radius.

Castle and village actor motion families have state/direction contracts, event/timer behavior and object field effects explained; individual enemy/animation identities, several packed metadata flags and auxiliary counters remain uncertain. Null direction slots are not code. Wrong-table-origin actor graphs remain excluded.

Physical $A40E..$A410 remains code and also supplies fifth collision pointer $A460; this shared encoding does not justify overlapping Data. Fixed-bank graph views with null lower slots establish instruction fetch only. Banked data helpers require the caller's local mapper-selection/header contract: SearchBankedCastleRecord reads after C537's bank selection and restores selector 2, while tile variant setup selects GraphicsPrgSelector and restores the saved bank.

Image containers have pointer/header/size/attribute structure explained; sprite geometry has six-byte headers and tile/attribute pairs. Names of individual graphics, animation records, object flags and generic noncode boundary purpose remain unresolved. Endpoints come from independently checked formats/adjacent origins, not raw emission or a presumed original generator.

Redirect should inspect remaining mixed bytes against exact round3 unknown-complement and local bank/entry/consumer contracts, reusing existing gameplay and rejected-origin evidence. No new classification proposal is asserted here. This is an ordinary phase handoff, not terminal exhaustion or editorial acceptance.


## Round4 additions

Status pointer/text container bounds are established, but the complete natural MessageSelector domain is not. Text $0A carries explicit coordinates; $0D advances two rows and restores the initial column. Interior alternate flag-chain entries depend on initialized thirteen-byte template scratch and bounded scene state; supported static entry contracts do not prove real callers. C9D5 restores the caller bank. Audio pools have consumer-anchored local roles without a complete global song/effect schema. Fixed stream fetch views with null lower slots do not establish asset-access banks. Village list searches overlap the apparent 32-word pointer boundary; no 33-word extent is claimed. Generic metadata remains noncode with exact subfield meanings unresolved. See analysis/round4/disassembly/review.md and analysis/round4/commentary/data-readings.json for bounded inspection.


## Round5 reviewed limits

All 144 additions have source explanations after reading the independent boundary/data reviews and every new instruction fragment. New generic storage retains the consumer/record constraints actually established, without asserting complete selector domains, exact object identities or original generation schemas. Village A37D/A37E is an interleaved little-endian word table selecting seven-byte transform records, not split low/high lanes. The unchanged shared A40E..A410 Code, text $0A coordinate/$0D newline semantics, initialized-scratch constructor contracts and C9D5 bank restoration remain preserved.

At physical 60150..60380 (effective banks 6/7, CPU AAE6..ABCB), a successful room spawn probe reaches AB1B with both nested counters on the stack, then pops both before coordinate normalization. Exhausting all sixteen probes consumes those counters earlier and appears to reach the same two pops. The successful-probe or extra caller-stack precondition is unresolved; source states the exact behavior without claiming an always-balanced exhaustive path. This does not weaken the established code boundary or create a natural reachability claim.

At physical 60671..60758 (effective banks 6/7, CPU ACEF..AD46), the direction helper computes a negative vertical magnitude in A but reloads the horizontal difference before its comparisons against the stored vertical difference. The byte arithmetic and returned direction IDs are explained; the intended negative-vertical geometric rule is unresolved. No arithmetic correction or semantic identity was invented.

Tile animation stepping at physical 122184..122326 explains stop ($02), bounce ($04), reverse ($20) and terminal ($40) control masks, and distinguishes fixed instruction fetch from caller-dependent lower-bank stream reads. Fixed-bank null lower views alone prove no lower-bank asset mapping. All 115 current unknown spans retain raw bytes and exact boundary notes; there are no pending readability ranges. Final editorial/archive audit remains pending.


## Round6 current-source scope and limits

The present inventory supersedes the historical Round5 count: nine spans totaling 29 bytes remain unknown, with exact source boundary notes. All 1537 classified regions have current readable source; there are no deferred naming/comment ranges. The preceding historical records remain preserved.

Castle actor/contact handlers explain action-bit consumption, direction, signed motion, phase stepping and boundary reactions without inventing actor identities. Their finite initialized-slot and selector contracts establish static mechanics, not natural invocation of every state. Village scrolling uses its supported counter/window contract; full natural lookup domains and generic auxiliary schemas remain unresolved. Scene streams have interpreter-defined command lengths and separately checked callbacks/exits; their complete presentation meaning remains unresolved.

The old physical 125796..126226 data claim is localized to 125796..126216. The final ten bytes are InitializeSceneCommandStream: save X/Y and set delay one, rather than clear it. C842/C86F restore their saved banks, C8D8 explicitly restores bank two, and lower null views establish instruction fetch only. D8CE requires an existing object ID: missing-ID reaches RTS with two argument bytes stacked. The CBCA metric computes max plus half-min rounded upward to its high-byte result, not Euclidean distance. The D893 palette copy needs A in 0..15 and a valid writable sixteen-byte destination.

Focused constructor review corrected four inherited success-only pointer comments: physical 50121, 83125, 83272 and 109663 all copy $5A/$5B on either allocator result because their branch targets the copy path itself. The code and allocator bank-restoration contract are unchanged. Forty-seven inherited data-source note gaps were filled from preserved reviewed descriptions; no schema was invented. Shared A40E..A410 remains Code with its numeric dual use, and conditional constructor entries retain their initialized-scratch preconditions.

Round7: the three accepted static no-op callbacks do not establish observed execution or natural selection. Village consumers explicitly bypass state zero; collision selector four remains a natural-domain uncertainty. The six remaining unknown spans retain their existing local boundary notes.

Round8: the sound-four prefix needs the accepted actor continuation's initialized strip/object scratch and return-stack contract; its natural caller remains unresolved. The closed store-X/self-loop has no established diagnostic meaning or natural entry. Four unknown spans retain their boundary notes: AAF9+1, 1002B+3, 14018+8, 1C84F+3.
