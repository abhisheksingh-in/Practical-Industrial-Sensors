# Chapter 19 · Commissioning and troubleshooting

Build a chain of evidence across physical, electrical and software boundaries. Use recorded test points to locate the earliest unexplained discrepancy.

[All chapters](../README.md)

| Experiment | Input | Result | Output |
| --- | --- | --- | --- |
| [19.1 Predicting the raw input](19_01.py) | Reference (%) | Expected (mA) | [Compare](19_01_output.txt) |
| [19.2 Recognizing a span error](19_02.py) | Reference (%) | Residual (points) | [Compare](19_02_output.txt) |
| [19.3 Finding an unintended square root](19_03.py) | Actual (%) | Shown (%) | [Compare](19_03_output.txt) |
| [19.4 Waiting for stabilization](19_04.py) | Wait (s) | Remaining (%) | [Compare](19_04_output.txt) |
| [19.5 Historians can discard changes](19_05.py) | Departure (units) | Recorded flag | [Compare](19_05_output.txt) |

## Workshop

[Locating the first bad conversion](19_06.py) · [Expected output](19_06_output.txt)

Run from the repository root with `python Chapter_19/19_06.py`.
