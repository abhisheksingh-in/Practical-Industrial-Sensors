# Chapter 12 · Analytical and environmental sensors

Distinguish changes in composition from temperature response, sampling delay and contamination. Treat every compensation coefficient as a testable assumption.

[All chapters](../README.md)

| Experiment | Input | Result | Output |
| --- | --- | --- | --- |
| [12.1 Reading a pH electrode](12_01.py) | pH | Potential (mV) | [Compare](12_01_output.txt) |
| [12.2 Why slope changes with temperature](12_02.py) | Temperature (°C) | Slope (mV/pH) | [Compare](12_02_output.txt) |
| [12.3 Conductivity at a reference condition](12_03.py) | Temperature (°C) | Raw (µS/cm) | [Compare](12_03_output.txt) |
| [12.4 Relative humidity in a warm cabinet](12_04.py) | Temperature (°C) | Relative RH (%) | [Compare](12_04_output.txt) |
| [12.5 Time spent in a sample line](12_05.py) | Rate (mL/min) | Delay (s) | [Compare](12_05_output.txt) |

## Workshop

[Is the rinse actually changing?](12_06.py) · [Expected output](12_06_output.txt)

Run from the repository root with `python Chapter_12/12_06.py`.
