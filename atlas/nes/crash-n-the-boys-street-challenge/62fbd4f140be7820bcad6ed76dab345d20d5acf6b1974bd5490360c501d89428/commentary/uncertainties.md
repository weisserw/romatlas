# Current final acceptance scope

At pass-004, 15 bytes remain structurally unknown in six physical intervals:
53502/1, 76321/1, 96524/3, 121004/1, 123281/3 and 124471/6.
All current classified source has complete readability coverage. Historical counts
and proposed redirect questions below describe their dated rounds; they are not
current pending work. The latest rejection assessment is
analysis/redirect/r004-a/rejection-review.md. No useful next method was accepted
on unchanged premises. Semantic uncertainties below remain where not superseded;
this does not assert natural execution or full game compatibility.

# Round 001 semantic questions

- PRG00 sound driver: stream/channel mechanics are documented, but exact request numbers, command table coverage, music/effect identities, and the complete set of modulation formats remain unresolved. Unknown holes remain unknown.
- PRG02/03: camera-column generation, attribute quadrants and HUD transfer layouts are mechanical interpretations. Terrain nibble material names and precise actor identities are unresolved; symbols avoid inventing these meanings.
- PRG06..09: state transitions use pending/current/previous fields at $0504/$04D4/$04E4 plus slot index. Descriptive group names intentionally avoid assigning unsupported event/animation identities. Some pointer tables remain structurally unknown even where their consumers are understood.
- PRG07 $BD72..$BFA5 combines event state $51, flags $53, player status $031E/$031F, countdown $062B/$062C and camera pages. A bounded redirect should trace a clean finish/result transition rather than infer that these flags directly select season ending. This worker has not run redirect.
- PRG10/11 text: the PRG14 $CC24..$CCF7 engine selects PRG pair 5, reads the directory at CPU $8010 and queues character tiles. $F0..$FF dispatch inline control handlers; the classified $CD13 fragment stores a low nibble and enters wait state $85/$86. Individual message identities and unused encoded commands remain unresolved. Connected $CD27..$CE50 control handlers and numeric insertion directories are now classified and described. This is a concrete consumer for the existing directory/stream interpretation.
- PRG12/13 decision logic: position/distance bands, opponent-state gates, timed choice bytes and output control masks are described mechanically. Exact actor/state/action identities remain unresolved. The $8A8F threshold scanner is now classified, while other helper bodies in unknown gaps remain unresolved. Do not extend code classification through those gaps based on these comments.
- PRG14/15 raster timing and OAM projection are described from their arithmetic and register consumers. Visual event/layer names remain tentative; the IRQ delay loops and partial startup/interrupt paths must retain exact instruction timing and stack contracts.
- PRG15 $F8A8 bank-call restoration pops a saved low pointer byte but then executes LDA $28, leaving the current low byte in place. The source documents this exact behavior; a port should verify caller scratch expectations before assuming both bytes are restored. This is ROM behavior, not a toolkit defect.
- No classified readability ranges remain pending. The empty remaining-code-ranges.json records this; continuation-original-ranges.json preserves the interrupted frontier.

## Round 002 reconciled limits

All current classified source has readability coverage. The 62,111 residual unknown bytes retain literal emission and boundary notes; they are not a semantic backlog or evidence of code/data. Prior questions above remain historical except where explicitly updated.

- Sprite definitions now have a complete mechanically supported layout: 42 graphics-set pointers, 518 frame-pointer cells, 493 count/four-pointer records and exact counted tile/attribute/X/Y array domains. Set/pose identities remain unresolved.
- Sound command pointers cover 32 split low/high entries, note periods cover 65 paired cells, and 54 sound-header pointers precede the encoded payload. Exact stream/instrument segmentation and all legal selector domains are not inferred from these finite bounds.
- PRG12 $862A computes packed numeric subtraction with a four-byte lookup and returns $FF on underflow. The full lookup-selector domain is unresolved. PRG3 $BB4B contains three scene-state selectors, not code.
- Ending script/frame handlers and result identity permutations have mechanical names. Exact character, pose, award and scene identities remain tentative. Result lower-bank calls $BDE7/$BD95/$A815 stay numeric where effective lower slots are unknown.
- R002-RETURN-CONTEXT remains the existing concrete structural frontier: prove return/bank contracts for C0B4/C033/C0AE and establish actual result lower slots before local target discovery. Commentary adds no structural promotion or natural-reachability claim. Supporting source: fixed API aliases, Dialogue_requestState and Result_selectRoute/rotation handlers.
- The source preserves the existing $F8A8 low dispatch-pointer discrepancy. Random_step now names its indexed scratch base from the random-state bytes rather than misleadingly presenting X=$3B accesses as controller slots.

