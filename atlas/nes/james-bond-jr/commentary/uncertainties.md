# Remaining interpretations

Pass-002 resolves the earlier actor pair and all 32 gaps as static code. [Evidence and limitations](../analysis/d2/review.md) apply. No additional execution claims.

* Nine extra returns and two carry operations have matching surrounding patterns but lack established independent entries. The return after LoadRoomActors has particularly weak support because the preceding jump closes a loop. Reconsider if inline use or padding evidence emerges.
* The caller of JumpToDialSprite and selection of several actor variants remain unclear. MatchFloorContact and DispatchFloorContact establish the accepted values. Exact tile locations and natural occurrence remain open. Drift timing assumes a binary phase. A limit or movement result does not identify the actor type.
* FireOffsetShot proceeds with Y equal to $ff on exhaustion. UpdateRangeActor writes through Y even when TrySoundShot does not fire. Natural occurrence and intent are unclear. LocatePackedCell rotates a copy of the high byte through itself on the vertical path. The resulting row need not equal the expected pixel coordinate divided by sixteen.

Mechanical names reflect the main observed or statically inferred use. Actor types and individual equipment effects are often named for their motion or timing. Hit boxes and directional phases can reuse the same fields. The menu, map decoder, actor engine and encounter scripts share storage. Alternate names are selective. Packed map streams, music streams, exact sprite formats, quest-specific objectives and individual pattern assignments remain partly understood. The banked lookup constants describe CPU views under the associated calls. They do not change physical identity or establish natural selection.
