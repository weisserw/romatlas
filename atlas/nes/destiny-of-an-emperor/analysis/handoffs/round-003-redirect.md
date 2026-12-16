# Round 3 redirect handoff (attempt r003-a)

**Status: TERMINAL (incomplete research, classification complete).** There are no supported
correction proposals and no ready leads. The redirect changed only research, lead and scenario
records. It resumed the interrupted r003-a attempt from its scratch (2026-12-04) and finished on
2026-12-06.

## Checkpoint identity
- Input: pass-003. maps/current.json = maps/pass-003.json = analysis/state.json sha256
  3c0aebbebe54743e273015494a7208c2ac00107740e64a5b6549c48f1de6711d. ROM sha256 c341bfb5...937d.
- Hashes are unchanged before and after this pass (analysis/redirect/r003-a/sha_before.txt and
  sha_after.txt). The toolkit, ROM, maps, state and commentary source were not touched. The
  configured binary is /root/romatlas/target/release/romatlas, last built 2026-10-28.
- Classification: 262160/262160 (Code 35319, Data 226841, Unknown 0, 2240 regions). Unknown complement: empty.
- Proposed bytes: 0. Accepted: 0.

## Findings (details and recipes in analysis/redirect/r003-a/notes.md)
1. **Soundness of the existing classification: no conflicts found.**
   - 432 code-to-data fall-throughs all follow jsr calls to the 13 inline-argument routines, with
     argument lengths that match each contract.
   - The 13 "jmp into Data" hits are the bank-tail ResetStub copies. The `inc $FFD9` resets MMC1, so
     the effective target is fixed $EFC9 Reset; this is a probe artifact.
   - All 35 bank-unresolved far calls land on an instruction start in at least one candidate bank.
   - 0 code-like runs were found hidden in Data.
   - All 1147 observed ROM reads inside Code are execution bus reads (operand, dummy and branch-target
     reads; TK-005).
   - 9123/9123 recorded fetches and 3518/3518 new r003 fetches are Code instruction starts.
   - All 40 RAM-code blocks decode and resume on Code.
2. **Static code without a caller.** orphans.py shows the only Static Code starts with no entry are
   L019 $C12C/$C217 and L012 $D55D (the other L012/L019 pieces have only coincidental raw words). No
   other uncalled code exists. An immediate-pair search for indirect entries is negative. L012/L019
   keep their Static classification, and their reachability is still unresolved.
3. **CHR uploads over-read the bank-tail ResetStub.** Bank 2 $B800 x$80 and bank 9 $BE00 x$1F read
   the stub and trailer into tiles $1FD8-$1FFF. The stub's Code role stays supported: it is identical
   in all 16 banks and follows the MMC1 reset contract. This is a commentary note only.
4. **L009 was stale `ready`; now `deferred`** (labels-only). Ten constant-source CHR upload extents
   were recorded (r003-a/chrsets.json). Computed-source sets need index domains.
5. **Gameplay (ordinary input, no RAM edits).** Two Zhuo-town interiors were entered: map $1B and
   map 5, the mother's house. TALK, CHECK and an NPC conversation ran there. The Static Field_Talk
   "no one there" path (14:$8027 jsr PrintMessageInline / .word $0001 / 14:$802C resume) is now
   Observed. Scenario: M-interior-r003a. Kept snapshots: r003-a/snap_town_door.json and
   snap_big_npc2.json.
6. **Live-screen text check.** The screen confirms $61 ', $62 , and $63 . (period). $EC prints a
   period and ends the message, which the commentary decoder omits. A space after "," and "." is shown
   that the decoder drops. These are commentary-only items: lead L021, deferred.

## Leads (analysis/leads.json, pass entry `round-003-redirect`)
- Added: L021 (deferred, commentary-only).
- Updated: L009 (ready -> deferred), L012 and L019 (attempt appended; still verified).
- Ready: none.

## Compact rejection review (evidence-policy.md)
For each item: the claim, the decisive evidence, what that evidence rules out, the strongest
competitor, and why no useful revised test remains.

- **Code/data soundness corrections** (any Code region that is really data, or Data hiding code)
  - Decisive evidence: soundness.json, readsincode explanation, covcheck/covnew, hiddencode.json,
    orphans.json.
  - What it rules out: every structural conflict class the map can express (target in data,
    straddle, unexplained read, fetch outside code, hidden code). Each candidate conflict resolved
    to a documented contract (inline args, MMC1 reset, TK-005 bus reads).
  - Strongest competitor: the reset-stub bytes as CHR tile data. They are dual-use, and Code is the
    primary role.
  - Result: there is nothing to propose.
- **L012/L019 reachability** (232 + 164 B Static code with no known caller)
  - Claim: the routines are reachable.
  - Decisive evidence: whole-ROM raw word / RTS-1 / $F8-$F9 / masked bank-13 search (r002-a);
    decoded-edge orphan scan; immediate pairs (r003-a). All negative.
  - What it rules out: direct, table, script-call and immediate-built indirect entries.
  - Strongest competitor: entry through SRAM-resident state or computed pointers during specific
    story events.
  - Why no test remains: the only discriminating test is a runtime watch in those events. That needs
    SRAM event state, which emulator.memory.write cannot set (TK-006, binary unchanged). Classification
    does not depend on it; the evidence is structural contract plus exact gap fill.
- **L020 filler origin and $E9A0 BF 6B role**
  - Decisive evidence: no operand, branch, raw-word, descriptor-pointer or fetch reference (r002-a,
    r003-a e9a0.py and pointer dump; the lowest WindowDescPtr is $E9A2).
  - What it rules out: any consumer in the ROM.
  - Strongest competitor: stale bytes from the toolchain or padding. No ROM-internal evidence could
    discriminate this.
  - Result: they stay generic Data. This is a meaning question, not a classification question.
- **L009 tile-set labels**
  - Constant extents are recorded.
  - Missing fact: index domains for computed sources.
  - Why deferred: labels-only, and the editorial audit is accepted.
- **Remaining semantic doubts**
  - Doubts: UnreadVarA9, MapStateFlags+5, map ids/names, MapNpcFlags bits, GeneralFlags $90/$98,
    and ScrollX/ScrollY naming.
  - Status: commentary uncertainties with no classification effect.
  - The flags live in SRAM (TK-006).
  - ScrollX/ScrollY could be settled by a single frame comparison during horizontal scrolling. This
    is commentary-only and was not run, because it would not change any classification or lead.

## Deferred avenues with reasons
- **Shop/inn menu.** Interiors are now reachable, but the shopkeeper NPC location needs the bank-12
  NPC list by map. Shop/Inn code already has a structural Static classification, so diminishing
  value.
- **Level-up, tactics and ending by natural state.** These need SRAM writes (TK-006). The ending was
  already visited artificially (M-ending-r002a).
- **L021/L009 editorial items.** These are for any future commentary pass. They do not justify a
  disassembly cycle on their own.

## Disk
r003-a scratch is about 16 MB. Deleted: store_copy.json, 10 superseded snapshots and uncited frames.
The serve/proxy processes from the interrupted start were stopped. Free disk: about 28 GB.
