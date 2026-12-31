# Chapter 10 · Position, displacement and speed

Follow motion through the mechanical transmission. Determine which movements an encoder can observe and when a second measurement on the load is needed.

[All chapters](../README.md)

| Experiment | Input | Result | Output |
| --- | --- | --- | --- |
| [10.1 Decoding quadrature](10_01.py) | Shaft angle (°) | Counts | [Compare](10_01_output.txt) |
| [10.2 Converting rotation to travel](10_02.py) | Counts | Travel (mm) | [Compare](10_02_output.txt) |
| [10.3 Speed from a counting window](10_03.py) | Window (ms) | Step (rpm) | [Compare](10_03_output.txt) |
| [10.4 Differential transformer displacement](10_04.py) | Offset (mm) | Signal (V) | [Compare](10_04_output.txt) |
| [10.5 Backlash after a reversal](10_05.py) | Reverse travel (mm) | Slide motion (mm) | [Compare](10_05_output.txt) |

## Workshop

[Following a counter across zero](10_06.py) · [Expected output](10_06_output.txt)

Run from the repository root with `python Chapter_10/10_06.py`.
