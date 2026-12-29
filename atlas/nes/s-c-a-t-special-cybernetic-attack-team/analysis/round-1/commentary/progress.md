# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 • pass-001 • current-source review complete

Prepared once from the verified checkpoint. Frozen map and state hashes match their workspace counterparts. [Assembly](source/game.asm) and the [reading copy](reading-after.asm) cover the header, all sixteen physical PRG banks, all sixteen CHR banks and the five unknown intervals. [Review](review.json) preserves all 787 scaffold records and includes 1,534 reviewed unit records, splitting units at region boundaries. All source locations checked, all code ranges covered and no remaining numeric branch or direct call destinations. No current-source ranges deferred. Editorial acceptance is pending.

Named startup and NMI transactions, video queue and palette formats, rotating sprite passes, controller sampling, stage and attract state, map streaming and terrain bits, player and satellite motion, hit tests, each stage's object and damage handlers, scripted illustrations, ending and staff roll, audio voices and differential speech. Source comments describe packed coordinates, array layout, volatile aliases, inline dispatch words, mapper context and units. Stage resources were checked against D1 references, event type lists and local consumers. Binary resources with uncertain internal divisions retain limited format notes. [Uncertainties and redirect checks](uncertainties.md) cover unresolved semantics and seven unclassified bytes.

The first full edit and subsequent refinements rebuilt exactly. A later frame-mask rename temporarily exposed a missing constant definition, corrected before the final build. Final [verification](verification.json) confirmed SHA-256 a7260c3ec7b187685a16bdf8f9267a61b21a1995fbdf00b5ca078bdbcf6cbad8. Source SHA-256 c5ecc1a36edcb42fed12d11dc5b2a6942c41d6f75449d2d73f47f2362eb5f2b0. Reading copy refreshed after verification. No toolkit issues found. Local analysis/c1 contains one-pass editing records tied to this baseline. Preserve the reviewed source directly when carrying work forward.
