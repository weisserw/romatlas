# Round001 redirect findings and independent review recipe

Input: pass-001-disassembly; 29,045 classified,233,115 unknown. Source SHA
b0f1285c4c1af288d13c787084d135b52fe3ed67d34b598afb7cb4e8bb993e00.
No ROM, map, state, source or toolkit changes. All evidence local.

The coherent batch is `proposals.json`:592 exact subclaims,165,317 previously
unknown union bytes (140,502 Data;24,815 conditional Code candidates), plus
correction of seven previously classified Code bytes. These are proposals, not
accepted annotations. Existing-map Code overlaps are exactly C001: [32990,32991)
and [196809,196815). Proposed new Code/Data conflict count is zero.
`unknown-ledger.json` is the exact unchanged unknown complement split at physical
8KiB boundaries:323 records totaling233,115, with neighbors, CPU slots, effective
banks and evidence-linked dispositions. Bookkeeping records are not indivisible claims.

## Primary structural arguments

C001 / L09: loader operands at bank1 8022/8027 and bank6 800D/8012 consume
little-endian pointer words. Entire bounded prefixes form terminated six-byte
count/mode/source/PPU lists. First record and next established routine independently
constrain pointer/list boundaries: bank1 80CE..80F2 /80F2..81ED;
bank6 80B9..80C3 /80C3..8110. Bank1 slot11 points to RAM058F and is not claimed
a ROM list. Bank4 analogous service8135 identifies81E8..8202 /8202..8569.
Existing overlap Code came solely from source-high-wrap fallthrough. All ROM-backed
record source intervals stop before bank wrap; no direct entry into overlapped
words is established. Strongest competitor is deliberately dual-use trap code.
Its only supported role is still the independently constrained pointer data;
legal branch/KIL decoding under an unsupported wrap state does not add a code
contract. Correct only the narrow existing overlap, retaining routine bodies.
`uploader-records-all.json` and commentary's original conflict artifacts are primary.

L07: random selection at bank0 98D4..98EB bounds groups0..58/entries0..19;
9978..99A3 assigns27groups to bank2,26 to bank3,6 to bank4. Three consumers
seek3*entry+1 slash delimiters, then copy through two more slash delimiters;
penultimate answer byte is copied to41 as correct letter. Their MSB-first tree
root is48; signed children encode nodes, leaves are nonnegative symbols. Both
initial trees exhaust all49nodes; bank4 uses the same98-byte tree layout.
`questions.py` reconstructs all59x20=1180 records, all correct lettersA/B/C,
consistent delimiter grammar and20 records per stream. Exact final bits/ceil-byte
bounds and independent pointer partitions agree. Last endpoints bank2 FF9C,
bank3 FDFD,bank4 FC8E remain separate from later code/fill. Eight one-byte zeros
between complete streams are proposed generic non-code, not a generator claim.
An initially too-short FF90 artificial ceiling failed only final bank2 stream;
extending to independent reset-veneer boundaryFFF0 resolves the complete record.
Sequential fallback may form group59; this remains a game-selector uncertainty,
not a rejection of the59 independently supported compressed streams or tree bytes.
Do not claim universal selector exclusion, natural use of every record, or original
compression algorithm reproduction. See `question-records.json`.

L11:54704 pattern payload bytes follow from source/count16 semantics and explicit
PPU destinations. All source extents remain in their asserted bank. There are zero
existing/candidate code overlaps. Mode1 reverses bits using FE00; most records use
mode0. Banks1/4/6 each have an exact256-entry reverse8 table atFE00..FF00.
Independent consumer semantics and full-function agreement support these tables;
no execution of all indices required. Bank4 graphics8569..DFC9 ends exactly at
its first question stream. `graphics-payloads-all.json` preserves every record,
source/destination count and merged physical union; do not label unrelated gaps.

L10: four explicit copy loops establish119/174/203/119-byte origins. RAM-alias
decodes end exactly onRTS. Snapshot comparisons either match fully or differ in
the source operand pairs patched by known preparers. Bank5 or arbitrary RAM
execution cannot establish these origins; the actual copy contracts do. Prefer
Data with machine-code-template explanation unless uploaded Code views are
independently validated. `templates-all.json` lists four exact extents and comparisons.

L12: bank1 tile-plane arrays have10 source words,10 PPU words,10 count bytes;
next installer83A8 bounds the array endpoint independently. Complete variants
including previously missing mode5 tail consume at least8*count source bytes.
Mode6 consumes16*count, so only the common minimum is proposed without a specific
mode/source pair. This establishes source spans9D7E..A096 andF686..F886,
with independently meeting graphics boundaries.

L13: bank7 shape pointer prefix has105 words including16 reservedFFFF values,
79 unique packets;76 adjacent packet pairs and no overlaps. Bank5 separate
low/high bases delimit250-byte arrays, first pointed packetD111 independently
bounds the high array;222 unique packets have217 adjacent pairs. Each consumer
reads2 origins then(tile,x,y,attribute) quadruples until tile0; all selected fields
satisfy the attribute bit constraints. Two bank5 packet aliases overlap only at
shared origin/tail bytes; these are not code conflicts and do not invalidate
individually valid packet slices. No inter-packet gaps are inferred data. See
`metasprites.json` and `metasprites-bank5.json`; all packet extents are explicit.

