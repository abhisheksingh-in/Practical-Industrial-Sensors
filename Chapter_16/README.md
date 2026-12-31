# Chapter 16 · Wireless sensor networks and IIoT

Budget energy, traffic, storage and freshness independently. Follow a reading from a wireless node through a gateway to an industrial Internet of Things application.

[All chapters](../README.md)

| Experiment | Input | Result | Output |
| --- | --- | --- | --- |
| [16.1 Duty cycle and battery current](16_01.py) | Period (s) | Mean (mA) | [Compare](16_01_output.txt) |
| [16.2 Payload versus traffic](16_02.py) | Nodes | Payload (kB/h) | [Compare](16_02_output.txt) |
| [16.3 Loss and repeated attempts](16_03.py) | Loss per try (%) | Residual loss (%) | [Compare](16_03_output.txt) |
| [16.4 Storage during a gateway outage](16_04.py) | Outage (h) | Buffer (KiB) | [Compare](16_04_output.txt) |
| [16.5 Duplicates and delivery semantics](16_05.py) | Repeats | Naive total (L) | [Compare](16_05_output.txt) |

## Workshop

[Replaying a gateway queue](16_06.py) · [Expected output](16_06_output.txt)

Run from the repository root with `python Chapter_16/16_06.py`.
