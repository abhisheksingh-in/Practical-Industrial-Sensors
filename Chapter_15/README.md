# Chapter 15 · Industrial communication protocols

Decode recorded values using the register map, then follow units, quality and timestamps through the gateway. No live network access is required.

[All chapters](../README.md)

| Experiment | Input | Result | Output |
| --- | --- | --- | --- |
| [15.1 Interpreting a signed register](15_01.py) | Raw word | Signed value | [Compare](15_01_output.txt) |
| [15.2 Address conventions](15_02.py) | Listed reference | Offset | [Compare](15_02_output.txt) |
| [15.3 Scaling a raw count](15_03.py) | Raw value | Pressure (bar) | [Compare](15_03_output.txt) |
| [15.4 A polling cycle consumes time](15_04.py) | Devices | Cycle (ms) | [Compare](15_04_output.txt) |
| [15.5 The age of a measurement](15_05.py) | Receipt delay (s) | Age at use (s) | [Compare](15_05_output.txt) |

## Workshop

[Rebuilding a floating-point value](15_06.py) · [Expected output](15_06_output.txt)

Run from the repository root with `python Chapter_15/15_06.py`.
