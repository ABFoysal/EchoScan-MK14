# EchoScan-MK14 · Ultrasonic sweep scanner

A servo sweeps a transducer through 150°. A polar display shows the most recent valid distance at each bearing.

**Arduino Uno · HC-SR04 · Python**

![Synthetic replay of the viewer. Empty bearings represent missing echoes.](Results/demo.png)

*Synthetic replay of the viewer. Empty bearings represent missing echoes.*

## Results

Host tests exercise forward and reverse sweeps, median filtering and invalid returns. A missing echo clears its bearing. A sequence gap clears the stale sweep instead of combining unrelated scans.

![D4 triggers a pulse, D2 reads its duration and D9 commands the servo.](Hardware/schematic.svg)

*D4 triggers a pulse, D2 reads its duration and D9 commands the servo.*

## Key specifications

| Parameter | Design basis |
|---|---|
| Travel | 15° to 165° in 3° steps |
| Range gate | 20–4,000 mm, 25 ms timeout |
| Servo supply | Separate regulated 5 V, shared ground |
| Sampling | 50 ms settling, three echoes at least 65 ms apart |

## Working principle

The estimate is distance = 343 m/s × echo time / 2. A 1 µs increment corresponds to 0.172 mm of range, while a 3° step spans about 52 mm laterally at 1 m. The median rejects one outlier among three valid readings. A separate servo supply limits disturbances on the logic rail.

## Engineering files

[Scanner](Firmware/src/) · [Wiring](Hardware/schematic.svg) · [Parts](Hardware/bom.csv) · [Viewer](Tools/radar.py) · [Build log](Results/build.log)

[Build configuration](Firmware/platformio.ini) · [Host tests](Tests/) · [wiring and test procedure](Hardware/commissioning.md)

[Reproduction instructions](Docs/reproduce.md) · [Automated checks](.github/workflows/checks.yml)

## Verification and limitations

An earlier Arduino prototype was built. The reconstruction compiled for AVR and passed host checks. The plot is synthetic. Beam width, temperature, servo backlash and target tilt limit accuracy.
