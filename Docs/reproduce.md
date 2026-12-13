# Reproduce the checks

[Project overview](../README.md)

Start in a disposable checkout at the repository root. Some examples regenerate tracked outputs.



Host tests use Python 3.12 and GCC or Zig 0.14.1. Install PlatformIO for the firmware build. The demo regenerates the synthetic example in Results.

```powershell
python -m pip install -r requirements.txt
python Tools/radar.py --demo
python Tests/verify.py
pio run -d Firmware
```

For live data, replace `--demo` with your serial port after uploading the firmware.
