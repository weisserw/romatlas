# Scene-record coordinate correction

Primary page-zero FAEF loads RAM0503 into sprite horizontal scratch02 and RAM0502 into vertical scratch03 before jumping to9ADC. FC6D subtracts referenceX/F7 from contact scratch00 and referenceY/F8 from scratch01, independently confirming the contact-axis order. FACA also compares0503 with referenceX. Therefore16-byte scene objects use0502=Y,0503=X, while six-byte transient records use0200=Y and0202=X.

The initial group4/5 prose had the scene axes reversed. Corrected scoped operand/field aliases, third-family horizontal bounds, motion/snap/companion descriptions and contact offsets; updated the corresponding notes/review units. This is a semantic correction, with no map/classification/byte change. One-shot historical edit scripts retain their original implementation and must not be rerun. Source and current note files are authoritative. Fresh verification follows the correction.
