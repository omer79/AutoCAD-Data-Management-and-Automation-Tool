# AutoCAD Data Management and Automation Tool (Python)

## Description
This Python tool automates data extraction and geometric analysis from an open AutoCAD drawing.  
The tool detects the polygon drawn in the active AutoCAD file, analyzes its geometry, and generates a full technical description including directions, lengths, angles, area, and coordinates.  

It also generates a **KML file** to visualize the polygon directly in **Google Earth**.

---

## Features
- Detects the active AutoCAD drawing automatically  
- Reads polygon geometry regardless of the number of sides  
- Calculates:
  - Length of each side
  - Internal angles
  - Total area
- Generates a full **Arabic description** of the polygon
- Copies the full description to the **clipboard**
- Calculates coordinates of the main corner points
- Displays coordinates in:
  - X and Y
  - Northing and Easting
- Inserts coordinate labels inside the AutoCAD drawing
- Generates a **KML file** to display the polygon in Google Earth

---

## Tech Stack
- Python
- AutoCAD Automation (pyautocad)
- Tkinter (GUI)
- Math & Geometry calculations
- Clipboard automation (pyperclip)
- KML generation (simplekml)
- Coordinate conversion (UTM)
- File and system automation

---

## Libraries Used
```python
from tkinter import *
import math
import tkinter as tk
import pyperclip
import re
from sys import exit
import webbrowser
from simplekml import Kml
import utm as utm
from datetime import datetime
import base64
import os
from tkinter import messagebox
from pyautocad import Autocad, APoint
import array
import pyautocad