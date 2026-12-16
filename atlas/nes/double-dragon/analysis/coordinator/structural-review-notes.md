# Coordinator structural reasoning reviews

## r003-a terrain initializer: localize the EC18 counterexample

The redirect working findings initially kept the 58-byte BBbe initializer unknown because its JSR EC18 enters an existing instruction operand and decoding reaches BRK. That evidence rejects treating EC18 as the ordinary returning fixed-scroll helper. It does not by itself reject the initializer’s structural code role or a supported prefix.

On coordinator challenge, the worker confirmed the exact body has CHR-bank-one setup through FEC6, two-byte camera/coordinate countdown initialization, two nested SBC/BCS loops, a call to the independently supported BBF8 queue helper, and a final RTS at BBF7. These independent mechanics support proposing a standalone static routine while preserving unresolved EC18 behavior and making no successful-call, actual entry, or natural-use claim. Primary local records: analysis/redirect/r003-a/helper-bbbe.json and helper-ec18.json; retain earlier findings and append the narrowed correction.

This is a proposed structural inference for independent disassembly review, not an accepted annotation or terminal exhaustion decision. A callee’s unresolved ordinary return is not a universal code-classification prerequisite. Routine boundaries, effective banks, code/data alternatives and uncertainty still require review.
