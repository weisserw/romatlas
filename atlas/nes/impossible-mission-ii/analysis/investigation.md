# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Pass 001 · Structural ledger

[Verified checkpoint](pass-001-verification.json) · [routes](scenarios.json) · [issues](toolkit-issues.md) · [classification](classify1.py) · [static traversal](static1.py). Empty initialized store loaded, no incoming leads. Baseline verified. Static throughout including corroborated paths. No promotions from debugger edits. [Play sample](play1.json) has 816 distinct instruction identities across RAM and ROM, 0 aggregate drops, detail discarded intentionally. Every sampled ROM start matches the static graph. Remaining snapshots and navigation samples are exploratory only. Visual confirmation and CPU state in scenarios. No inference of unreachability. 

Physical file offsets include header. NINA PRG contexts L and H per scenarios. Both vector sets name $8003/6/9 with regular three-byte JMP gates. L reset explicitly selects L then continues at $8197. H cold reset copies to stack and transfers to L. $831A loads $8049..8170 at $734F, including RAM bridges. File $58 precedes that span by one byte. H $8047/4D use $0300, L $8012..8042 use $7460. Immediate selectors identify opposite JMP slots, the patched JSR gates preserve status and restore the calling PRG. Interrupt bridge $0320 returns through RTI. No further ROM-resident $7FFD store identified. RAM images Data by source role (unsupported uploaded views), no RAM fetch attributed directly to ROM. Context discovery from listed roots yielded 995 hypotheses, ten diagnostics including unresolved RAM gates, no budget stop. Extended with local control traversal across returning calls and independently checked boundaries with analysis.decode. Five overlapping skip idioms preserved as full BIT/CMP, alternate starts in map evidence.

L $8BCC pairs seven address bytes at $8B85/$8B8C for JMP ($54), $9E79 uses doubled selectors and $9FDB,X/$9FDC,X with actual aligned word run file $1FED..2026. Do not extrapolate through subsequent instructions based on selector check alone. $9CC8 writes paired addresses into ($71) offsets 9/10, read by $9D16 and dispatched at $A49F. Checked handler load/store contracts through returns. Sound dispatch $B2BC reads paired bases $B150 and $B168 and re-enters channel loop. RAM installation from $B2ED and $B2F1 at $7673. Additional standalone routines accepted by contracts including paired arithmetic $8B09/$8B18, pointer store/decrement helpers $9D21/$9D3C, OAM attribute cycling $A83C, mirrored subtraction entries file $4EE9/$4F7B, signed velocity file $531F, timer-gated sprite updates $7E58/$7EA0, and H copies matching file $724 and $A6B. Static structure only. Generic ranges screened for conflicting control flow, references, regular patterns and long official decode chains (gaps1.py). No table extents implied by generic data. CHR 4 KiB PPU windows have repeated plane rows and blank tiles.

No ready leads supplied. Prioritize file $D2FE..D3FB exact L duplicate ending just before packed data. H calls/branches would enter different bytes than L (e.g. JMP $D50C). Assess retained code fragment vs live H program independently, avoid presuming H callees. Other residuals include isolated BRK-like zeros on guard failures, lone RTS and NOPs, boundary bytes and $7D61 before sprite commands. Inspect branches and skip/padding conventions, adjacent record bounds and reset copy endpoints. Verify $58 attribution (outside copy) and $818C preceding bit reversal. Gameplay beyond score has little leverage on these static ambiguities. Partial pass, no editorial claim.

ROM classification: 99.79% (130817 / 131088 bytes classified; 271 bytes unknown).
129 regions with evidence. Header 16 Data. PRG 8 KiB bank counts follow. Each of eight CHR 8 KiB banks has 8192 Image bytes and zero Code or unknown bytes.

Bank | Code | Data | Unknown
---|---:|---:|---:
0 | 6496 | 1694 | 2
1 | 4462 | 3727 | 3
2 | 6456 | 1735 | 1
3 | 6857 | 1326 | 9
4 | 1925 | 6266 | 1
5 | 1261 | 6930 | 1
6 | 1049 | 6889 | 254
7 | 0 | 8192 | 0

Totals 28506 Code, 36775 Data, 65536 Image.
$180–$180 $733–$733 $32A5–$32A5 $32FB–$32FC $50C3–$50C3 $6B4D–$6B4D $6E81–$6E81 $6ED6–$6ED6 $6FC8–$6FC8 $7D61–$7D65 $818C–$818C $B1B4–$B1B4 $D2FE–$D3FB 

### Pass 001 boundary correction · current handoff

[pass-001a](pass-001a-verification.json) supersedes the provisional count above. Recounting the $831A copy excludes $58, an isolated EA between final JMP and initialization image. Removed and reannotated InitialValues at file $59..12E. The last copied byte $180 may be a separate variable following the RAM helpers. Validate/save/export succeeded and rebuild was byte-identical. [Execution sample](play1.json) contains 798 ROM starts, 18 other identities. [Toolkit report](toolkit-issues.md) NES-01 only. Incomplete.

