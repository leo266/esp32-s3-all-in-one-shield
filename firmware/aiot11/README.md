# AIoT11 board review files

These board files are provided for convenient review. Build the complete source ZIP on the Downloads page; this directory alone is not a standalone project.

LCD, audio and camera interfaces are preserved. SG90=14, DHT11=3, HC-SR04 TRIG=43/ECHO=46 with divider, external WS2812 strip=48. UART logging and automatic onboard RGB status driving are disabled. The onboard RGB mirrors strip pixel 0.

The integration patch records Kconfig, CMake, version and build-entry changes relative to the original v2.5.3 customer package. License: inherited XiaoZhi MIT, with third-party component licenses preserved in the full archive.
