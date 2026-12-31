# Chapter 9 · Proximity and presence detection

Separate target physics from signal timing. Account for material, approach, pulse width and the device that receives each transition.

[All chapters](../README.md)

| Experiment | Input | Result | Output |
| --- | --- | --- | --- |
| [9.1 Inductive sensing distance](09_01.py) | Material factor | Reach (mm) | [Compare](09_01_output.txt) |
| [9.2 Capacitance and a changing gap](09_02.py) | Spacing (mm) | Capacitance (pF) | [Compare](09_02_output.txt) |
| [9.3 Optical margin under contamination](09_03.py) | Loss (%) | Signal ratio | [Compare](09_03_output.txt) |
| [9.4 How long is the pulse?](09_04.py) | Speed (m/s) | Pulse (ms) | [Compare](09_04_output.txt) |
| [9.5 The release point and chatter](09_05.py) | Hysteresis (mm) | Release gap (mm) | [Compare](09_05_output.txt) |

## Workshop

[A missed cap between scans](09_06.py) · [Expected output](09_06_output.txt)

Run from the repository root with `python Chapter_09/09_06.py`.