ROM classification: 99.79% (130816 / 131088 bytes classified; 272 bytes unknown).
129 regions with evidence. Header 16 Data. PRG 8 KiB bank counts follow. Each of eight CHR 8 KiB banks has 8192 Image bytes and zero Code or unknown bytes.

Bank | Code | Data | Unknown
---|---:|---:|---:
0 | 6496 | 1693 | 3
1 | 4462 | 3727 | 3
2 | 6456 | 1735 | 1
3 | 6857 | 1326 | 9
4 | 1925 | 6266 | 1
5 | 1261 | 6930 | 1
6 | 1049 | 6889 | 254
7 | 0 | 8192 | 0

Totals 28506 Code, 36774 Data, 65536 Image.
$58–$58 $180–$180 $733–$733 $32A5–$32A5 $32FB–$32FC $50C3–$50C3 $6B4D–$6B4D $6E81–$6E81 $6ED6–$6ED6 $6FC8–$6FC8 $7D61–$7D65 $818C–$818C $B1B4–$B1B4 $D2FE–$D3FB 


## Pass 002 · Incomplete

Resumed pass-001a. [Lead history](leads.json) · [independent checks and annotations](pass2.py) · [redirect evidence](redirect/r1/review.md). Reproduced check.txt exactly before edits. Verified all seven Static leads, +270 bytes. No natural reachability claims or additional execution. Reused [scenarios](scenarios.json) including ordinary inventory and artificial late tower, control room and ending. [Prior sample](play1.json) 798 ROM starts and 18 other identities. No mechanism tying additional play to the two residuals.

* R1-check $733, $B1B4, $6E81, $6ED6, $6FC8 and R1-audio $32A5 are six one-byte BRKs confirmed in decode and regenerated assembly. Actor invalid index calls L DebugMode load ending in zero, copied exactly with nearby code in H. Count below $22, wrong sign before or after addition and assignment mismatch isolate the three reward zeros on failure. SEC/SBC #1, CLC/ROL maps $81 and $0D to word $B168 targeting $B295, a zero between routines consistent with the diagnostic convention despite only 0/3 in sampled streams. Both IRQ exits RTI. Stacked PC+2 skips the next opcode, so no ordinary continuation inferred.
* R1-overlay H $D2FE..D3FB data. Match to L starts inside inset array at $D29A in H and BEQ at file $D3F5 points to room words selected via $D3EC, replacing L JSR. Outbound jumps into packed material contradict coherent H implementation. R1-copy $180 initializes $7476 from final byte before clear starts at $7477. R1-sprite $7D61..65 matches five group fields including active flag and frame $97 set in scene. No confirmed display of this record.
* R1-separators $58 and $32FB..FC data after JMP and RTS preceding independently bounded $8049 and $B2ED images. R1-reflect $818C FF between RTS and exact 256-byte reflection permutation, consistent predecessor outside indexed extent. No alignment claim.

Remaining L $D0B3 follows converged RTS, L $EB3D follows unconditional JMP. Both could be redundant epilogues, callable empty handlers or isolated data. No decisive entry or repeatable data context. Literal at file $3110 straddles instructions. Reopen with independent indirect dispatch or stack evidence, not forced returns. Next commentary refresh from [checkpoint](pass-002-verification.json), especially six BRKs and MusicCommands. Existing commentary untouched. Internal validate, save and export succeeded. Byte-identical rebuild. [Toolkit issues](toolkit-issues.md) NES-01 missing cartridge RAM write support only, no blocker. Disk 24G free and scratch 1.1M before and after.

ROM classification: 100.00% (131086 / 131088 bytes classified; 2 bytes unknown).
141 regions with evidence. Header 16 Data. PRG 8 KiB bank counts follow. Each of eight CHR 8 KiB banks has 8192 Image bytes and zero Code or unknown bytes.

Bank | Code | Data | Unknown
---|---:|---:|---:
0 | 6497 | 1695 | 0
1 | 4463 | 3729 | 0
2 | 6456 | 1735 | 1
3 | 6860 | 1331 | 1
4 | 1925 | 6267 | 0
5 | 1262 | 6930 | 0
6 | 1049 | 7143 | 0
7 | 0 | 8192 | 0

Totals 28512 Code, 37038 Data, 65536 Image.
$50C3–$50C3 $6B4D–$6B4D 

## Pass 003 · Manual exception

[Round 3 counts, authorization and verification](progress.md#round-3--pass-003-disassembly-handoff). Only file $50C3 and $6B4D changed, one byte each in PRG banks 2 and 3. Manual generic Data under explicit user batch exception. Possible RTS roles remain unresolved per [round 2](redirect/r2/review.md). No further investigation or lead changes. Zero unknown across all banks. [Verified rebuild](pass-003-verification.json) byte-identical.
