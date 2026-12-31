# Chapter 14 · Functional safety sensors

Learn what evidence belongs to a safety function. All calculations in this chapter concern fictional records. They cannot select, implement or validate a safeguard.

[All chapters](../README.md)

| Experiment | Input | Result | Output |
| --- | --- | --- | --- |
| [14.1 Following the complete function](14_01.py) | Missing records | Reviewed (%) | [Compare](14_01_output.txt) |
| [14.2 Light curtains and incomplete traces](14_02.py) | Trace length (ms) | Unseen time (ms) | [Compare](14_02_output.txt) |
| [14.3 Clock alignment in event reviews](14_03.py) | Clock offset (ms) | Apparent gap (ms) | [Compare](14_03_output.txt) |
| [14.4 Common dependencies](14_04.py) | Records per source | Affected records | [Compare](14_04_output.txt) |
| [14.5 Proof-test documentation](14_05.py) | Open reports | Closed reports | [Compare](14_05_output.txt) |

## Workshop

[Reviewing a safety evidence register](14_06.py) · [Expected output](14_06_output.txt)

Run from the repository root with `python Chapter_14/14_06.py`.
