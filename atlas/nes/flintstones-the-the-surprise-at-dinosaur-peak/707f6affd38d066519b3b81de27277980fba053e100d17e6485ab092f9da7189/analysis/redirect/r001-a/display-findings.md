# Presentation and display batch

Consumer82B3 in view8/9 uses8-byte descriptors8300..8358: stream pointer, display-bank byte, row-bank byte, two CHR selectors, palette, fill.88-byte end independently begins address-minus-one handler table8358..8368,8 entries; code starts8368.8297 dispatch mode0..7; resource-only descriptors8..10 must not be treated as extra dispatch entries. Mode6 is observed artificial ending presentation; source resources reuse mode4 pointer.

Each descriptor's transfer bank determines source identity: raw36→6/7, raw3A→10/11. display-streams.py reproduces FC2C/FC39/FC7B/FCA4/FCC9/FC DD..FD5F mechanics, not a presumed compression family. Explicit presets prevent unknown initial history. Every10 compressed references decodes exactly two destination records:32x30 bytes at2000 and8x8 at23C0 with stride8, then FF. Backward references are initialized and bounded within circular256byte buffer. Controls MSB-first; opcode<E0 copies2+(op>>5) bytes from distance(op&31)+1;E0..E7 repeats presetB;E8..EF increments preceding output;F0..FE repeats presetA,FF terminates. No original encoder inference.

Known bank6/7 resources independently show the same full record consistency as unknown bank11 streams, with distinct encoded extents. Proposed new specific containers95962..96291,96505..96754,96755..96959. Mode5 is direct uncompressed stream97100..97133: destination2289,width14,rows2,literal28bytes,FF terminator; display-normal.py follows FBB3 optional row/repeat semantics. All other referenced resource bytes already generic Data; schema can be refined without new classification.

Missing code129976..129987 restores Y/source pointer after referenced upload;130265..130285 increment-run continuation joinsFC6B. These exact code spans belong graph proposals. Consumers, full structure consistency, explicit origins, independent descriptor boundary and encoded consumption establish role/bounds; natural selection of every resource is not asserted.

Secondary raw bytes separating several compressed containers were not assigned specific pad/terminator roles. Later bank11-tail generic Data proposal covers them based positive non-code patterns; no semantic fill claim.
