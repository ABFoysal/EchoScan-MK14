# EchoScan-MK14 · Ultrasonic sweep scanner

A servo turns one ultrasonic transducer through a 150° arc. A Python viewer plots the latest valid return at each bearing.

## Hardware and software

Arduino Uno, HC-SR04, servo, PlatformIO, Python, Matplotlib and pyserial.

## Working principle

The Uno converts round-trip time to distance using 343 m/s. Each 3° step uses the median of three valid echoes. A missing return clears that bearing.

## System design

D4 triggers the sensor, D2 reads the echo and D9 drives the servo signal. Use separate positive supplies for USB and servo power with a shared ground. See [wiring and test procedure](Hardware/commissioning.md).

## Results

The synthetic replay shows how the viewer handles missing returns. A sequence gap clears stale bearings. A 3° step corresponds to about 52 mm between adjacent bearings at 1 m.

![Synthetic ultrasonic sweep in the Python viewer](Results/demo.png)

## Project files

[Scanner](Firmware/src/) · [Wiring](Hardware/schematic.svg) · [Parts](Hardware/bom.csv) · [Viewer](Tools/radar.py) · [Build log](Results/build.log)

## How to run

Host tests use Python 3.12 and GCC or Zig 0.14.1. Install PlatformIO for the firmware build. The demo regenerates the synthetic example in Results.

```powershell
python -m pip install -r requirements.txt
python Tools/radar.py --demo
python Tests/verify.py
pio run -d Firmware
```

For live data, replace `--demo` with your serial port after uploading the firmware.

## Validation status and limitations

Reconstructed design. Host tests cover both sweep directions, median order, echo limits and frame parsing. Servo backlash, beam width and temperature affect accuracy. No physical range measurements are included.

[Automated checks](.github/workflows/checks.yml) · [Tests](Tests/)
