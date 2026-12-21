# Pass-002 final editorial acceptance

[Audit passed](audit.json). The rebuilt ROM matches the input byte for byte. The audit refreshed the [reading copy](reading-after.asm). All 1124 regions and 1243 unit records covering 602 distinct names are reviewed. Independent checks confirmed continuous unit coverage for every code region and a source label for each named unit. Adjacent tables share group records where appropriate. Indexed views may overlap.

Reused the reviewed pass-002 inventory after comparing the map and state with both frozen artifacts. All four SHA-256 values match b799ee488864511f9470acb2afdef9067346d8e76bae95996254c1b08686e3f8. The [prior source and review](../analysis/redirect/r2/pre-editorial/) preserve the line references in the [redirect report](../analysis/redirect/r2/handoff.md).

* Checked eight JSR sites to ReturnFromPalette and corrected its caller note at game.asm line 21453. The stub returns immediately.
* Named the middle and outer distance tests and shared height thresholds in DetectHoopContact. Compared the two pursuit paths, jump field accesses and pad aliases. Screen coordinates sharing field values remain literals.
* Checked all four dunk pointer groups against ReadDunkStep. Separated the last step lists from the overlapping 64-byte blend view and verified the adjacent 10 and 11 bytes against five other locations. The copies establish a boundary. Their local purpose remains unclear.
* Rechecked both unknown intervals against control flow and the strongest literal alternatives. See [uncertainties](uncertainties.md). No invented classification or new reachability claim.

Classification remains incomplete at 131085 / 131088 bytes. Fixed bank 15 physical $1E64A–4B and $1E908 remain unresolved. No pending editorial ranges. No toolkit issues found.
