# Overlord · pass-003 classification exception

The user explicitly authorized a batch exception to structural proof for the
exact five physical gaps in pass-002. File offsets include the 16-byte header.
The internal store and exported map matched before annotation. The complete
decimal list of offset and length pairs was
`[[192553,1],[230342,1],[238980,1],[253841,1],[259064,1]]`.

Each byte is $60. It could encode a spare return or serve as a separator.
The [exit review](redirect/r1-exits/review.md) and [boundary review](redirect/r2-boundaries/review.md)
found no entry or data use that distinguishes these roles. The user authorized
map.annotate as generic Data with unknown meaning and Manual provenance.
Confidence is zero. The exception supplies no evidence of execution or intent.

|Region|File offset|8 KiB PRG bank|Control flow|
|---:|---:|---:|---|
|398|192553|23|The accent branch skips the byte.|
|399|230342|28|Both trail paths share the preceding return.|
|400|238980|29|The ship count returns before the separate planet scan.|
|401|253841|30|The RAM uploader returns directly to its caller.|
|402|259064|31|The loss stream returns before the separate victory entry.|

## Final coverage

All 397 earlier regions remain unchanged. Evidence covers 262,155 bytes.
The five manual assignments bring mapped coverage to 262,160 bytes.
Data below includes text and excludes the separate Manual column.
See [progress](progress.md) for verification and [commentary](../commentary/uncertainties.md)
for remaining semantic questions.

|Physical bank|Code|Evidence-backed data|Manual Data|Unknown|
|---:|---:|---:|---:|---:|
|Header|0|16|0|0|
|0|12|8180|0|0|
|1|2829|5363|0|0|
|2|253|7939|0|0|
|3|1074|7118|0|0|
|4|373|7819|0|0|
|5|206|7986|0|0|
|6|216|7976|0|0|
|7|137|8055|0|0|
|8|0|8192|0|0|
|9|1338|6854|0|0|
|10|0|8192|0|0|
|11|845|7347|0|0|
|12|0|8192|0|0|
|13|64|8128|0|0|
|14|223|7969|0|0|
|15|145|8047|0|0|
|16|1216|6976|0|0|
|17|1575|6617|0|0|
|18|0|8192|0|0|
|19|2033|6159|0|0|
|20|0|8192|0|0|
|21|64|8128|0|0|
|22|1695|6497|0|0|
|23|639|7552|1|0|
|24|262|7930|0|0|
|25|64|8128|0|0|
|26|3917|4275|0|0|
|27|562|7630|0|0|
|28|6756|1435|1|0|
|29|7620|571|1|0|
|30|7396|795|1|0|
|31|7361|830|1|0|
|Total|48875|213280|5|0|
