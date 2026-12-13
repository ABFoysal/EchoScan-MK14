# EchoScan-MK14

**Ultrasonic radar scanner**

Arduino Uno, HC-SR04 and servo scanning with Python visualization.

![Project output](demo.png)

Synthetic display; AVR build passed. Hardware accuracy unmeasured.

## Project files

[Firmware](src/) · [Circuit](schematic.svg) · [Viewer](radar.py) · [Build log](build.log)

<details>
<summary>Technical notes and reproduction instructions</summary>

Abul Bashar Foysal · Ultrasonic polar scanner · Reconstructed design

![Synthetic data](demo.png)

## Wiring and power
![Circuit](schematic.svg)

Power the Uno by USB. Use an independent regulated 5 V, 2 A servo supply with a common ground and 470 µF plus 100 nF at the servo. Keep positive rails separate. The 2 A allowance is a design target. Check actual stall draw, ground bounce and minimum rail voltage during reversals. The capacitor alone drops about 0.21 V for an assumed 1 A, 100 µs transient before ESR. Mount the transducer centered over the shaft. Verify unobstructed travel with the horn removed first.

## Operation
Build with PlatformIO using `pio run`. Upload with `pio run -t upload`. Install matplotlib and pyserial, then run `python radar.py COM4` with your port. Use `python radar.py --demo` for parser checks and the synthetic plot. The display stores one range per angle. A missing echo removes the prior value at that angle. A sequence gap or an interval over one second clears the sweep on the next valid frame. Zero means missing echo.

Each ASCII record is E1,sequence,uptime_ms,angle_deg,range_mm followed by * and a two-digit XOR of the preceding ASCII bytes, then CRLF. Sequence wraps at 65536. D4 triggers and D2 measures pulse width with a 25 ms timeout. D9 commands 15–165° in 3° increments with 1–2 ms endpoints mapped over 180°. Actual angles depend on the servo. Allow 50 ms settling then take three readings spaced at least 65 ms apart. Reject a group if any echo falls outside 20–4000 mm, otherwise report its median. One 50-step traverse takes roughly 12.25–16 s plus overhead.

## Uncertainty and bench plan
Range equals echo time times 343 m/s divided by two. A 1 µs timing increment corresponds to 0.172 mm. A ±5 °C temperature change at an assumed 0.6 m/s per °C contributes about ±8.7 mm at 1 m. Half a scan step corresponds to 26 mm laterally at 1 m. Beam spread, servo backlash and target tilt can dominate. These are estimates. Collect 30 returns each at 0.25, 1 and 2 m against a flat normal target. Report missing fraction, mean bias and sample standard deviation. Compare forward and reverse angles against a protractor. No physical readings are available.

## Validation evidence

[Local build log](build.log). This revision has not been tested on physical hardware.

### Scan integrity

Each angle has one current observation. A zero echo clears that bearing, and a sequence discontinuity or a timestamp jump above one second clears the previous sweep. The parser handles wrapping sequence numbers and uptime. The native test covers the median permutations, echo limits and two complete sweeps. The viewer tests include a missing return on the reverse sweep.

## Source checks

Install Python 3.12 or later and a host GCC toolchain or Zig 0.14.1. Install dependencies with `python -m pip install -r requirements.txt`. Run `python verify.py` in this directory. The [GitHub workflow](.github/workflows/checks.yml) runs the same host checks. Hardware verification is separate.

</details>
