# Simply Supported Beam Analysis (UDL)

Analysis of a simply supported beam carrying a uniformly distributed load, built first in Excel and then reproduced in Python.

## Problem
| Parameter | Value |
|---|---|
| Span, L | 5 m |
| UDL intensity, w | 10 kN/m |

## Method
- Reactions: Ra = Rb = wL/2
- Shear force: V(x) = Ra − w·x
- Bending moment: M(x) = Ra·x − w·x²/2
- Sections evaluated every 0.1 m along the span

## Results
| Quantity | Value |
|---|---|
| Ra = Rb | 25 kN |
| Max shear | 25 kN (at supports) |
| Max bending moment | 31.25 kN·m at midspan (x = 2.5 m) |

Check: wL²/8 = 10 × 5² / 8 = 31.25 kN·m ✔

![SFD and BMD](images/sfd_bmd.png)

## Files
- `data/simply_supported_beam_analysis.xlsx` – Excel workbook with shear force and bending moment tables and chart
- `beam_analysis.py` – Python script that reproduces the calculations and diagrams

## Run
```bash
pip install -r requirements.txt
python beam_analysis.py
```
