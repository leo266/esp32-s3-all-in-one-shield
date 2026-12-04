# opendot AIoT11 board review files

These files are for code review. Build the complete dual-firmware source ZIP linked from the Kit 11 Step 4 page; this directory alone is not a standalone ESP-IDF project.

Version 2.5.3-aiot11.3 has two named builds: gotry-shield-aiot11-rgb and gotry-shield-aiot11-ultrasonic. Both retain BOOT0, voice/vision, servo14 and DHT11 DATA3. RGB uses strip DIN48; ultrasonic uses TRIG48/ECHO46 and disables strip tools. All supplied peripherals use Shield 3V3/common ground in the tested setup; ECHO is direct on the supplied 3.3-5 V-compatible module.

LCD SCL19/MOSI20/RST21/DC47/CS45/BL38 and audio microphone1/2/42, amplifier41/40/39 are unchanged. UART0 is enabled; automatic RGB status driving is disabled. RGB profile pixel0 also drives the onboard LED. The integration patch records board selection, Kconfig, version and build/flash scripts relative to the original 2.5.3 customer project. Both profiles were exercised on COM9 with operator observations recorded in docs/validation.md.

License: inherited XiaoZhi MIT; third-party component licenses are preserved in the full archive.
