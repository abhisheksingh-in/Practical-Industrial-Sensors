# Chapter 2 · Signal conditioning and interfacing

Work backwards from the converter range. Budget for wanted signal, offset and disturbance before selecting gain or applying a filter.

[All chapters](../README.md)

| Experiment | Input | Result | Output |
| --- | --- | --- | --- |
| [2.1 Loading a voltage source](02_01.py) | Input (kΩ) | Readout (V) | [Compare](02_01_output.txt) |
| [2.2 Gain and room for peaks](02_02.py) | Bridge (mV) | Output (V) | [Compare](02_02_output.txt) |
| [2.3 Finite common-mode rejection](02_03.py) | Common (V) | Equivalent (µV) | [Compare](02_03_output.txt) |
| [2.4 Choosing a filter corner](02_04.py) | Frequency (Hz) | Amplitude ratio | [Compare](02_04_output.txt) |
| [2.5 When high frequencies look slow](02_05.py) | Input (Hz) | Apparent (Hz) | [Compare](02_05_output.txt) |

## Workshop

[A converter that hides overload](02_06.py) · [Expected output](02_06_output.txt)

Run from the repository root with `python Chapter_02/02_06.py`.
