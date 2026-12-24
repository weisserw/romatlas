# Pass-002 manual fallback

The user authorized a batch exception to structural proof solely for physical decimal [offset, length] pairs `[[115609,1],[123027,1],[127295,1]]`. The loaded pass-001b store validated and analysis.unknown returned this exact complement, three bytes within the ten-byte limit. These annotations reflect that decision alone. They do not establish a non-code role, execution, padding or reachability.

| Physical pair | PRG bank and CPU alias | Prior ambiguity retained |
|---|---|---|
| [115609,1] | 14 at $8389 | Palette bounds rule out the proposed extra cell. NOP and spacing remain possible. |
| [123027,1] | 15 at $E083 | Vector and stack analysis did not establish a standalone interrupt entry. RTI and spacing remain possible. |
| [127295,1] | 15 at $F12F | The probe ends in a jump and callbacks give no separate entry. RTS and spacing remain possible. |

See the [prior review](redirect/r1/review.md). No new investigation or gameplay. Each map.annotate added one unlabeled Data region of unknown meaning with Manual provenance and confidence 0. IDs 745–747 follow the order above. All 744 earlier regions compare equal. The supported count remains 262157 plus three manual exceptions.

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

The saved state and current map match. Validation passed and [pass-002 verification](pass-002-verification.json) confirms a byte-identical rebuild.
