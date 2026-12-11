# Commentary uncertainties

Flight-bank descriptions cover physical 23..8193 with effective PRG banks [0,1,14,15]. Numeric CPU references outside reviewed source retain unresolved callee contracts; no mapper/return preservation is inferred. Sparse code fragments do not prove that the omitted intervals belong to the same complete routine.

The timed PPU split at CPU $8007 uses repeated dummy loads and calibrated loops. Sprite-zero status is visible mechanically; exact scanline timing and hardware compatibility are not established by the reading pass.

The bank0 object consumers use ten slots in arrays at CPU RAM $0541/$054B/$0555 and $06FD: X, Y, depth/status (negative means inactive) and dispatch type. These names describe local mechanics. Precise physical units, all type meanings, projectile identities, resource identities and collision outcomes remain uncertain where consumers are unclassified. Scratch variables remain address-qualified because their roles vary by caller.

The target selection at $9908 minimizes horizontal distance, while $983E moves an OAM marker with bounded per-axis steps. A lock-like countdown is a plausible interpretation; the exact firing eligibility/weapon contract remains incomplete. Generic resource counters retain mechanical names rather than invented ammunition identities.

Text pointer domain and mode-record trailing bytes are unresolved. Data/text comments distinguish known layout from natural gameplay reachability. Existing redirect questions R1-ASSETS, R1-PROGRESSION and R1-STATIC-CALLS remain in analysis/leads.json; no new classification proposal is made here.

## Scene-control continuation (batches 002–003)

Physical 8193..14755, effective banks [0,1,14,15]: the scene uses two signed fixed-point rates, progress/position pairs, eased configuration levels and a timed raster display. Configuration levels likely represent aircraft mechanisms, but assigning gear/hook identities would require following the corresponding sprite tables and mode initialization. The source uses mechanical first/second configuration names. Several helpers route through unclassified continuations, especially $B29B/$B30E asymmetry and $B937/$B959 pending-page selection. No structural expansion is implied by these names. A bounded redirect check could inspect their consumers and initializer contracts to identify the mechanisms and page-transfer completion. Raster delays and conditional cycle padding must be preserved.

## Briefing/text continuation (batch005)

Physical57800..61051, banks[6,7,14,15]: the code consumes the already classified screen-text pointers and streams, and its $90..$93 controls perform dynamic substitutions. The selection tree uses packed choice bits and relative record offsets, but the exact table extent and all state/subtype identities remain unresolved. Source explains the known formats without classifying surrounding unknown bytes. A concrete redirect check is to follow $D4/$D5 initialization and the control-$92 threshold/string consumers to establish record domains and strengthen the campaign transition contract. The tree clears fifteen offset-history bytes but scans sixteen; retain that original behavior. Saved mode signs and the meaning of rank/score digits are only partially understood.

## Bank8 and fixed-bank completion (batches006–016)

All currently classified fragments are now explained. The fixed-bank motion integrator visits sixteen slots, while individual screen consumers use smaller subsets; the earlier ten-slot statement describes bank0 consumers only. Slot status, display code and physical units remain local mechanical interpretations. Bank8 physical65559..75628 fragments explain raster bands, paired motion, bounded controls, scope/OAM markers, message streams and mode transitions. The unsigned message selector check at CPU$8D56 loops for values at least$10; no intended correction is claimed. Negative glyph controls at fixed CPU$D23E return directly and retain negative A/flags, allowing the caller's control path.

Fixed helper contracts now explain reset/mode/NMI state, queue records, bank wrappers, composite sprites and audio. The NMI call to CPU$81F9 still requires an established execution bank; its bank8 code does not classify the rejected aliases in other banks. Mapper-three wrappers explicitly enter effective banks[6,7,14,15] and restore mapper zero; source assets remain physical ROM identities, not CPU aliases.

Sound effects use eight-byte descriptors and four effect channels; music streams have duration/note/parameter records, pattern/order controls, envelopes and modulation. Exact instrument/percussion identities and unclassified descriptor/stream extents remain unresolved. Concrete bounded redirect follow-ups can trace the producers of bank8 selectors and campaign state, or the known audio/transfer consumers' missing continuations, preserving exact bank/stack contracts and separating a static structural claim from natural selection. No new structural proposal or reachability claim is made by this commentary pass.

## Round2 current-source assessment (supersedes historical gap wording above)

Current pass-002-reviewed source has130,603 classified bytes and485 Unknown bytes. All classified mechanics now have reviewed naming/explanations; older paragraphs above describe historical round1 gaps rather than current omissions. The current limitations and explicit bank/stack/index preconditions are consolidated in analysis/commentary-round2/scope-assessment.md. In particular, bank8 composite scanning returns tile minima/maxima with an all-zero sentinel, invalid target tails retain caller index requirements, message selectors at least10 hexadecimal still loop, and E411 is an audio request rather than an allocator. The actual Unknown complement remains unchanged. Exact gameplay identities, natural selection and timing/hardware compatibility are still separate questions; no new structural proposal is made here.

## Round3 current-source assessment

Pass-003-reviewed has131068 classified bytes (99.98%) and20Unknown in seven intervals. All classified source is reviewed; the prior complete readability scope is carried with the targeted changes in analysis/commentary-round3/scope-assessment.md. The9CA5 writer requires Yslot0..2, incoming phase0..6 and four queue bytes; natural satisfaction of this contract remains separate. Its high destination is unchanged because CLC discards low-byte carry. The table-supported9CA4 callback does not establish the separate9CF8 byte. AD35/ACF2 remain a two-frame asynchronous protocol with qualified guarded ordinary-return paths, and C480 stops at the fixed-bank indirect boundary. Exact game identities and natural selection of the standalone helpers/type14 remain uncertain, while their mechanical behavior is explained in source. No new redirect proposal was manufactured; redirect should assess the20 residual bytes and prior deferrals from their preserved evidence.
