# Practical Industrial Sensors

**From Field Transducers to Smart Factories** by **Abhishek Singh**

Run 100 short Python experiments and 20 workshops from the book. Each script has a matching text file with the expected console output. The examples use simulated data and run offline with Python 3.10 or newer. No hardware, extra packages or API keys are required.

## Try a 4–20 mA pressure transmitter

In GitHub, choose **Code → Download ZIP** and extract the archive. Open a terminal in the folder containing this README and run

```bash
python Chapter_03/03_01.py
```

In Spyder, open [03_01.py](Chapter_03/03_01.py) and press **F5**. Compare the result with the [expected output](Chapter_03/03_01_output.txt).

The left column is current in milliamperes. The right column is pressure in bar. At 12 mA the transmitter is halfway through its span, so a 0–12 bar instrument reads 6 bar. Try changing the upper range from 12 to 16 in the model. What should the midpoint be now?

## Find your chapter

Open a chapter for a guide to its examples, units and output files. Scripts 01–05 are the short experiments. Script 06 is the chapter workshop.

| Chapter | Topic | Workshop |
| --- | --- | --- |
| 01 | [Introduction to industrial sensing](Chapter_01/) | [Where did the missing mass go?](Chapter_01/01_06.py) |
| 02 | [Signal conditioning and interfacing](Chapter_02/) | [A converter that hides overload](Chapter_02/02_06.py) |
| 03 | [Industrial standard signals](Chapter_03/) | [A receiver with the wrong range](Chapter_03/03_06.py) |
| 04 | [Calibration and measurement uncertainty](Chapter_04/) | [A bath comparison at 50 °C](Chapter_04/04_06.py) |
| 05 | [Temperature sensors](Chapter_05/) | [Two probes during a heating cycle](Chapter_05/05_06.py) |
| 06 | [Pressure and force sensors](Chapter_06/) | [Comparing two filter runs](Chapter_06/06_06.py) |
| 07 | [Flow measurement](Chapter_07/) | [A historian with uneven timestamps](Chapter_07/07_06.py) |
| 08 | [Level and inventory measurement](Chapter_08/) | [Inventory from a vessel table](Chapter_08/08_06.py) |
| 09 | [Proximity and presence detection](Chapter_09/) | [A missed cap between scans](Chapter_09/09_06.py) |
| 10 | [Position, displacement and speed](Chapter_10/) | [Following a counter across zero](Chapter_10/10_06.py) |
| 11 | [Machine vision and optical sensing](Chapter_11/) | [Measuring a dark slot](Chapter_11/11_06.py) |
| 12 | [Analytical and environmental sensors](Chapter_12/) | [Is the rinse actually changing?](Chapter_12/12_06.py) |
| 13 | [Vibration and acoustic monitoring](Chapter_13/) | [Finding two tones without a package](Chapter_13/13_06.py) |
| 14 | [Functional safety sensors](Chapter_14/) | [Reviewing a safety evidence register](Chapter_14/14_06.py) |
| 15 | [Industrial communication protocols](Chapter_15/) | [Rebuilding a floating-point value](Chapter_15/15_06.py) |
| 16 | [Wireless sensor networks and IIoT](Chapter_16/) | [Replaying a gateway queue](Chapter_16/16_06.py) |
| 17 | [Edge intelligence and predictive maintenance](Chapter_17/) | [A time-ordered alert experiment](Chapter_17/17_06.py) |
| 18 | [Installation and environmental protection](Chapter_18/) | [Matching faults to wall temperature](Chapter_18/18_06.py) |
| 19 | [Commissioning and troubleshooting](Chapter_19/) | [Locating the first bad conversion](Chapter_19/19_06.py) |
| 20 | [Case studies in smart factories](Chapter_20/) | [Choosing one pilot for the next quarter](Chapter_20/20_06.py) |

## Use and safety

These are educational simulations. They do not operate equipment or validate industrial safeguards. Use the book for the assumptions and limits of each model.

The author's permission for the example scripts covers personal study, classroom teaching and internal evaluation. Keep the source attribution with shared teaching copies. This repository does not include the book manuscript.

## 📚 Get the Book

### Practical Industrial Sensors: From Field Transducers to Smart Factories

**Author: Abhishek Singh**

Explore industrial sensors, instrumentation, signal conditioning,
factory automation, IIoT, predictive maintenance and Industry 4.0
through practical examples and Python programming.

The complete book includes:

- 312 pages across 20 chapters
- 120 tested Python programs with outputs
- 100 technical graphs
- Practical industrial case studies
- Numerical exercises and worked solutions

This repository provides the companion Python source codes.
For detailed theoretical explanations, engineering concepts
and practical applications, get your copy of the complete book.

[![Buy on Google Play Books](https://img.shields.io/badge/Buy_on-Google_Play_Books-4285F4?style=for-the-badge&logo=googleplay&logoColor=white)](https://play.google.com/store/books/details?id=jLNHEgAAQBAJ)

👉 [Buy the Book on Google Play Books](https://play.google.com/store/books/details?id=jLNHEgAAQBAJ)
