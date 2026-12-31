# Chapter 4 · Calibration and measurement uncertainty

Build a small calibration record that preserves the original observations, states a correction and makes the acceptance decision reproducible.

[All chapters](../README.md)

| Experiment | Input | Result | Output |
| --- | --- | --- | --- |
| [4.1 Calibration before adjustment](04_01.py) | Reference (°C) | Correction (°C) | [Compare](04_01_output.txt) |
| [4.2 Averages and independent scatter](04_02.py) | Replicates | Standard error (°C) | [Compare](04_02_output.txt) |
| [4.3 Resolution as an uncertainty source](04_03.py) | Increment (°C) | Standard u (°C) | [Compare](04_03_output.txt) |
| [4.4 Shared errors in a difference](04_04.py) | Correlation | Standard u (K) | [Compare](04_04_output.txt) |
| [4.5 Guarding a tolerance boundary](04_05.py) | Error (°C) | Margin (°C) | [Compare](04_05_output.txt) |

## Workshop

[A bath comparison at 50 °C](04_06.py) · [Expected output](04_06_output.txt)

Run from the repository root with `python Chapter_04/04_06.py`.
