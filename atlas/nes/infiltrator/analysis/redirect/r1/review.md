# Round 1 redirect, pass-001

[Plan](plan.md) · [checks and hashes](evidence.txt) · [script](check.py) · [source](../../../commentary/source/game.asm) · [map](../../../maps/pass-001.json)

## Exact complement and rejection review

Both the sorted state complement and analysis.unknown give two singleton holes. No map edits. 262158 of 262160 classified, zero bytes proposed or accepted.

|File inclusive|PRG, CPU|Before / after by region ID|Disposition|
|---|---|---|---|
|$C00F|5, $BFFF|921 Code ending CLC / 922 PrisonBaseData $03|$69 immediate ADC opcode, static inference, blocked|
|$1C010|14, $C000|931 FF padding / 932 Code starting CMP #$18|$01 immediate operand, static inference, blocked|

Ground windows [4,5,14,15], [6,5,14,15], [7,5,14,15] follow StartEnemyBase, MapPrgPair and WriteBank (source 12705–12796). Mission halves alter R6 only. Seven guard calls (10377–10589) feed the calculation (10726–10795). SBC with carry set subtracts X. BCS +5 skips exactly EOR #$FF, CLC and the two-byte addition. The negative path must add one to the complement to reach the same magnitude as the positive path. CMP #$18 then repeats the same algorithm on Y with contiguous $69 $01 before CMP #$0C, restoring Y and returning 0 or 1. No mapper change intervenes. This establishes roles and endpoints independently of any observed crossing. No natural fetch claimed.

The [earlier test](../../d1/split.py) in [NES-01](../../toolkit-issues.md) only excludes one-byte and consecutive two-byte annotations. Checked the stronger possibility of separate linked records or views against the toolkit at /root/romatlas, crates/romatlas-nes/src/mapping.rs lines 10–50, 109–152 and 206–236, decode.rs line 323, crates/romatlas-core/src/lib.rs RegionKind, and docs/nes.md Mapping. Every Code view decodes the complete same physical interval. The decoder bounds its slice at that end and the validator requires each operand at offset + byte. Additional views must each satisfy this. No fragment kind, continuation field or uploaded execution support. api.describe and the two original diagnostics agree.

* For $C00F, extending region 921 by one leaves a truncated ADC. Extending through the following byte takes bank 6 mission data ($03, a mask at CPU $8000 in the rescue context), overlapping 922 and violating operand resolution even if that region were split. A made-up consecutive slot or alternative PC supplies neither the actual immediate nor the guard contract.
* For $1C010, $01 belongs to the ADC, with neither a standalone instruction entry nor independent data use supported. The competing decode ORA (zp,X) would absorb the CMP opcode at $C001, the positive branch destination. The preceding physical FF bank cannot supply the actual opcode. A Data tag loses the instruction view and falsely reports non-code. Raw directives preserve bytes only.

The inference succeeds. Faithful map representation fails. Reopen if the configured NES validator supports physically separated instruction spans. Then validate these two spans as one ADC in all three contexts, protect neighboring regions and verify split emission. Gameplay, alternate selectors and a larger region cannot change the equation $C00F + 1 ≠ $1C010. No further classification test is pending.

## Source and behavior review

Checked the two raw records, unnamed boundaries and indirect flow against the [inventory](../../../commentary/review.json) and [prior traversal](../../investigation.md). Animation selection (7213), room ranges (10049), tile index below 21 (10829), equipment below five (11565), match words (12983), NMI service and task pairs (12848, 14238) dispatch through annotated words and covered handlers. The standalone pump at $F69F loops on RunScheduledTasks. No external symbolic caller found, no missing code implied. Password comparison starts at $13, so its first candidate ends in FF beyond the four groups at file $1FF55. Letter conversion cannot match FF. No evidence to expand the alphabetic table.

* The only named MMC3 selector/data stores are in WriteBank. Pattern call sites use sets 0–6. At $F65E the ground override writes four consecutive 1 KiB pages from 36, 52 or 56. Thus 60–63 are outside these selections, without evidence of a new selector. Their image role stands. Screen expansion and ending tasks already use classified records.
* Engine playback (5760–5890) samples offset zero then strides two until a sampled zero. The six starting words at file $5B8B give 16, 8, 4, 3, 6 and 3 periods respectively. Sequence 4 skips the zero at $9BCE and consumes sequence 5 as its suffix through the common stop $9BD5. This refutes independent pairs per pointer. No need to infer another field or claim selection of index 5. Auxiliary changes volume 2 to 1 and inhibits low approach. Boost doubles travel speed. The tactical status panel shows TURBO. A panel-to-switch identity remains tentative.
* RadioExchange (4654–4797) selects one of sixteen eight-byte name slots at $98D4 by contact bit zero and three random bits. First eight match reply 2 (INFILTRATOR), last eight reply 3 (OVERLORD), after identification or a request. A zero draw below 20 still rejects. Shooting sets bit 1 and bypasses ordinary validation. Labels describe reply matching only. No individual lore inferred.
* The previous radio trial ended below launch threshold 2340. Menu parity (780) selects even outbound legs, so fly5 represented a return selector. [New assisted experiments](../../scenarios.json) used initialized legs 2 and 4. [Radio](fly2.png) followed launch and action 4. Matching 82.7 set $B5 before [tactical display](map2.png). [Outbound flight](launch4.png) created slot 9 with $CE=27 and $05A0=44 decimal. Shortening both waits exposed [contact and shot](contact.png), $CC=$86, ammo 24 to 23. All recorded physical instruction starts already fall in Code. See [summary](evidence.txt) and corresponding local JSON traces. Detail capacity zero, no aggregate drops. No natural route implied.

Three bases, all outbound mission indices, return, inventory, radio, combat and the assisted ending now have representative coverage. No separate boss or further terminal milestone identified. Normal objective completion, every reply and alternate damage permutations remain untested. They revisit covered handlers without addressing the physical split. No supported new structural proposal or improved outstanding test.
