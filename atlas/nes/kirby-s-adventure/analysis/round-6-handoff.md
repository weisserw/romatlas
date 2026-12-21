# Kirby's Adventure — pass-006

ROM classification: 100.00% (786448 / 786448 bytes classified; 0 bytes unknown).

The map covers the entire input under the user's explicit exception. Structural evidence supports **786,443 bytes**. **Five bytes** remain ambiguous despite their Manual Data entries. The [pass-005 handoff](terminal-handoff.md) records the prior stopping decision and gameplay limits. Its commentary is preserved locally in [round-6/commentary](round-6/commentary/progress.md).

## Authorized exception

The exact physical complement of pass-005, in decimal [offset,length] pairs including the header, was [[297884,1],[385305,1],[492206,1],[492221,1],[495095,1]]. The user authorized generic Data with unknown meaning only at those five locations. Each byte is $60. At the first two positions a script replacement transfers control away. At the next two, adjacent digit transfers share an unexplained suffix. At the last position script loops bypass the byte. None of these observations distinguishes a detached byte from a native return. The [prior rejection review](redirect/r5/handoff.md) still applies.

The [disassembly handoff](d6/handoff.md) records bank aliases and individual decisions. The five map.annotate entries have Manual provenance and zero confidence. The previous 6,223 regions are unchanged. [Bank totals](d6/counts.md) include 120,771 code bytes (29,329 observed and 91,442 static), 665,672 static data bytes and five Manual data bytes. No fresh execution or natural reachability is claimed.

## Verification

The [pass-006 checkpoint](pass-006-verification.json) rebuilt byte-identically. Input SHA256 is b0d74f4270ad5855f10224c460956f6dfe41d6673a38262ad0d37aa9ce103dd5. The validated state, exported map and checkpoint map share SHA256 65e681b009c4fd63b84165b6b8f81bf427950a605b727dc55c4ca6db109a6ff5.

The [commentary](../commentary/progress.md) covers 3,623 code and 2,605 data regions. The [strict audit](../commentary/audit.json) passed all 6,228 regions and 7,526 units. Both frozen inputs match pass-006. The [verified source](../commentary/verification.json) has SHA256 c8c9ff1a085bc1f9bf4c0371ec473d63e5f84af3588bdbeea604f78b46c32b33 and rebuilt the original byte for byte. The refreshed [reading copy](../commentary/reading-after.asm) includes the five notes and clarified bounce branches. No review ranges remain pending. See [interpretation limits](../commentary/uncertainties.md) for the remaining uncertainty.

## Terminal decision

[Redirect closure](redirect/r6/handoff.md) left pass-006 unchanged. All 18 prior [leads](leads.json) remain verified. No further research was opened. The workflow is complete under the stated exception, with five structural ambiguities preserved. [NES-01](toolkit-issues.md) remains a nonblocking limit on recorded execution views. The local archive-options.json retains the game description and exception record. It selects this conclusion and prior handoffs for preservation. No archive, cleanup or publication was performed.