## Round003 bank7 mechanical limits

The auxiliary state/animation groups and paired updates are explained mechanically; exact game-event and pose names remain unresolved. GroupD reuses paired-action RAM for charge, outcome, timer and deficit. Its charge-recovery path clears the deficit before adding2, so that path leaves2 despite the encoded saturating-add sequence. Some default landing-state combinations repeat landing resolution and sound indefinitely; the source states the restricted local routes rather than claiming an unconditional handler return.

The outcome4 launch helper at PRG7 $B0A3 writes actor2 velocity/position fields, but its final integration uses the incoming X. Its current groupD caller at $B55D enters with X=0; the source preserves and explains this discrepancy. The displacement is exactly $2010-player0.X, with a high-byte<$07 gate. Its broader game purpose and whether this outcome occurs naturally are not established. No runtime injection is proposed merely to make it execute.

Bank7 summary selection compares five disjoint five-entry sums using six adjacent boundary values0/5/10/15/20/25; the sixth byte is the last exclusive end, not unused padding. Summary award identities and the timer-derived finish-record units remain unresolved.

## Round003 bank8 chain and actor limits

The chain origin/override routines ($8C98..$8E22) expose a wrapped phase feedback mechanism, but its physical model and the units of release adjustment $035D remain unresolved. The release calculation reads actor8 height fraction/low, not height low/high. Its horizontal speed clamp clears height-speed fraction; override decay tests a sum of bytes and increments nonzero override high even when positive. These are preserved mechanics, not corrected physics.

Auxiliary state groups have bounded local table domains. Camera retirement's four-frame selector requires graphics sets $12..$15 without a local bounds check. The two inline groups ($928F..$9375) save the primary animation cursor even when updating another actor; their animations loop via completion/cursor reset until camera retirement requests state0. Exact object identities remain unresolved. The source gives mechanical names and states the retained coordinates/fractions instead of assuming a full actor reset.

## Round003 bank9 arena mechanics

The arena states now expose resource cost/recovery, paired landing/contest, queued frame contact and fall/blink transitions. Exact move and parameter identities remain unresolved. Pair-reaction adjustment at A156 uses scratch18 both for an initial slot save and the clamp helper's horizontal-boundary result; post-clamp branches use the latter. State5 resource underflow at A61D calls the banked sound wrapper before its final resource store. The wrapper returns restored pair identity4 in A, so the resulting integer is4, while later partner/input tests can overwrite the earlier pending state. These are encoded mechanics, not proposed fixes. Physical76321 (CPU AA11) remains unknown and separate from the neighboring state updates.

## Round003 bank9 action and terrain limits

The 28-state action family and15-state auxiliary family are explained mechanically. Auxiliary state9 initializer at physical78733 / CPU B37D has an encoded JMP back to itself after installing motion fields; it does not reach its steady-state update. Natural selection of this state remains unresolved. Main animation cells22/23 and27 overlap stream payload rather than supplying valid pointers; states22/23 initialize directly into current3, while27 has a return-only update. The source retains these sparse domains without inventing a dense animation directory.

Contact-class frames originate from slotX-2, but C078 then selects primary0/1 by own depth for state/pose tests; those identities need not match. The four-frame contact column and seven-frame pose columns have no local guard for out-of-domain inputs. Action recovery/lift routines omit local timer increments and several linked-slot paths accept0; exact intended action/move identities remain unresolved. Terrain target probes use18 horizontal/depth/response columns and combine X+8/X-8 classifications; positive response codes1..6 are mechanically bounded but their scene meanings remain unresolved.

## Round003 bank13 mode random-pointer contract

At physical108865..108955 (CPU A931..A98B), modes2/3 load nearby rootA9AD into scratch2A/2B, then call bank12 CPU8A8F. The currently named bank12 helper reads a pointer directory through28/29, overwrites2A/2B and returns outcomeY0..4. The local entry does not initialize28/29. Inspected the entire local family, threshold/response data, helper and fixed event-pipeline caller; incoming28/29 provenance remains unresolved. Source explains exact behavior and avoids claiming the adjacent root is sufficient. A future bounded caller-context check could resolve the scratch-pointer contract; no structural change is implied.

Round003 batches72–73 correction: fixed-bank E6E6 (physical124662) is a sound-silencing frame wait: LDA $0047 at E6EB captures the counter; CMP $0047 at E6EE / BEQ E6EE waits for a different count, then RTS at E6F3. The separate E6F4 entry dispatches EventState through26 inline words. Earlier batch70/71 handoff wording conflated these entries. Event intro callers use the wait, not result progression. No map/classification change follows. Both loops and result dispatch require their own supported entry contracts; the wait requires interrupts to advance0047.
