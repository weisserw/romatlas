# Round 002 redirect handoff — 8-byte proposal ready

Accepted checkpoint `maps/round-002-disassembly.json`, current map and internal state share SHA256 `c8a9b1e0180e2e4a55cda842c68a8c795422fc0d614489606628bc3757f2b742`. Classification stays **131066 / 131088; 22 unknown bytes in 13 intervals**. Proposed: **8 Static Data bytes**, no Code. Acceptance would leave 14 unknown bytes. This is a nonterminal ready handoff, not exhaustion or ROM completion. ROM, maps, state, source and configured binary are unchanged; see `analysis/redirect/round-002-a/preservation-hashes.json`.

## Required editorial corrections and toolkit status

Next full commentary must correct four stale summaries in the unchanged `game.asm`: PrepareObjectSubstate (line 3557), DrawMovingObject (11620), InitializeExteriorSnapshot (47593), ScrollVerticalPositive (50836). They describe continuations as outside the classified fragment or partly classified although accepted following code now exists. Redirect made no source edits. Earlier metadata validity remains intact; final editorial audit is still pending.

Current toolkit status: **one confirmed API/documentation mismatch, T001**, in `analysis/toolkit-issues.md`. NES `emulator.input` takes `buttons: [...]`, optional `port: 1`; release with `buttons: []`. The generic documented `button`/`pressed` form returns success but supplies no buttons. Known historical redirect interior scripts used that ineffective form. Preserve their actual images/fetches; invalidate only intended-input negative conclusions. Initial disassembly input API logs are unavailable, so its recorded input route cannot be retrospectively certified; saved observed scenes remain evidence. No toolkit edits or rebuild.

## Structural batch

- **L008, 6 bytes:** physical `$400F` (1), `$C00F` (1), `$1000E` (2), `$1400E` (2), all `$FF`. Independent dimension-consumer endpoints and physical 16 KiB ends bound these narrow suffixes. This splits earlier cross-bank claims and excludes the next bank's prefix. Generic Data only; no original padding purpose, ownership or generator claim. Reuses the sound reasoning that accepted the seven-byte suffix at `$18009`.
- **L009, 2 bytes:** `$C008..$C00A`, first little-endian sprite relative-offset word `$0000`. The `$C134` descriptor selects mapper 2 / `$BFF8`; `$CC50..$CC5D` loads bank `$61` / base `$5A`, and `$CAB0..$CAC5` reads doubled-Y word offsets and adds the frame with carry. All eight `$C120`-family first words are zero. Primary recomputation is in `sprite-offset-origin-review.json`. No whole-table extent or natural selector assertion; the following `$04` remains excluded.

Exact ranges, contexts, evidence and bounded independent verification recipes are in `analysis/leads.json` and `round-002-a/combined-proposal.json`. Independently review bytes, consumers and boundaries, annotate only supported slices, then validate/rebuild in disassembly. No unchanged gameplay replay is needed for these static proposals.

## Residual review and other avenues

`unknown-ledger.json` recomputes the exact complement from internal state and includes per-byte physical bank/CPU context, accepted neighbors and source excerpts. `rejection-review.md` is a **nonterminal** localized reasoning review with primary links, negative-result scope, independent constraints and competing interpretations. It corrects prior whole-gap rejections rather than inheriting them.

Hypothetical residual 14 bytes: audio prefix `$10`; next-bank prefixes `$4010/$C010/$10010/$14010/$18010`; `$04` at `$C00A`; `$EA` at `$183D0`; zeros `$19236..$19238`; return opcodes `$19593/$1B15E/$1C9F6/$1F0A3`. These singletons still lack discriminating code/data contracts. Legal decoding alone is insufficient; no universal natural-caller requirement is imposed. No dead/unused claim.

`direct-reference-audit.json` independently checks all 12,010 accepted Code regions/views: zero exact relative/absolute control or absolute data-base references into residuals. This does not claim dynamic indexed/split references absent; the descriptor-selected sprite word is precisely an indirect consumer. Encoded-word occurrences were checked separately; the apparent `$C9E6` word in Code at `$1B03E` is a branch displacement followed by a CMP opcode, not a pointer.

The current-source uncertainty/indirect/generic-label sweep and earlier scene/object/audio/graphics/map contracts reveal no further promising structural continuation deferred merely because it is independent or small. Original asset ownership and actor/resource/terrain names do not block generic Data. Coordinator must inspect decisive artifacts again before any eventual terminal acceptance after the next cycle.

## Gameplay findings and limits

Full recipes, exact patches, bounded calls, saves and results: `round-002-a/gameplay-results.md`, `analysis/scenarios.json`, `analysis/gameplay.md`.

Corrected controls establish artificial movement and jumping, a later `8TH & C BANK` interior with an enemy, Club Ritz container opening (type 30 → 23) and pickup (slot consumed; resource counter `$0665` becomes 50). Safe case-five entry succeeds after waiting for actual `$0771=$FF` and using A for four frames / release four frames per patched selected digit: `[7,215,47]` is stored, success next-state 2 is set, case index is 4. Earlier initialization/short-edge misses are preserved, not treated as combination rejection.

Club Ritz's final spawn record is type 41 at world `$0D44,$0010`. A justified camera shortcut (coarse 52 / subcolumn 4 / fine 0) and edge-only refresh actually spawns it in slot 13 at `(36,224)`. The camera-only background is stale, explicitly limiting visual viewport claims. A wrong inference that type 41 shares the conversation handler was corrected against the primary table: decimal 41 points to `$96CE`, unlike neighboring types. Failed contact trials do not reject the other handler.

Artificial slot-13 HitCount `$0676=12` produces actual Substate `$073D=1`. Skipping only its finite animation (`$056B=3`, `$057A=1`) runs the real wrap/transition to scene 9, visibly `INTERROGATE / ARREST`. No actor/type/PC/scene was injected for that boss transition. Right/A selects arrest and produces actual MessageId `$62`, the case-four success response; another A dispatches scene 11 → 13. Final ending continuation outcome is appended below. This is a successful **artificial** arrest route, not natural unassisted defeat or progression.

Two saved fresh context sets (`final-contexts.json`, `ritz-contact-contexts.json`) contain zero fetches at the 22 unknown bytes. Detailed trace capacity was deliberately zero; aggregate drops were zero. New behavior evidence does not itself alter classification or provenance.

No productive structural work remains deferred in this batch. Natural unassisted entry/exit/arrest and the sixth safe record's natural use remain separate semantic limits. Future work should reuse corrected saves/recipes. Final acceptance audit remains coordinator work. No publication, archive, deletion, cleanup, commits or toolkit changes; ROM/state/source/assets/traces stay local.

### Definitive ending outcome

The connected sequence is complete. `arrest-ending-calls.json` records actual A advancing scene 13 → 14 through the normal case/ending handler. `terminal-calls.json` lets it draw for 24 more released-input frames. `arrest-terminal.png` visibly shows the newspaper **TRACY BLASTS BIG BOY BEHIND BARS, CITY SAFE ONCE AGAIN** and **GAME OVER**; `arrest-terminal.snapshot.json` is the settled endpoint. No final-scene injection was used on this route. Explicit progression/damage/animation shortcuts remain artificial. No further productive connected investigation is interrupted; phase complete, L008/L009 ready for independent disassembly.
