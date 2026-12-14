# Independent disassembly review — round 002

Input pass-001-final, map/state SHA256 6d60ea202081e1b95bd3af880687e3f77644af59b55309fadf86b47272b62eeb. Exactly one pass. Baseline not repeated.

Reviewed evidence-policy/workflow, persistent ledgers/scenarios and redirect's primary manifests, individual residual instruction bodies, parser arithmetic, dispatch roots, stack/bank contracts and consumer source. Fresh configured-binary decoding of all 6,608 canonical new instructions is retained in reviewed-new-instructions.json. This is a boundary/context check, not a semantic proof.

## Accepted connected code

R001: indirect scene handlers use the scene's object/sequence slots and common indirect trampoline. Car type/contact/projectile, river script/steering, foot init/update, presentation primary/secondary, audio and text handlers have coherent RAM field access, branch exits, shared helper calls and complete instruction boundaries. Their tables are supported by actual consumers and bounded domains, rather than pointer plausibility alone. Static reachability is conditional on the recorded entry contracts; no new observed/natural execution is asserted. Continued ordinary paths after known calls form the connected batch, not artificially separate future rounds.

The fixed ServiceAudio source saves the requested return PRG register on the stack and restores it after both sound engines. Scene sites loading $2B therefore preserve their scene bank. CHR-only serializers preserve PRG; control writes are accepted with literal mode3 $1E/$1F setup, not arbitrary mode values. RAM-only continuation checks and explicit return contracts support the other graph joins. Unknown switch slots in fixed-bank views remain null.

R005: individually read all 37 bounded decoded slices in residual-decodes.json. Timer/motion helpers use the established object-slot fields and known joins; forward/reverse stream arithmetic has paired modulo8/modulo64 state, segment arrays and return contracts. Nine-pointer carry update is a finite X=$10 decrement-by-two loop. Sound no-op bytes are explicitly selected by the 27-entry directory; foot A6FB/A6FC have active-directory selectors13/14. Standalone pointer arithmetic, sprite-header-to-OAM conversion, MMC1 serial initialization and five-object fixed-point integration each have complete mechanical input/output/control structure, independent of a known actual caller. Unresolved entry is not evidence of data.

Presentation bank16=3:B431 jumps to B440 and finishes PLA;PLA;RTS. It unwinds the surrounding handler. No returning fallthrough is inferred. The five following stored bodies are accepted for independent state-machine structure: paired initializer fields, ordered finite position/state gates, shared movement/drawing calls, balanced local temporary stack usage and exact common scene/frame exits. Current entry remains unresolved. B434's skipped PPUSTATUS polling/CHR update is a distinct bounded stored code slice, not observed execution.

All 34 competing instruction views begin one byte after an absolute BIT ($2C). Fresh alternative-review.json records the two-byte load/OR instruction views skipped by that BIT. Canonical inventory preserves existing BIT-based source boundaries; alternative entry semantics remain explicitly documented. No alternative introduces uncovered code bytes. No direct control reference in the 6,608 decoded new instructions points into proposed Data.

## Accepted non-code

All 61 exact Data proposals were inspected against role/boundary notes and nearby consumers. Seven column containers combine independent header scaling, 24-byte column stride, encoded attribute origin, six-byte attribute records per four columns and next-object boundaries. Sprite definitions combine pointer adjacency, six-byte grid headers, columns*rows tile counts and independently established renderer semantics; eight directories agree to their endpoints. These checks establish structural containers without requiring natural selection of every record.

Music envelope lengths and adjoining pointers support the directory; unresolved remaining event/order fields remain generic Data. DMC descriptor hardware origins/lengths, aligned adjacent sample spans and packed AA/55 content support non-code, including legitimate one-byte overlaps; no original compressor is claimed. Generic scene/spawn metadata and text are accepted after recorded reference, pattern and boundary inspection; a full original schema is unnecessary. Small arithmetic, mask, motion, glyph and repeated vector arrays have local consumer/pattern constraints and no conflicting control evidence. Uniform zero/FF intervals are generic Data with no invented allocation purpose.

Progress ADA5 is six words, ending ADB1. Its apparent seventh word crosses RTS/LDA. Physical ED70..ED71 is glyph Data; the excluded unofficial RLA is not canonical code. Fifteen AB89 title words are row-record pointers, not code targets: fixed 26-byte records and PPU destinations independently constrain them.

## Residual and source preservation

Accept 15,238 Code +55,875 Data bytes. Retain physical42070+1,42761+2,115392+1 Unknown. Adjacent/selected RTS bytes do not supply anchors for these four extra RTS bytes; Code no-op and allocation residue remain competing interpretations. The primary local review in ../redirect/r001-a01/unproposed-four-bytes.json is sound within that scope. This pass does not claim terminal research exhaustion.

Before map acceptance the entire maintained commentary tree was preserved at prior-commentary-pass-001-final/, with every file hash in prior-commentary-manifest.json. This is the durable source for carrying forward names/prose by physical location and valid dependencies. Existing commentary is not overwritten in this phase. New map changes require full current-source commentary and later editorial audit.

Representative gameplay/scenarios and ending37 evidence remain applicable; no current structural question justifies unchanged replay. Credits and full Vigo combat remain unclaimed. No toolkit issues found; ../toolkit-issues.md.