L14: eight source pointers and row width/height bytes at97E8/9800/9808 constrain
row-major obstacle maps. Consumer9740 bounds fine column bywidth, advances by
width per row and decrementsheight. The8 matrices concatenate81CB..8731 exactly,
independent of pointer index order. Five-color palette records and dimension/
row-offset arrays are bounded by the eight obstacle-ID domain. Leave97E4..97E6
unresolved; do not convert the whole original84-byte gap. `obstacle-column-geometry.json`.

## Code review and connected stopping points

L08 includes all22 bank0 NMI entries,33 name/difficulty menu words,7 pose words,
all result secondary table entries,12 initialized physical/tossup routes, all8
bank6 NMI handlers, both bank7 main handlers, four animation cases and all47
nonzero secondary slots of the8 obstacle-kind dispatchers. The secondary state
writers increment0669,X or setFF terminal; indexed state0 is a null pointer but
the primary dispatcher gates zero/negative/FF before selecting active handlers.
Followed common helpers and associated column, sprite and upload assets rather
than stopping at the original root addresses.

Final read-only graphs finish without instruction budget exhaustion:
- bank0 `closure-results-bank0.json`:7319 instructions,11288 unknown candidate bytes;
- bank1 `closure-combined-bank1.json`:646,185;
- bank4 uploader `closure-combined-bank4.json`:92,179;
- bank5 emitter `closure-metasprites-bank5.json`:222,102;
- bank6 `closure-combined-bank6.json`:4343,8300;
- bank7 `closure-obstacles-bank7.json`:3144,4116 before flash-byte exclusion.
Question bodies are separately bounded in banks2/3/4.

These graphs deliberately save ordinary call continuation hypotheses for
independent disassembly review. A direct callee and plausible decoded continuation
alone do not discharge an exceptional non-returning/banked-call contract. Inspect
`calls` and `frontiers` at the exact sites; use known FFD0 restore-to-Y mechanics
only when A/X/Y arguments and returned PRG bank are supported. Do not blindly
annotate graph unions. Mapper-write frontiers lack a supported continuation in the
new bank unless the literal write preserves current PRG bank (bank0 CB27 selects10).
Indirect frontiers covered by explicit reviewed tables have their handler proposals
included; they are not a request to rediscover the same table next round.

The bank7 BRK atA697 is specifically excluded: A693 loads20 and A695 BNE must
branch toA690, so linear fallthrough is infeasible. The emitter actually reads
A697,Y for Y0/1, proving the two flash bytes. This local counterexample to unpruned
static successor traversal does not reject the surrounding returning routine.
No unofficial decoding barriers or hidden inline operands were otherwise found
in these connected graphs, but normal-return contracts remain a review condition.

Useful continuations stop here for actual reasons:
- A/X/Y-dependent banked service sites without retained literal arguments need
  source/returned-bank contracts; no unconditional cross-bank target is proposed.
  Known direct menu/challenge/course services were already followed in this batch.
- Group59 from sequential question fallback lacks a valid compressed pointer
  contract and could select tree bytes as a pointer. Do not synthesize arbitrary
  states to claim a60th stream;59 streams already close the bounded random domain.
- Additional mode6-only source-plane suffixes require a supported mode/source
  pair; every common8*count prefix and other record-backed graphics extent is included.
- RAM058F graphics records are generated state; no immutable ROM origin for their
  complete dynamic layout is established. Their pointer word is data, not extra ROM code.
- Uncovered audio command/instrument and graphics gaps have no specific bounded
  candidate established by this pass's consumers. A stream operand-length/end
  contract or another source/copy extent must discriminate their boundaries;
  neither pointer-looking values nor unexecuted bytes supply it. Residual ledger
  keeps them unknown rather than converting whole banks or pursuing arbitrary states.

No promising identified connected handler/record batch was reserved merely for an
independent round. This is a ready combined proposal handoff, not terminal research
exhaustion and not an assertion that every residual range has been experimented on.

## Runtime correction and broad milestones

R001-L05's old result was overbroad. Saved physicalretry-1 already has05F1=4,
052F=1,1D=167: physical acceptance succeeded. Unpatched replay later holds
substate2/delay109; a source-backed1D=FF patch executes the A50C wrap and ordinary
BBEB/BD87 initialization. `physical-timer-plan.json` reaches a distinct spaghetti
SPEED/ANGLE minigame, acceptsStart and exercises A/right. Actual fetch checkpoints
are saved separately from untraced waits. First full-trace180-frame wait timed out;
revised untraced waits plus1frame checkpoints avoid the instrumentation overhead.

The last-flag producerA48C..A4B5 supports a synthetic completion shortcut. First
course-success recipe inherits056A=1 and showsTIME'S UP; its rejection is retained.
Corrected `course-win-plan.json` clears056A and sets live timer20/1, then applies
explicit final-result/index/flag effects. Captures showWELL DONE thenDOUBLE DARE
PRIZES with eight prize icons. These are artificial visits; no actual obstacle
clear or naturally earned prize is claimed. All RAM patches, button reassertions,
per-call budgets and extra one-frame checkpoint steps are recorded in plans and
scenarios.json. No registers or ROM bytes were patched.

No new toolkit findings. NES-001 buttons-array workaround remains active;
configured binary unchanged. Final source editorial/archive work remains pending.

Final integrity refinement: a stronger, unnecessary assertion that every inter-record field is empty failed twice. Exact decoded exceptions are two spaces before bank2 stream5 record13 and bank4 stream2 record10; see question-integrity-exceptions.json. The actual consumer skips arbitrary non-slash symbols while seeking delimiters, so these unused spaces satisfy its contract. All1180 records, correct letters, final bit/byte extents and proposed roles remain unchanged. No proposal or map change; failed assertion preserved in that artifact.
