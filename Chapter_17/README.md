# Chapter 17 · Edge intelligence and predictive maintenance

Build an interpretable condition indicator, test it on future records and relate alerts to maintenance decisions. Distinguish anomaly detection from remaining-life prediction.

[All chapters](../README.md)

| Experiment | Input | Result | Output |
| --- | --- | --- | --- |
| [17.1 What the edge computer retains](17_01.py) | Channels | Raw (kB/s) | [Compare](17_01_output.txt) |
| [17.2 Correcting for operating load](17_02.py) | Load (%) | Expected RMS (mm/s) | [Compare](17_02_output.txt) |
| [17.3 A moving average remembers the past](17_03.py) | Samples since step | Filtered value | [Compare](17_03_output.txt) |
| [17.4 Precision when alerts are rare](17_04.py) | False alerts | Precision (%) | [Compare](17_04_output.txt) |
| [17.5 Economic value of early warning](17_05.py) | Useful warnings | Net value (INR) | [Compare](17_05_output.txt) |

## Workshop

[A time-ordered alert experiment](17_06.py) · [Expected output](17_06_output.txt)

Run from the repository root with `python Chapter_17/17_06.py`.
