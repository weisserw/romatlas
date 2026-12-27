# Round 1 commentary

Current-source readability complete. [Source](../../commentary/source/game.asm), [reading copy](../../commentary/reading-after.asm), [inventory](../../commentary/review.json), [verification](../../commentary/verification.json), [scope](../../commentary/progress.md) and [redirect questions](../../commentary/uncertainties.md) are local. Pass-001 frozen map and state hashes match the current files. Final verify passed byte-identically. No audit run.

All 1,055 regions reviewed, including eight explained unknowns. The 1,650 units split at physical evidence boundaries. See PasswordEditor at line 1239, InstallStartingMember at 1423, TickAudio at 4816, MatchContactRule at 7524, WeddingLoop at 9064, UnpackWithMasks at 13528, IntegrateActor at 15091 and ActorCallback at 21711. Shared RAM includes separate aliases for password tiles, walls, priority bits and duel state. Several item effects, script identities and packed formats remain uncertain.

The eight one-byte boundaries still require structural review. Both palette-toggle handlers tail-jump into the same queue flag setter. The other five RTS candidates similarly follow transfers, while resident $C084 is an RTI following a callable frame wait. The isolated bytes remain outside the decoded graph. The extra password comparison reads beyond text without displacing the supported save routine.

The analysis/c1 files are local pass-001 editing records, including the compact instruction viewer and source transforms. Do not run build.py over newer source or review, since it reconstructs the initial pass from frozen inputs. Carry edits by physical spans and dependencies. Keep the existing reviewed copy before any baseline change.
