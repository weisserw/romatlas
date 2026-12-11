# Reference cooldown correction

Primary configured saved decodes: page-zero9A8B accepts callerA into RAM002F only when that byte is zero, returning zero when occupied.9A80 decrements002F on every eighth frame phase, while page-three ADDC uses it for body blinking. The equivalent9840 entry has the same gate. The actual bounded-counter adder is the separate9A98 entry operating on002E.

Corrected inherited PendingSound/QueueSoundIfEmpty naming to ReferenceCooldownTicks/BeginReferenceCooldown. Corrected newly authored FB33/FB3C/FB45 and attack-call prose that incorrectly described9A8B requests as bounded-counter increments: their arguments are cooldown durations, and responses occur only when the request is accepted. Preserved valid actor-collection comments using9A98. Current source, note files and review units are authoritative. No map/classification/byte change; fresh verification follows.
