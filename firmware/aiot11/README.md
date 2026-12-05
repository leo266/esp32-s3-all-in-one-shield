# opendot AIoT11 board review files

These are code-review files, not a standalone ESP-IDF project. Download the complete five-project source ZIP from Kit 11 Step 4.

The source selects five independent builds: Project 1 RGB DIN48; Project 2 servo signal14; Project 3 GC0308 camera conversation plus servo signal14; Project 4 ultrasonic TRIG48/ECHO46; Project 5 integrated RGB, servo14, DHT11 DATA3, camera and normal XiaoZhi dialogue. The shipped Project 5 image is the previously owner-tested `2.5.3-aiot11.3` factory binary. Source rebuilds use `2.5.3-aiot11.4`. GPIO0 remains BOOT/click-to-talk. LCD and audio pin assignments stay fixed.

Focused project builds are compile-verified; the physical COM9/owner-observed test history for the previous combined RGB and ultrasonic applications is recorded in `docs/validation.md`. Do not interpret a focused image's compile status as a separate on-device test.

License: inherited XiaoZhi MIT; third-party component licenses are included in the complete source archive.
