# Chapter 11 · Machine vision and optical sensing

Budget spatial sampling, exposure and optical contrast separately. Use a small row of pixel values to see exactly how a threshold changes a dimensional result.

[All chapters](../README.md)

| Experiment | Input | Result | Output |
| --- | --- | --- | --- |
| [11.1 Sampling the field of view](11_01.py) | Field width (mm) | Scale (µm/pixel) | [Compare](11_01_output.txt) |
| [11.2 Movement during exposure](11_02.py) | Exposure (µs) | Blur (pixels) | [Compare](11_02_output.txt) |
| [11.3 Contrast against the background](11_03.py) | Dark region | Contrast | [Compare](11_03_output.txt) |
| [11.4 A threshold moves the edge](11_04.py) | Threshold | Dark pixels | [Compare](11_04_output.txt) |
| [11.5 Height changes apparent size](11_05.py) | Approach (mm) | Apparent (mm) | [Compare](11_05_output.txt) |

## Workshop

[Measuring a dark slot](11_06.py) · [Expected output](11_06_output.txt)

Run from the repository root with `python Chapter_11/11_06.py`.
