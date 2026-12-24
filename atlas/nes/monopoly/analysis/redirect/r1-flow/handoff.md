# Round 1 redirect • completed

Input pass-001 bdc8b2d8d6db97163bd1759c2bb9fe00e4f43b69ce116da31ba3e3e6224a9ea8,
commentary/source/game.asm e784597209d9c20b2e54f8431c41c13b60e4cf4eef733ddea0f5306fbff681c5.
[Plan](plan.md), [test](test.py), [results](results.txt). Run from root with
PYTHONPATH=analysis python3 analysis/redirect/r1-flow/test.py against input state.
Intervals are half-open physical including header. Selection n means [2n,2n+1,14,15].
All proposals Static. Accepted changes zero. Exact unknown complement [] across
header, PRG and CHR by sorted state adjacency. No new reachability claims.

## R1-C1 • replace five bytes of code with data

Selection 2 region 66. GetCardAction doubles deck base plus index. Words at
$83D7 and $83E5 select $82AE, $83E9 selects $82B7. LDA #3 forces BNE $82B9.
Utility LDA #0 begins at $82B7. No direct incoming transfers to [0x82c2,0x82c7),
local word hits only the two read operands, no accepted PC there in three context
sets. Linear branch fallthrough caused the ORA pair. $F6=3 reloads X for each
candidate modulo 40. CMP $82B2,X at $82D4 and DEX/BPL scan 3 through 0, exactly
35,25,15,5. X=0 on utility entry selects comparisons 12 and 28 instead.
$82E4 BIT $82B6 tests $40 after reading owned $039D,X. Mortgage or self skips
override, otherwise $0495 gets FF for rail, FE for utility. ApplyCardMove tests
FE for reroll and LookupDeedAmount uses FE for tenfold dice, FF with $90 for
double station rent. No further missing handlers. Preserve both code fragments.

## R1-PRESET • split structured display lists from banked audio

PlayCompressedSample copies six fields then a pointer. InitializeApu preserves Y=0.
The negative byte count increments before reading so length N consumes N−1
source bytes for both modes. Results show header address and physical header,
payload start, exclusive read end and nominal end. Selection 4 scene and four
BoardSampleColumns targets all mode 7. $9AF7/$9AFF share a suffix, the latter
starting 2698 bytes later. Last nominal end 81719 leaves 63 zeros before high
stub. Selection 6 release then auction mode 5 at 105804 and 108812. Nominal
ends meet following headers or records, but final nominal bytes need no assertion
of playback. No evidence for changing classification of audio itself.

Selection 6 [111945,112233) CPU $B539..B658 is nine 32-byte PPU lists.
Selection 5 $B41B pointers, ChoosePreset AND 7 and explicit 8 feed QueuePresetLabel.
TransferPresetDisplay in selection 6 uses AdvanceVideoList and UploadVideoList.
Each destination $22C4, length 24, payload (0 blank, 11–36 letters, $26 apostrophe),
FFFF stop, 0000 clears pending. All nine texts in results. LoadPreparedGame
independently computes $B659 + 32*i. Recommend named Data PresetNameLists
with text payloads distinguished from framing. Correct AuctionSample extent
and outdated comment near source line 14187. No need to assume contiguous samples
based on visual similarity.

## Independent checks and stopping reasons

All eight tails have vector words C005 FF70 C000, EA 40 and aligned high code
through FFF8, only wait count at FF82 differs. High [?, ?,2n,2n+1] reads at
FF72 are MMC1 read-modify-write reset operations. Test prints these under
low equivalents BF72 for replica banks due to m1.cpu. No low identity follows.
No local direct edge missing a decoded start. Other forced skip FDC8 has X/Y
C8 FD stored via FDF1, and FDCB direct entry. Other code reads are biased
bases. 0:858E and 5:A630 reject zero, 0:8763 uses incremented purchaseCount
1–5 under negative hold (896D purchase path), DD15/DD1A start Y=2,
E9CE/E9D3 use doubled nonzero request. Retain current instruction boundaries.
No evidence that shared score bytes invalidate handler words. Exact weight
meanings, individual sprite poses and phrase lengths have little bearing on
remaining boundaries, no new competing code paths or discriminating tests.
Reviewed scenarios including construction, competing buyer and timer result.
No missing stage or boss milestone, no need to force random deck choices for
static structure. No deferred actionable avenue beyond two proposals.
Disk free 22 GiB, scratch 360 KiB at both checks.
