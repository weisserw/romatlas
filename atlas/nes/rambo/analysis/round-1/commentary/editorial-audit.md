# Final editorial review of pass-001

Accepted for local reading and reconstruction after the [redirect review](../analysis/redirect/r1-return/review.md). The sole unknown remains physical [$1C4CA, $1C4CB) in fixed bank 14. No classification, map, execution or compatibility change follows from editorial acceptance.

## Scope and checks

The current map and state still match both frozen references. Reused the full prior semantic review and checked the changed evidence, mechanism descriptions, control destinations and operand aliases. The 523 reviewed entries span 131,088 bytes. Code accounts for 26,710, images 49,152, text 9,045, other data 46,180 and the unexplained byte one. The 779 unit fragments cover 441 distinct names. Within named entries their offsets run contiguously from entry start to end. Four entries intentionally have only boundary notes, the mixed tail at $17DC7, the unknown and the uniform runs at $1F8F4 and $1FE9F.

The listing has 12,677 ordinary instruction starts plus five named immediate-load entries inside operands, consistent with the [independent graph count](../analysis/redirect/r1-return/results.txt#L4). Scanned the 2,269 assembly and include definitions for duplicate or address-derived names. Only the two sets of map directories and streams and six pattern spans use digits. Those suffixes indicate page or sequence numbers. All direct branch, call, data and RAM addresses are symbolic. Literal sizes, colors, coordinates, IDs and arithmetic values remain where the context defines them.

## Corrections

- [Mission-code groups](source/game.asm#L1332) now address field positions within each group. Actor-slot field offsets, item selectors, bank-directory bases, impact types and the sprite bank threshold use the corresponding operand names.
- [Item selection](source/game.asm#L7899) skips healing at equality. [Initialization](source/game.asm#L8845) uses an eight-byte template stride but stops after type and pose for zero spawn X. [Straight shots](source/game.asm#L12275) use a speed limit. [Bouncing shots](source/game.asm#L12388) have two distinct expiration paths because execution continues into the next handler.
- [Animation](source/game.asm#L13024) selects the frame table with the high bit before doubling the index. The source now avoids implying that every possible table slot is populated. Timing prose distinguishes the game clock from real time.
- The [scene boundary](source/game.asm#L8096) reflects the balanced stack paths and bounded table checks. No evidence distinguishes an extra return from a boundary byte. [Other uncertainties](uncertainties.md) about individual actors and pool subdivisions remain explicit.

Source line numbers were preserved for prior evidence links. The earlier integrated rebuild used game.asm SHA256 ff2daa5fd84b14d7251afbbcb136ba065d31bc756f9b6bc64fd80784943f657b and symbols.inc SHA256 025f89260b21be42be4fb883dfb83e792c53b43f312ed7bc6e5f1aee5339e3d9. The final revision has its own [verification](verification.json), [audit](audit.json) and [reading copy](reading-after.asm).
