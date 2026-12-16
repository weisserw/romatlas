# M.U.L.E. archive repair

The archive recipe could not reference the first player-count string in the generated baseline. The same limitation applied to quoted data throughout the listing. The assembler accepted those strings, but the recipe has no operation for adding arbitrary quoted game text.

I replaced 264 quoted data lines in game.asm with individual slices of the existing local image. Short comments identify the prompts, biography rows, market fields, reports and events. The precise wording now lives in the image. The original listing and prior verification records remain local under analysis/archive-repair-backups/. The earlier handoff hash describes that saved listing. The repaired source SHA-256 is 5b7486f04836500d6558f349c8a0776f2fb4cfc3e5693cd6f67c3517b074b4f7.

## Review and verification

I matched each original directive against the input at its physical file offset and checked the next line boundary. The 6,576 bytes include spaces, control characters and terminators. Split messages retain their continuation boundaries. The founder title still lacks a terminator. The other lines, labels, comments, review locations, classifications and frozen inputs are unchanged.

The historical inventory check requires stripping trailing comments from binary include lengths for parsing. I applied that adjustment in memory and retained all assertions. The counts stayed at 16,966 instructions and 2,214 labels. The unmodified strict commentary audit accepted 917 regions and 1,061 units, refreshed the reading copy and rebuilt all 131,088 bytes identically.

The disposable archive probe passed all four gates. It validated the store and map, included this report, restored the exact source tree, rebuilt the ROM byte-for-byte and confirmed full editorial review with no outstanding reasons. The profile and six historical instruction exclusions remain unchanged. The three zero-confidence manual bytes and all [interpretation limits](uncertainties.md) remain unresolved. This repair adds no execution evidence.
