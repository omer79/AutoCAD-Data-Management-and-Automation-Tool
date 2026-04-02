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
icon = \
    """ AAABAAEAgIAAAAEAIAAoCAEAFgAAACgAAACAAAAAAAEAAAEAIAAAAAAAAAgBAAAAAAAAAAAAAAAA
AAAAAAD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A
////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD/
//8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP//
/wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////
AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A
////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD/
//8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP//
/wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////
AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A
////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD/
//8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP//
/wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////
AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A
////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD/
//8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP//
/wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////
AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A
////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD/
//8A////AP///wD///8A2dnZJk9PT7AMDAzzAAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAA
AP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA
/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/
DAwM81BQUK/Z2dkm////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD/
//8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP//
/wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////
AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A
////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wDR0dEuampqlSgoKNcH
Bwf4AAAA/wAAAP8AAAD/AAAA/wcHB/goKCjXa2trlNHR0S7///8A////AP///wD///8A////AP//
/wD///8A////ANra2iURERHuAAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA
/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/
AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8A
AAD/AAAA/xISEu3Z2dkm////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP//
/wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////
AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A
////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD/
//8A////AP///wD///8A////AP///wD///8A////AP///wD39/cIaWlplgICAv0AAAD/AAAA/wAA
AP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AgIC/WlpaZb39/cI////AP///wD///8A////
AP///wD///8AT09PsAAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/
AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8A
AAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAA
AP8AAAD/AAAA/1BQUK////8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////
AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A
////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD/
//8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP//
/wD///8A////AP///wD///8A////AP///wD///8A9/f3CEFBQb4AAAD/AAAA/wAAAP8AAAD/AAAA
/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/0FBQb739/cI////AP///wD///8A
////AP///wAMDAzzAAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8A
AAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAA
AP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA
/wAAAP8AAAD/DAwM8////wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A
////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD/
//8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP//
/wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////
AP///wD///8A////AP///wD///8A////AP///wBoaGiXAAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/
AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/2lpaZb///8A////AP///wD/
//8A////AAAAAP8AAAD/AAAA/wAAAP+9sqr/vbKq/72yqv+9sqr/vbKq/72yqv+9sqr/vbKq/72y
qv+9sqr/vbKq/72yqv+9sqr/vbKq/72yqv+9sqr/vbKq/72yqv+9sqr/vbKq/72yqv+9sqr/vbKq
/72yqv+9sqr/vbKq/72yqv+9sqr/vbKq/72yqv+9sqr/vbKq/72yqv+9sqr/vbKq/72yqv8AAAD/
AAAA/wAAAP8AAAD/////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD/
//8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP//
/wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////
AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A
////AP///wD///8A////AP///wD///8A0NDQLwICAv0AAAD/AAAA/wAAAP8VGiH/X3qZ/4Sp1P+L
st//i7Lf/4uy3/+Lst//hKnU/196mf8UGiH/AAAA/wAAAP8AAAD/AgIC/dHR0S7///8A////AP//
/wD///8AAAAA/wAAAP8AAAD/AAAA/72yqv+9sqr/vbKq/72yqv+9sqr/vbKq/72yqv+9sqr/vbKq
/72yqv+9sqr/vbKq/72yqv+9sqr/vbKq/72yqv+9sqr/vbKq/72yqv+9sqr/vbKq/72yqv+9sqr/
vbKq/72yqv+9sqr/vbKq/72yqv+9sqr/vbKq/72yqv+9sqr/vbKq/72yqv+9sqr/vbKq/wAAAP8A
AAD/AAAA/wAAAP////8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP//
/wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////
AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A
////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD/
//8A////AP///wD///8A////AP///wBqamqVAAAA/wAAAP8AAAD/FBoh/4Gm0P+Lst//i7Lf/4uy
3/+Lst//i7Lf/4uy3/+Lst//i7Lf/4Gm0P8UGiH/AAAA/wAAAP8AAAD/a2trlP///wD///8A////
AP///wAAAAD/AAAA/wAAAP8AAAD/vbKq/72yqv+9sqr/vbKq/72yqv+9sqr/vbKq/72yqv+9sqr/
vbKq/72yqv+9sqr/vbKq/72yqv+9sqr/vbKq/72yqv+9sqr/vbKq/72yqv+9sqr/vbKq/72yqv+9
sqr/vbKq/72yqv+9sqr/vbKq/72yqv+9sqr/vbKq/72yqv+9sqr/vbKq/72yqv+9sqr/AAAA/wAA
AP8AAAD/AAAA/////wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////
AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A
////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD/
//8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP//
/wD///8A////AP///wD///8A////ACgoKNcAAAD/AAAA/wAAAP9ge5n/i7Lf/4uy3/+Lst//i7Lf
/4uy3/+Lst//i7Lf/4uy3/+Lst//i7Lf/196mf8AAAD/AAAA/wAAAP8oKCjX////AP///wD///8A
////AAAAAP8AAAD/AAAA/wAAAP+9sqr/vbKq/72yqv+9sqr/vbKq/72yqv+9sqr/vbKq/72yqv+9
sqr/vbKq/72yqv+9sqr/vbKq/72yqv+9sqr/vbKq/72yqv+9sqr/vbKq/72yqv+9sqr/vbKq/72y
qv+9sqr/vbKq/72yqv+9sqr/vbKq/72yqv+9sqr/vbKq/72yqv+9sqr/vbKq/72yqv8AAAD/AAAA
/wAAAP8AAAD/////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A
////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD/
//8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP//
/wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////
AP///wD///8A////AP///wD///8ACAgI9wAAAP8AAAD/AAAA/4Sp1f+Lst//i7Lf/4uy3/+Lst//
i7Lf/4uy3/+Lst//i7Lf/4uy3/+Lst//hKnU/wAAAP8AAAD/AAAA/wgICPf///8A////AP///wD/
//8AAAAA/wAAAP8AAAD/AAAA/72yqv+9sqr/vbKq/72yqv8AAAD/AAAA/wAAAP8AAAD/AAAA/wAA
AP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA
/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/vbKq/72yqv+9sqr/vbKq/wAAAP8AAAD/
AAAA/wAAAP////8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD/
//8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP//
/wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////
AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A
////AP///wD///8A////AP///wAAAAD/AAAA/wAAAP8AAAD/i7Lf/4uy3/+Lst//i7Lf/4uy3/+L
st//i7Lf/4uy3/+Lst//i7Lf/4uy3/+Lst//AAAA/wAAAP8AAAD/AAAA/////wD///8A////AP//
/wAAAAD/AAAA/wAAAP8AAAD/vbKq/72yqv+9sqr/vbKq/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA
/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/
AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP+9sqr/vbKq/72yqv+9sqr/AAAA/wAAAP8A
AAD/AAAA/////wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP//
/wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////
AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A
////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD/
//8A////AP///wD///8A////AAAAAP8AAAD/AAAA/wAAAP+Lst//i7Lf/4uy3/+Lst//i7Lf/4uy
3/+Lst//i7Lf/4uy3/+Lst//i7Lf/4uy3/8AAAD/AAAA/wAAAP8AAAD/////AP///wD///8A////
AAAAAP8AAAD/AAAA/wAAAP+9sqr/vbKq/72yqv+9sqr/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/
AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8A
AAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/72yqv+9sqr/vbKq/72yqv8AAAD/AAAA/wAA
AP8AAAD/////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////
AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A
////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD/
//8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP//
/wD///8A////AP///wD///8AAAAA/wAAAP8AAAD/AAAA/4uy3/+Lst//i7Lf/4uy3/+Lst//i7Lf
/4uy3/+Lst//i7Lf/4uy3/+Lst//i7Lf/wAAAP8AAAD/AAAA/wAAAP////8A////AP///wD///8A
AAAA/wAAAP8AAAD/AAAA/72yqv+9sqr/vbKq/72yqv8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8A
AAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAA
AP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/vbKq/72yqv+9sqr/vbKq/wAAAP8AAAD/AAAA
/wAAAP////8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A
////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD/
//8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP//
/wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////
AP///wD///8A////AP///wAAAAD/AAAA/wAAAP8AAAD/i7Lf/4uy3/+Lst//i7Lf/4uy3/+Lst//
i7Lf/4uy3/+Lst//i7Lf/4uy3/+Lst//AAAA/wAAAP8AAAD/AAAA/////wD///8A////AP///wAA
AAD/AAAA/wAAAP8AAAD/vbKq/72yqv+9sqr/vbKq/wAAAP8AAAD/AAAA/wAAAP9ugv//boL//26C
//9ugv//AAAA/wAAAP8AAAD/AAAA/26C//9ugv//boL//26C//8AAAD/AAAA/wAAAP8AAAD/boL/
/26C//9ugv//boL//wAAAP8AAAD/AAAA/wAAAP+9sqr/vbKq/72yqv+9sqr/AAAA/wAAAP8AAAD/
AAAA/////wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD/
//8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP//
/wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////
AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A
////AP///wD///8A////AAAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8A
AAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/////AP///wD///8A////AAAA
AP8AAAD/AAAA/wAAAP+9sqr/vbKq/72yqv+9sqr/AAAA/wAAAP8AAAD/AAAA/26C//9ugv//boL/
/26C//8AAAD/AAAA/wAAAP8AAAD/boL//26C//9ugv//boL//wAAAP8AAAD/AAAA/wAAAP9ugv//
boL//26C//9ugv//AAAA/wAAAP8AAAD/AAAA/72yqv+9sqr/vbKq/72yqv8AAAD/AAAA/wAAAP8A
AAD/////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP//
/wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////
AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A
////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD/
//8A////AP///wD///8AAAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAA
AP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP////8A////AP///wD///8AAAAA
/wAAAP8AAAD/AAAA/72yqv+9sqr/vbKq/72yqv8AAAD/AAAA/wAAAP8AAAD/boL//26C//9ugv//
boL//wAAAP8AAAD/AAAA/wAAAP9ugv//boL//26C//9ugv//AAAA/wAAAP8AAAD/AAAA/26C//9u
gv//boL//26C//8AAAD/AAAA/wAAAP8AAAD/vbKq/72yqv+9sqr/vbKq/wAAAP8AAAD/AAAA/wAA
AP////8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////
AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A
////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD/
//8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP//
/wD///8A////AP///wAAAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA
/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/////wD///8A////AP///wAAAAD/
AAAA/wAAAP8AAAD/vbKq/72yqv+9sqr/vbKq/wAAAP8AAAD/AAAA/wAAAP9ugv//boL//26C//9u
gv//AAAA/wAAAP8AAAD/AAAA/26C//9ugv//boL//26C//8AAAD/AAAA/wAAAP8AAAD/boL//26C
//9ugv//boL//wAAAP8AAAD/AAAA/wAAAP+9sqr/vbKq/72yqv+9sqr/AAAA/wAAAP8AAAD/AAAA
/////wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A
////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD/
//8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP//
/wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////
AP///wD///8A////AAAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/
AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/////AP///wD///8A////AAAAAP8A
AAD/AAAA/wAAAP+9sqr/vbKq/72yqv+9sqr/AAAA/wAAAP8AAAD/AAAA/26C//9ugv//boL//26C
//8AAAD/AAAA/wAAAP8AAAD/boL//26C//9ugv//boL//wAAAP8AAAD/AAAA/wAAAP9ugv//boL/
/26C//9ugv//AAAA/wAAAP8AAAD/AAAA/72yqv+9sqr/vbKq/72yqv8AAAD/AAAA/wAAAP8AAAD/
////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD/
//8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP//
/wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////
AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A
////AP///wD///8AAAAA/wAAAP8AAAD/AAAA/6fq//+n6v//p+r//6fq//+n6v//p+r//6fq//+n
6v//p+r//6fq//+n6v//p+r//wAAAP8AAAD/AAAA/wAAAP////8A////AP///wD///8AAAAA/wAA
AP8AAAD/AAAA/72yqv+9sqr/vbKq/72yqv8AAAD/AAAA/wAAAP8AAAD/boL//26C//9ugv//boL/
/wAAAP8AAAD/AAAA/wAAAP9ugv//boL//26C//9ugv//AAAA/wAAAP8AAAD/AAAA/26C//9ugv//
boL//26C//8AAAD/AAAA/wAAAP8AAAD/vbKq/72yqv+9sqr/vbKq/wAAAP8AAAD/AAAA/wAAAP//
//8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP//
/wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////
AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A
////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD/
//8A////AP///wAAAAD/AAAA/wAAAP8AAAD/p+r//6fq//+n6v//p+r//6fq//+n6v//p+r//6fq
//+n6v//p+r//6fq//+n6v//AAAA/wAAAP8AAAD/AAAA/////wD///8A////AP///wAAAAD/AAAA
/wAAAP8AAAD/vbKq/72yqv+9sqr/vbKq/wAAAP8AAAD/AAAA/wAAAP9ugv//boL//26C//9ugv//
AAAA/wAAAP8AAAD/AAAA/26C//9ugv//boL//26C//8AAAD/AAAA/wAAAP8AAAD/boL//26C//9u
gv//boL//wAAAP8AAAD/AAAA/wAAAP+9sqr/vbKq/72yqv+9sqr/AAAA/wAAAP8AAAD/AAAA////
/wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////
AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A
////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD/
//8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP//
/wD///8A////AAAAAP8AAAD/AAAA/wAAAP+n6v//p+r//6fq//+n6v//p+r//6fq//+n6v//p+r/
/6fq//+n6v//p+r//6fq//8AAAD/AAAA/wAAAP8AAAD/////AP///wD///8A////AAAAAP8AAAD/
AAAA/wAAAP+9sqr/vbKq/72yqv+9sqr/AAAA/wAAAP8AAAD/AAAA/26C//9ugv//boL//26C//8A
AAD/AAAA/wAAAP8AAAD/boL//26C//9ugv//boL//wAAAP8AAAD/AAAA/wAAAP9ugv//boL//26C
//9ugv//AAAA/wAAAP8AAAD/AAAA/72yqv+9sqr/vbKq/72yqv8AAAD/AAAA/wAAAP8AAAD/////
AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A
////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD/
//8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP//
/wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////
AP///wD///8AAAAA/wAAAP8AAAD/AAAA/6fq//+n6v//p+r//6fq//+n6v//p+r//6fq//+n6v//
p+r//6fq//+n6v//p+r//wAAAP8AAAD/AAAA/wAAAP////8A////AP///wD///8AAAAA/wAAAP8A
AAD/AAAA/72yqv+9sqr/vbKq/72yqv8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAA
AP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA
/wAAAP8AAAD/AAAA/wAAAP8AAAD/vbKq/72yqv+9sqr/vbKq/wAAAP8AAAD/AAAA/wAAAP////8A
////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD/
//8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP//
/wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////
AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A
////AP///wAAAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8A
AAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/////wD///8A////AP///wAAAAD/AAAA/wAA
AP8AAAD/vbKq/72yqv+9sqr/vbKq/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA
/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/
AAAA/wAAAP8AAAD/AAAA/wAAAP+9sqr/vbKq/72yqv+9sqr/AAAA/wAAAP8AAAD/AAAA/////wD/
//8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP//
/wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////
AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A
////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD/
//8A////AAAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAA
AP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/////AP///wD///8A////AAAAAP8AAAD/AAAA
/wAAAP+9sqr/vbKq/72yqv+9sqr/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/
AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8A
AAD/AAAA/wAAAP8AAAD/AAAA/72yqv+9sqr/vbKq/72yqv8AAAD/AAAA/wAAAP8AAAD/////AP//
/wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////
AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A
////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD/
//8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP//
/wD///8AAAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA
/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP////8A////AP///wD///8AAAAA/wAAAP8AAAD/
AAAA/72yqv+9sqr/vbKq/72yqv8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8A
AAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAA
AP8AAAD/AAAA/wAAAP8AAAD/vbKq/72yqv+9sqr/vbKq/wAAAP8AAAD/AAAA/wAAAP////8A////
AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A
////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD/
//8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP//
/wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////
AP///wAAAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/
AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/////wD///8A////AP///wAAAAD/AAAA/wAAAP8A
AAD/vbKq/72yqv+9sqr/vbKq/wAAAP8AAAD/AAAA/wAAAP9ugv//boL//26C//9ugv//AAAA/wAA
AP8AAAD/AAAA/26C//9ugv//boL//26C//8AAAD/AAAA/wAAAP8AAAD/boL//26C//9ugv//boL/
/wAAAP8AAAD/AAAA/wAAAP+9sqr/vbKq/72yqv+9sqr/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/
AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8A
AAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAA
AP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA
/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/
AAAA/wAAAP8AAAD/AAAA/wAAAP9/3bT/f920/3/dtP9/3bT/AAAA/wAAAP8AAAD/AAAA/26C//9u
gv//boL//26C//8AAAD/AAAA/wAAAP8AAAD/////AP///wD///8A////AAAAAP8AAAD/AAAA/wAA
AP+9sqr/vbKq/72yqv+9sqr/AAAA/wAAAP8AAAD/AAAA/26C//9ugv//boL//26C//8AAAD/AAAA
/wAAAP8AAAD/boL//26C//9ugv//boL//wAAAP8AAAD/AAAA/wAAAP9ugv//boL//26C//9ugv//
AAAA/wAAAP8AAAD/AAAA/72yqv+9sqr/vbKq/72yqv8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8A
AAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAA
AP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA
/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/
AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8A
AAD/AAAA/wAAAP8AAAD/AAAA/3/dtP9/3bT/f920/3/dtP8AAAD/AAAA/wAAAP8AAAD/boL//26C
//9ugv//boL//wAAAP8AAAD/AAAA/wAAAP////8A////AP///wD///8AAAAA/wAAAP8AAAD/AAAA
/72yqv+9sqr/vbKq/72yqv8AAAD/AAAA/wAAAP8AAAD/boL//26C//9ugv//boL//wAAAP8AAAD/
AAAA/wAAAP9ugv//boL//26C//9ugv//AAAA/wAAAP8AAAD/AAAA/26C//9ugv//boL//26C//8A
AAD/AAAA/wAAAP8AAAD/vbKq/72yqv+9sqr/vbKq/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAA
AP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA
/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/
AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8A
AAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAA
AP8AAAD/AAAA/wAAAP8AAAD/f920/3/dtP9/3bT/f920/wAAAP8AAAD/AAAA/wAAAP9ugv//boL/
/26C//9ugv//AAAA/wAAAP8AAAD/AAAA/////wD///8A////AP///wAAAAD/AAAA/wAAAP8AAAD/
vbKq/72yqv+9sqr/vbKq/wAAAP8AAAD/AAAA/wAAAP9ugv//boL//26C//9ugv//AAAA/wAAAP8A
AAD/AAAA/26C//9ugv//boL//26C//8AAAD/AAAA/wAAAP8AAAD/boL//26C//9ugv//boL//wAA
AP8AAAD/AAAA/wAAAP+9sqr/vbKq/72yqv+9sqr/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA
/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/
AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8A
AAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAA
AP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA
/wAAAP8AAAD/AAAA/wAAAP9/3bT/f920/3/dtP9/3bT/AAAA/wAAAP8AAAD/AAAA/26C//9ugv//
boL//26C//8AAAD/AAAA/wAAAP8AAAD/////AP///wD///8A////AAAAAP8AAAD/AAAA/wAAAP+9
sqr/vbKq/72yqv+9sqr/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAA
AP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA
/wAAAP8AAAD/AAAA/72yqv+9sqr/vbKq/72yqv8AAAD/AAAA/wAAAP8AAAD/7enm/+3p5v/t6eb/
7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t
6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p
5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm
/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/
AAAA/wAAAP8AAAD/AAAA/3/dtP9/3bT/f920/3/dtP8AAAD/AAAA/wAAAP8AAAD/boL//26C//9u
gv//boL//wAAAP8AAAD/AAAA/wAAAP////8A////AP///wD///8AAAAA/wAAAP8AAAD/AAAA/72y
qv+9sqr/vbKq/72yqv8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA
/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/
AAAA/wAAAP8AAAD/vbKq/72yqv+9sqr/vbKq/wAAAP8AAAD/AAAA/wAAAP/t6eb/7enm/+3p5v/t
6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p
5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm
/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/
7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v8A
AAD/AAAA/wAAAP8AAAD/f920/3/dtP9/3bT/f920/wAAAP8AAAD/AAAA/wAAAP9ugv//boL//26C
//9ugv//AAAA/wAAAP8AAAD/AAAA/////wD///8A////AP///wAAAAD/AAAA/wAAAP8AAAD/vbKq
/72yqv+9sqr/vbKq/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/
AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8A
AAD/AAAA/wAAAP+9sqr/vbKq/72yqv+9sqr/AAAA/wAAAP8AAAD/AAAA/+3p5v/t6eb/7enm/+3p
5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm
/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/
7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t
6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/wAA
AP8AAAD/AAAA/wAAAP9/3bT/f920/3/dtP9/3bT/AAAA/wAAAP8AAAD/AAAA/26C//9ugv//boL/
/26C//8AAAD/AAAA/wAAAP8AAAD/////AP///wD///8A////AAAAAP8AAAD/AAAA/wAAAP+9sqr/
vbKq/72yqv+9sqr/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8A
AAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAA
AP8AAAD/AAAA/72yqv+9sqr/vbKq/72yqv8AAAD/AAAA/wAAAP8AAAD/7enm/+3p5v/t6eb/7enm
/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/
7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t
6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p
5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/AAAA
/wAAAP8AAAD/AAAA/3/dtP9/3bT/f920/3/dtP8AAAD/AAAA/wAAAP8AAAD/boL//26C//9ugv//
boL//wAAAP8AAAD/AAAA/wAAAP////8A////AP///wD///8AAAAA/wAAAP8AAAD/AAAA/72yqv+9
sqr/vbKq/72yqv8AAAD/AAAA/wAAAP8AAAD/boL//26C//9ugv//boL//wAAAP8AAAD/AAAA/wAA
AP9ugv//boL//26C//9ugv//AAAA/wAAAP8AAAD/AAAA/26C//9ugv//boL//26C//8AAAD/AAAA
/wAAAP8AAAD/vbKq/72yqv+9sqr/vbKq/wAAAP8AAAD/AAAA/wAAAP/t6eb/7enm/+3p5v/t6eb/
7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t
6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p
5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm
/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v8AAAD/
AAAA/wAAAP8AAAD/f920/3/dtP9/3bT/f920/wAAAP8AAAD/AAAA/wAAAP9ugv//boL//26C//9u
gv//AAAA/wAAAP8AAAD/AAAA/////wD///8A////AP///wAAAAD/AAAA/wAAAP8AAAD/vbKq/72y
qv+9sqr/vbKq/wAAAP8AAAD/AAAA/wAAAP9ugv//boL//26C//9ugv//AAAA/wAAAP8AAAD/AAAA
/26C//9ugv//boL//26C//8AAAD/AAAA/wAAAP8AAAD/boL//26C//9ugv//boL//wAAAP8AAAD/
AAAA/wAAAP+9sqr/vbKq/72yqv+9sqr/AAAA/wAAAP8AAAD/AAAA/+3p5v/t6eb/7enm/+3p5v/t
6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p
5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm
/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/
7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/wAAAP8A
AAD/AAAA/wAAAP9/3bT/f920/3/dtP9/3bT/AAAA/wAAAP8AAAD/AAAA/26C//9ugv//boL//26C
//8AAAD/AAAA/wAAAP8AAAD/////AP///wD///8A////AAAAAP8AAAD/AAAA/wAAAP+9sqr/vbKq
/72yqv+9sqr/AAAA/wAAAP8AAAD/AAAA/26C//9ugv//boL//26C//8AAAD/AAAA/wAAAP8AAAD/
boL//26C//9ugv//boL//wAAAP8AAAD/AAAA/wAAAP9ugv//boL//26C//9ugv//AAAA/wAAAP8A
AAD/AAAA/72yqv+9sqr/vbKq/72yqv8AAAD/AAAA/wAAAP8AAAD/7enm/+3p5v/t6eb/7enm/+3p
5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm
/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/
7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t
6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/AAAA/wAA
AP8AAAD/AAAA/3/dtP9/3bT/f920/3/dtP8AAAD/AAAA/wAAAP8AAAD/boL//26C//9ugv//boL/
/wAAAP8AAAD/AAAA/wAAAP////8A////AP///wD///8AAAAA/wAAAP8AAAD/AAAA/72yqv+9sqr/
vbKq/72yqv8AAAD/AAAA/wAAAP8AAAD/boL//26C//9ugv//boL//wAAAP8AAAD/AAAA/wAAAP9u
gv//boL//26C//9ugv//AAAA/wAAAP8AAAD/AAAA/26C//9ugv//boL//26C//8AAAD/AAAA/wAA
AP8AAAD/vbKq/72yqv+9sqr/vbKq/wAAAP8AAAD/AAAA/wAAAP/t6eb/7enm/+3p5v/t6eb/7enm
/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/
7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t
6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p
5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v8AAAD/AAAA
/wAAAP8AAAD/f920/3/dtP9/3bT/f920/wAAAP8AAAD/AAAA/wAAAP9ugv//boL//26C//9ugv//
AAAA/wAAAP8AAAD/AAAA/////wD///8A////AP///wAAAAD/AAAA/wAAAP8AAAD/vbKq/72yqv+9
sqr/vbKq/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAA
AP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA
/wAAAP+9sqr/vbKq/72yqv+9sqr/AAAA/wAAAP8AAAD/AAAA/+3p5v/t6eb/7enm/+3p5v/t6eb/
7enm/+3p5v/t6eb/AAAA/wAAAP8AAAD/AAAA/+3p5v/t6eb/7enm/+3p5v8AAAD/AAAA/wAAAP8A
AAD/7enm/+3p5v/t6eb/7enm/wAAAP8AAAD/AAAA/wAAAP/t6eb/7enm/+3p5v/t6eb/7enm/+3p
5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm
/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/wAAAP8AAAD/
AAAA/wAAAP9/3bT/f920/3/dtP9/3bT/AAAA/wAAAP8AAAD/AAAA/26C//9ugv//boL//26C//8A
AAD/AAAA/wAAAP8AAAD/////AP///wD///8A////AAAAAP8AAAD/AAAA/wAAAP+9sqr/vbKq/72y
qv+9sqr/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA
/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/
AAAA/72yqv+9sqr/vbKq/72yqv8AAAD/AAAA/wAAAP8AAAD/7enm/+3p5v/t6eb/7enm/+3p5v/t
6eb/7enm/+3p5v8AAAD/AAAA/wAAAP8AAAD/7enm/+3p5v/t6eb/7enm/wAAAP8AAAD/AAAA/wAA
AP/t6eb/7enm/+3p5v/t6eb/AAAA/wAAAP8AAAD/AAAA/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm
/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/
7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/AAAA/wAAAP8A
AAD/AAAA/3/dtP9/3bT/f920/3/dtP8AAAD/AAAA/wAAAP8AAAD/boL//26C//9ugv//boL//wAA
AP8AAAD/AAAA/wAAAP////8A////AP///wD///8AAAAA/wAAAP8AAAD/AAAA/72yqv+9sqr/vbKq
/72yqv8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/
AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8A
AAD/vbKq/72yqv+9sqr/vbKq/wAAAP8AAAD/AAAA/wAAAP/t6eb/7enm/+3p5v/t6eb/7enm/+3p
5v/t6eb/7enm/wAAAP8AAAD/AAAA/wAAAP/t6eb/7enm/+3p5v/t6eb/AAAA/wAAAP8AAAD/AAAA
/+3p5v/t6eb/7enm/+3p5v8AAAD/AAAA/wAAAP8AAAD/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/
7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t
6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v8AAAD/AAAA/wAA
AP8AAAD/f920/3/dtP9/3bT/f920/wAAAP8AAAD/AAAA/wAAAP9ugv//boL//26C//9ugv//AAAA
/wAAAP8AAAD/AAAA/////wD///8A////AP///wAAAAD/AAAA/wAAAP8AAAD/vbKq/72yqv+9sqr/
vbKq/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8A
AAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAA
AP+9sqr/vbKq/72yqv+9sqr/AAAA/wAAAP8AAAD/AAAA/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm
/+3p5v/t6eb/AAAA/wAAAP8AAAD/AAAA/+3p5v/t6eb/7enm/+3p5v8AAAD/AAAA/wAAAP8AAAD/
7enm/+3p5v/t6eb/7enm/wAAAP8AAAD/AAAA/wAAAP/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t
6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p
5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/wAAAP8AAAD/AAAA
/wAAAP9/3bT/f920/3/dtP9/3bT/AAAA/wAAAP8AAAD/AAAA/26C//9ugv//boL//26C//8AAAD/
AAAA/wAAAP8AAAD/////AP///wD///8A////AAAAAP8AAAD/AAAA/wAAAP+9sqr/vbKq/72yqv+9
sqr/vbKq/72yqv+9sqr/vbKq/72yqv+9sqr/vbKq/72yqv+9sqr/vbKq/72yqv+9sqr/vbKq/72y
qv+9sqr/vbKq/72yqv+9sqr/vbKq/72yqv+9sqr/vbKq/72yqv+9sqr/vbKq/72yqv+9sqr/vbKq
/72yqv+9sqr/vbKq/72yqv8AAAD/AAAA/wAAAP8AAAD/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/
7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t
6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p
5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm
/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/AAAA/wAAAP8AAAD/
AAAA/3/dtP9/3bT/f920/3/dtP8AAAD/AAAA/wAAAP8AAAD/boL//26C//9ugv//boL//wAAAP8A
AAD/AAAA/wAAAP////8A////AP///wD///8AAAAA/wAAAP8AAAD/AAAA/72yqv+9sqr/vbKq/72y
qv+9sqr/vbKq/72yqv+9sqr/vbKq/72yqv+9sqr/vbKq/72yqv+9sqr/vbKq/72yqv+9sqr/vbKq
/72yqv+9sqr/vbKq/72yqv+9sqr/vbKq/72yqv+9sqr/vbKq/72yqv+9sqr/vbKq/72yqv+9sqr/
vbKq/72yqv+9sqr/vbKq/wAAAP8AAAD/AAAA/wAAAP/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t
6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p
5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm
/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/
7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v8AAAD/AAAA/wAAAP8A
AAD/f920/3/dtP9/3bT/f920/wAAAP8AAAD/AAAA/wAAAP9ugv//boL//26C//9ugv//AAAA/wAA
AP8AAAD/AAAA/////wD///8A////AP///wAAAAD/AAAA/wAAAP8AAAD/vbKq/72yqv+9sqr/vbKq
/72yqv+9sqr/vbKq/72yqv+9sqr/vbKq/72yqv+9sqr/vbKq/72yqv+9sqr/vbKq/72yqv+9sqr/
vbKq/72yqv+9sqr/vbKq/72yqv+9sqr/vbKq/72yqv+9sqr/vbKq/72yqv+9sqr/vbKq/72yqv+9
sqr/vbKq/72yqv+9sqr/AAAA/wAAAP8AAAD/AAAA/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p
5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm
/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/
7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t
6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/wAAAP8AAAD/AAAA/wAA
AP9/3bT/f920/3/dtP9/3bT/AAAA/wAAAP8AAAD/AAAA/26C//9ugv//boL//26C//8AAAD/AAAA
/wAAAP8AAAD/////AP///wD///8A////AAAAAP8AAAD/AAAA/wAAAP+9sqr/vbKq/72yqv+9sqr/
vbKq/72yqv+9sqr/vbKq/72yqv+9sqr/vbKq/72yqv+9sqr/vbKq/72yqv+9sqr/vbKq/72yqv+9
sqr/vbKq/72yqv+9sqr/vbKq/72yqv+9sqr/vbKq/72yqv+9sqr/vbKq/72yqv+9sqr/vbKq/72y
qv+9sqr/vbKq/72yqv8AAAD/AAAA/wAAAP8AAAD/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm
/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/
7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t
6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p
5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/AAAA/wAAAP8AAAD/AAAA
/3/dtP9/3bT/f920/3/dtP8AAAD/AAAA/wAAAP8AAAD/boL//26C//9ugv//boL//wAAAP8AAAD/
AAAA/wAAAP////8A////AP///wD///8AAAAA/wAAAP8AAAD/AAAA/72yqv+9sqr/vbKq/72yqv8A
AAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAA
AP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/vbKq
/72yqv+9sqr/vbKq/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/
AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8A
AAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAA
AP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA
/wAAAP8AAAD/AAAA/5uYlv/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v8AAAD/AAAA/wAAAP8AAAD/
f920/3/dtP9/3bT/f920/wAAAP8AAAD/AAAA/wAAAP9ugv//boL//26C//9ugv//AAAA/wAAAP8A
AAD/AAAA/////wD///8A////AP///wAAAAD/AAAA/wAAAP8AAAD/vbKq/72yqv+9sqr/vbKq/wAA
AP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA
/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP+9sqr/
vbKq/72yqv+9sqr/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8A
AAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAA
AP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA
/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/
AAAA/wAAAP9GRUT/7Ojl/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/wAAAP8AAAD/AAAA/wAAAP9/
3bT/f920/3/dtP9/3bT/AAAA/wAAAP8AAAD/AAAA/26C//9ugv//boL//26C//8AAAD/AAAA/wAA
AP8AAAD/////AP///wD///8A////AAAAAP8AAAD/AAAA/wAAAP+9sqr/vbKq/72yqv+9sqr/AAAA
/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/
AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/72yqv+9
sqr/vbKq/72yqv8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAA
AP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA
/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/
AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8A
AAD/DAwM/9LOzP/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/AAAA/wAAAP8AAAD/AAAA/3/d
tP9/3bT/f920/3/dtP8AAAD/AAAA/wAAAP8AAAD/boL//26C//9ugv//boL//wAAAP8AAAD/AAAA
/wAAAP////8A////AP///wD///8AAAAA/wAAAP8AAAD/AAAA/72yqv+9sqr/vbKq/72yqv8AAAD/
AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8A
AAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/vbKq/72y
qv+9sqr/vbKq/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA
/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/
AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8A
AAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAA
AP+KiIb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v8AAAD/AAAA/wAAAP8AAAD/f920
/3/dtP9/3bT/f920/wAAAP8AAAD/AAAA/wAAAP9ugv//boL//26C//9ugv//AAAA/wAAAP8AAAD/
AAAA/////wD///8A////AP///wAAAAD/AAAA/wAAAP8AAAD/vbKq/72yqv+9sqr/vbKq/wAAAP8A
AAD/AAAA/wAAAP/01mn/9NZp//TWaf/01mn/9NZp//TWaf/01mn/9NZp//TWaf/01mn/9NZp//TW
af/01mn/9NZp//TWaf/01mn/9NZp//TWaf/01mn/9NZp/wAAAP8AAAD/AAAA/wAAAP+9sqr/vbKq
/72yqv+9sqr/AAAA/wAAAP8AAAD/AAAA/3DX/P9w1/z/cNf8/3DX/P9w1/z/cNf8/3DX/P9w1/z/
cNf8/3DX/P9w1/z/cNf8/3DX/P9w1/z/cNf8/3DX/P9w1/z/cNf8/3DX/P9w1/z/cNf8/3DX/P9w
1/z/cNf8/3DX/P9w1/z/cNf8/3DX/P9w1/z/cNf8/3DX/P9w1/z/cNf8/3DX/P9w1/z/cNf8/3DX
/P9w1/z/cNf8/3DX/P9oyOr/MF5u/wIFBv8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/NzY1
/+vn5P/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/wAAAP8AAAD/AAAA/wAAAP9/3bT/
f920/3/dtP9/3bT/AAAA/wAAAP8AAAD/AAAA/26C//9ugv//boL//26C//8AAAD/AAAA/wAAAP8A
AAD/////AP///wD///8A////AAAAAP8AAAD/AAAA/wAAAP+9sqr/vbKq/72yqv+9sqr/AAAA/wAA
AP8AAAD/AAAA//TWaf/01mn/9NZp//TWaf/01mn/9NZp//TWaf/01mn/9NZp//TWaf/01mn/9NZp
//TWaf/01mn/9NZp//TWaf/01mn/9NZp//TWaf/01mn/AAAA/wAAAP8AAAD/AAAA/72yqv+9sqr/
vbKq/72yqv8AAAD/AAAA/wAAAP8AAAD/cNf8/3DX/P9w1/z/cNf8/3DX/P9w1/z/cNf8/3DX/P9w
1/z/cNf8/3DX/P9w1/z/cNf8/3DX/P9w1/z/cNf8/3DX/P9w1/z/cNf8/3DX/P9w1/z/cNf8/3DX
/P9w1/z/cNf8/3DX/P9w1/z/cNf8/3DX/P9w1/z/cNf8/3DX/P9w1/z/cNf8/3DX/P9w1/z/cNf8
/3DX/P9t0fX/PnaL/wcOEP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wYGBv/HxMH/
7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/AAAA/wAAAP8AAAD/AAAA/3/dtP9/
3bT/f920/3/dtP8AAAD/AAAA/wAAAP8AAAD/boL//26C//9ugv//boL//wAAAP8AAAD/AAAA/wAA
AP////8A////AP///wD///8AAAAA/wAAAP8AAAD/AAAA/72yqv+9sqr/vbKq/72yqv8AAAD/AAAA
/wAAAP8AAAD/9NZp//TWaf/01mn/9NZp//TWaf/01mn/9NZp//TWaf/01mn/9NZp//TWaf/01mn/
9NZp//TWaf/01mn/9NZp//TWaf/01mn/9NZp//TWaf8AAAD/AAAA/wAAAP8AAAD/vbKq/72yqv+9
sqr/vbKq/wAAAP8AAAD/AAAA/wAAAP9w1/z/cNf8/3DX/P9w1/z/cNf8/3DX/P9w1/z/cNf8/3DX
/P9w1/z/cNf8/3DX/P9w1/z/cNf8/3DX/P9w1/z/cNf8/3DX/P9w1/z/cNf8/3DX/P9w1/z/cNf8
/3DX/P9w1/z/cNf8/3DX/P9w1/z/cNf8/3DX/P9w1/z/cNf8/3DX/P9w1/z/cNf8/3DX/P9v1vv/
So6m/w4cIf8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/eXd1/+3p5v/t
6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v8AAAD/AAAA/wAAAP8AAAD/f920/3/d
tP9/3bT/f920/wAAAP8AAAD/AAAA/wAAAP9ugv//boL//26C//9ugv//AAAA/wAAAP8AAAD/AAAA
/////wD///8A////AP///wAAAAD/AAAA/wAAAP8AAAD/vbKq/72yqv+9sqr/vbKq/wAAAP8AAAD/
AAAA/wAAAP/01mn/9NZp//TWaf/01mn/9NZp//TWaf/01mn/9NZp//TWaf/01mn/9NZp//TWaf/0
1mn/9NZp//TWaf/01mn/9NZp//TWaf/01mn/9NZp/wAAAP8AAAD/AAAA/wAAAP+9sqr/vbKq/72y
qv+9sqr/AAAA/wAAAP8AAAD/AAAA/3DX/P9w1/z/cNf8/3DX/P9w1/z/cNf8/3DX/P9w1/z/cNf8
/3DX/P9w1/z/cNf8/3DX/P9w1/z/cNf8/3DX/P9w1/z/cNf8/3DX/P9w1/z/cNf8/3DX/P9w1/z/
cNf8/3DX/P9w1/z/cNf8/3DX/P9w1/z/cNf8/3DX/P9w1/z/cNf8/3DX/P9w1/z/VqXC/xgwOP8A
AAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8JChX/AAAA/wAAAP8AAAD/AAAA/ykpKP/o5OH/7enm/+3p
5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/wAAAP8AAAD/AAAA/wAAAP9/3bT/f920
/3/dtP9/3bT/AAAA/wAAAP8AAAD/AAAA/26C//9ugv//boL//26C//8AAAD/AAAA/wAAAP8AAAD/
////AP///wD///8A////AAAAAP8AAAD/AAAA/wAAAP+9sqr/vbKq/72yqv+9sqr/AAAA/wAAAP8A
AAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAA
AP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/72yqv+9sqr/vbKq
/72yqv8AAAD/AAAA/wAAAP8AAAD/cNf8/3DX/P9w1/z/cNf8/3DX/P9w1/z/cNf8/3DX/P9w1/z/
cNf8/3DX/P9w1/z/cNf8/3DX/P9w1/z/cNf8/3DX/P9w1/z/cNf8/3DX/P9w1/z/cNf8/3DX/P9w
1/z/cNf8/3DX/P9w1/z/cNf8/3DX/P9w1/z/cNf8/3DX/P9w1/z/YLnY/yRGU/8AAAD/AAAA/wAA
AP8AAAD/AAAA/wAAAP8GCA//O0aJ/yw1aP8AAAD/AAAA/wAAAP8CAgL/ure0/+3p5v/t6eb/7enm
/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/AAAA/wAAAP8AAAD/AAAA/3/dtP9/3bT/
f920/3/dtP8AAAD/AAAA/wAAAP8AAAD/boL//26C//9ugv//boL//wAAAP8AAAD/AAAA/wAAAP//
//8A////AP///wD///8AAAAA/wAAAP8AAAD/AAAA/72yqv+9sqr/vbKq/72yqv8AAAD/AAAA/wAA
AP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA
/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/vbKq/72yqv+9sqr/
vbKq/wAAAP8AAAD/AAAA/wAAAP9w1/z/cNf8/3DX/P9w1/z/cNf8/3DX/P9w1/z/cNf8/3DX/P9w
1/z/cNf8/3DX/P9w1/z/cNf8/3DX/P9w1/z/cNf8/3DX/P9w1/z/cNf8/3DX/P9w1/z/cNf8/3DX
/P9w1/z/cNf8/3DX/P9w1/z/cNf8/3DX/P9w1/z/aMjq/zBebv8CBQb/AAAA/wAAAP8AAAD/AAAA
/wAAAP8CAgX/Ljdt/2V36/9WZcj/AQED/wAAAP8AAAD/AAAA/2hmZf/t6eb/7enm/+3p5v/t6eb/
7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v8AAAD/AAAA/wAAAP8AAAD/f920/3/dtP9/
3bT/f920/wAAAP8AAAD/AAAA/wAAAP9ugv//boL//26C//9ugv//AAAA/wAAAP8AAAD/AAAA////
/wD///8A////AP///wAAAAD/AAAA/wAAAP8AAAD/vbKq/72yqv+9sqr/vbKq/wAAAP8AAAD/AAAA
/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/
AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP+9sqr/vbKq/72yqv+9
sqr/AAAA/wAAAP8AAAD/AAAA/3DX/P9w1/z/cNf8/3DX/P9w1/z/cNf8/3DX/P9w1/z/cNf8/3DX
/P9w1/z/cNf8/3DX/P9w1/z/cNf8/3DX/P9w1/z/cNf8/3DX/P9w1/z/cNf8/3DX/P9w1/z/cNf8
/3DX/P9w1/z/cNf8/3DX/P9w1/z/bdH1/z52i/8HDhD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/
IihQ/11u2f9ugv//a3/5/xMXLf8AAAD/AAAA/wAAAP8eHR3/4t/c/+3p5v/t6eb/7enm/+3p5v/t
6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/wAAAP8AAAD/AAAA/wAAAP9/3bT/f920/3/d
tP9/3bT/AAAA/wAAAP8AAAD/AAAA/26C//9ugv//boL//26C//8AAAD/AAAA/wAAAP8AAAD/////
AP///wD///8A////AAAAAP8AAAD/AAAA/wAAAP+9sqr/vbKq/72yqv+9sqr/AAAA/wAAAP8AAAD/
AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8A
AAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/72yqv+9sqr/vbKq/72y
qv8AAAD/AAAA/wAAAP8AAAD/b9b7/3DX/P9w1/z/cNf8/3DX/P9w1/z/cNf8/3DX/P9w1/z/cNf8
/3DX/P9w1/z/cNf8/3DX/P9w1/z/cNf8/3DX/P9w1/z/cNf8/3DX/P9w1/z/cNf8/3DX/P9w1/z/
cNf8/3DX/P9w1/z/b9b7/0mOpv8OHCH/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/Fxs2/1Niwf9u
gv//boL//26C//84QoP/AAAA/wAAAP8AAAD/AAAA/6yopv/t6eb/7enm/+3p5v/t6eb/7enm/+3p
5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/AAAA/wAAAP8AAAD/AAAA/3/dtP9/3bT/f920
/3/dtP8AAAD/AAAA/wAAAP8AAAD/boL//26C//9ugv//boL//wAAAP8AAAD/AAAA/wAAAP////8A
////AP///wD///8AAAAA/wAAAP8AAAD/AAAA/72yqv+9sqr/vbKq/72yqv+9sqr/vbKq/72yqv+9
sqr/vbKq/72yqv+9sqr/vbKq/72yqv+9sqr/vbKq/72yqv+9sqr/vbKq/72yqv+9sqr/vbKq/72y
qv+9sqr/vbKq/72yqv+9sqr/vbKq/72yqv+9sqr/vbKq/72yqv+9sqr/vbKq/72yqv+9sqr/vbKq
/wAAAP8AAAD/AAAA/wAAAP8XLTX/VaO//3DX/P9w1/z/cNf8/3DX/P9w1/z/cNf8/3DX/P9w1/z/
cNf8/3DX/P9w1/z/cNf8/3DX/P9w1/z/cNf8/3DX/P9w1/z/cNf8/3DX/P9w1/z/cNf8/3DX/P9w
1/z/cNf8/1alwv8YMDj/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/DRAg/0dUpf9tgf7/boL//26C
//9ugv//XG3W/wMDB/8AAAD/AAAA/wAAAP9XVlX/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm
/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v8AAAD/AAAA/wAAAP8AAAD/f920/3/dtP9/3bT/
f920/wAAAP8AAAD/AAAA/wAAAP9ugv//boL//26C//9ugv//AAAA/wAAAP8AAAD/AAAA/////wD/
//8A////AP///wAAAAD/AAAA/wAAAP8AAAD/vbKq/72yqv+9sqr/vbKq/72yqv+9sqr/vbKq/72y
qv+9sqr/vbKq/72yqv+9sqr/vbKq/72yqv+9sqr/vbKq/72yqv+9sqr/vbKq/72yqv+9sqr/vbKq
/72yqv+9sqr/vbKq/72yqv+9sqr/vbKq/72yqv+9sqr/vbKq/72yqv+9sqr/vbKq/72yqv+9sqr/
AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/I0NP/1+31v9w1/z/cNf8/3DX/P9w1/z/cNf8/3DX/P9w
1/z/cNf8/3DX/P9w1/z/cNf8/3DX/P9w1/z/cNf8/3DX/P9w1/z/cNf8/3DX/P9w1/z/cNf8/2C5
2P8kRlP/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/BggP/ztGif9qfff/boL//26C//9ugv//boL/
/22B/f8ZHjv/AAAA/wAAAP8AAAD/FBQU/9vX1P/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/
7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/wAAAP8AAAD/AAAA/wAAAP9/3bT/f920/3/dtP9/
3bT/AAAA/wAAAP8AAAD/AAAA/26C//9ugv//boL//26C//8AAAD/AAAA/wAAAP8AAAD/////AP//
/wD///8A////AAAAAP8AAAD/AAAA/wAAAP+9sqr/vbKq/72yqv+9sqr/vbKq/72yqv+9sqr/vbKq
/72yqv+9sqr/vbKq/72yqv+9sqr/vbKq/72yqv+9sqr/vbKq/72yqv+9sqr/vbKq/72yqv+9sqr/
vbKq/72yqv+9sqr/vbKq/72yqv+9sqr/vbKq/72yqv+9sqr/vbKq/72yqv+9sqr/vbKq/72yqv8A
AAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AgQF/y9bbP9nxuj/cNf8/3DX/P9w1/z/cNf8/3DX
/P9w1/z/cNf8/3DX/P9w1/z/cNf8/3DX/P9w1/z/cNf8/3DX/P9w1/z/cNf8/2jI6v8wXm7/AgUG
/wAAAP8AAAD/AAAA/wAAAP8AAAD/AgIF/y43bf9ld+v/boL//26C//9ugv//boL//26C//9ugv//
QEyU/wAAAP8AAAD/AAAA/wAAAP+bmJf/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t
6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/AAAA/wAAAP8AAAD/AAAA/3/dtP9/3bT/f920/3/d
tP8AAAD/AAAA/wAAAP8AAAD/boL//26C//9ugv//boL//wAAAP8AAAD/AAAA/wAAAP////8A////
AP///wD///8AAAAA/wAAAP8AAAD/AAAA/72yqv+9sqr/vbKq/72yqv+9sqr/vbKq/72yqv+9sqr/
vbKq/72yqv+9sqr/vbKq/72yqv+9sqr/vbKq/72yqv+9sqr/vbKq/72yqv+9sqr/vbKq/72yqv+9
sqr/vbKq/72yqv+9sqr/vbKq/72yqv+9sqr/vbKq/72yqv+9sqr/vbKq/72yqv+9sqr/vbKq/wAA
AP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wYND/88dIf/bND0/3DX/P9w1/z/cNf8
/3DX/P9w1/z/cNf8/3DX/P9w1/z/cNf8/3DX/P9w1/z/cNf8/23R9f8+dov/Bw4Q/wAAAP8AAAD/
AAAA/wAAAP8AAAD/AAAA/yIoUP9dbtn/boL//26C//9ugv//boL//26C//9ugv//boL//2Fz4v8G
Bw7/AAAA/wAAAP8AAAD/RkVE/+zo5f/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p
5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v8AAAD/AAAA/wAAAP8AAAD/f920/3/dtP9/3bT/f920
/wAAAP8AAAD/AAAA/wAAAP9ugv//boL//26C//9ugv//AAAA/wAAAP8AAAD/AAAA/////wD///8A
////AP///wAMDAzzAAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8A
AAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAA
AP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA
/wAAAP8AAAD/BgsJ/xswJ/8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8OGyD/SYyk/2/W+/9w1/z/
cNf8/3DX/P9w1/z/cNf8/3DX/P9w1/z/cNf8/2/W+/9Jjab/Dhwh/wAAAP8AAAD/AAAA/wAAAP8A
AAD/AAAA/xcbNv9UYsL/boL//26C//9ugv//boL//26C//9ugv//boL//26C//9tgf7/ICZM/wAA
AP8AAAD/AAAA/wwMDP/Szsz/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm
/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/
AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/////AP///wD/
//8A////AFFRUa4AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAA
AP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA
/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/
AAAA/wAAAP8pSTv/ftyz/1ORdv8QHBf/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/GC42/1WkwP9w
1/z/cNf8/3DX/P9w1/z/cNf8/3DX/P9VpMD/GC83/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/w4Q
If9HVKb/bYH+/26C//9ugv//boL//26C//9ugv//boL//26C//9ugv//boL//0hVp/8AAAD/AAAA
/wAAAP8AAAD/ioiG/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/
7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8A
AAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP////8A////AP//
/wD///8A2NjYJxAQEO8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA
/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/
AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8A
AAD/CQ8M/2y9mv9/3bT/f920/3vWr/9FeGH/CA4L/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/yRF
Uf9fuNf/cNf8/3DX/P9fuNf/JERQ/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wcIEP87Rov/an73
/26C//9ugv//boL//26C//9ugv//boL//26C//9ugv//boL//26C//9leOz/CQsW/wAAAP8AAAD/
AAAA/zc2Nf/r5+T/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t
6eb/7enm/+3p5v/t6eb/7enm/+3p5v8RERH/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAA
AP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/FBQU6////wD///8A////
AP///wD///8A2NjYJ1BQUK8MDAzzAAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/
AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8A
AAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/BgsJ/yhG
Of9svJn/f920/3/dtP9/3bT/f920/3/dtP91zKb/N19N/wIEBP8AAAD/AAAA/wAAAP8AAAD/AAAA
/wIEBf8wXG3/MFxt/wIEBf8AAAD/AAAA/wAAAP8AAAD/AAAA/wICBf8vOG7/ZXjs/26C//9ugv//
boL//26C//9ugv//boL//26C//9ugv//boL//26C//9ugv//boL//ygwXv8AAAD/AAAA/wAAAP8G
Bgb/x8TB/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p
5v/t6eb/7enm/+3p5v/t6eb/7enm/2RjYf8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA
/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP9tbW2S////AP///wD///8A
////AP///wD///8A////AP///wAAAAD/AAAA/wAAAP8AAAD/7enm/+3p5v/t6eb/7enm/+3p5v/t
6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p
5v/t6eb/7enm/+3p5v96eHf/AAAA/wAAAP8AAAD/AAAA/1uggv9/3bT/f920/3/dtP9/3bT/f920
/3/dtP9/3bT/f920/3/dtP9/3bT/f920/3/dtP9/3bT/bb6a/ylIO/8AAAD/AAAA/wAAAP8AAAD/
AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8iKFD/XW7Z/26C//9ugv//boL//26C//9u
gv//boL//26C//9ugv//boL//26C//9ugv//boL//26C//9PXrj/AAAA/wAAAP8AAAD/AAAA/3l3
df/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm
/+3p5v/t6eb/7enm/+3p5v/t6eb/vbq3/wAAAP8AAAD/AAAA/wICA/99ocr/i7Lf/4uy3/+Lst//
i7Lf/4uy3/+Lst//i7Lf/4uy3/9+ocv/AgME/wAAAP8AAAD/AAAA/83NzTL///8A////AP///wD/
//8A////AP///wD///8A////AAAAAP8AAAD/AAAA/wAAAP/t6eb/7enm/+3p5v/t6eb/7enm/+3p
5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm
/+3p5v/t6eb/7enm/+jk4f8qKSn/AAAA/wAAAP8AAAD/EBwX/3nTrP9/3bT/f920/3/dtP9/3bT/
f920/3/dtP9/3bT/f920/3/dtP9/3bT/f920/3/dtP9/3bT/f920/2Gqiv8cMSj/AAAA/wAAAP8A
AAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8XGzX/U2LB/26C//9ugv//boL//26C//9ugv//boL//26C
//9ugv//boL//26C//9ugv//boL//26C//9ugv//aXzz/w4QIP8AAAD/AAAA/wAAAP8pKSj/6OTh
/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/
7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/KSko/wAAAP8AAAD/AAAA/0xhev+Lst//i7Lf/4uy3/+L
st//i7Lf/4uy3/+Lst//i7Lf/0xie/8AAAD/AAAA/wAAAP8uLi7R////AP///wD///8A////AP//
/wD///8A////AP///wD///8AAAAA/wAAAP8AAAD/AAAA/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm
/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/
7enm/+3p5v/t6eb/7enm/7q3tf8CAgL/AAAA/wAAAP8AAAD/N2FP/3/dtP9/3bT/f920/3/dtP9/
3bT/f920/3/dtP9/3bT/f920/3/dtP9/3bT/f920/3/dtP9/3bT/f920/37cs/9Tknf/EB0Y/wAA
AP8AAAD/AAAA/wAAAP8NECD/R1Sl/22B/v9ugv//boL//26C//9ugv//boL//26C//9ugv//boL/
/26C//9ugv//boL//26C//9ugv//boL//26C//8wOXD/AAAA/wAAAP8AAAD/AgIC/7q3tP/t6eb/
7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t
6eb/7enm/+3p5v/t6eb/7enm/+3p5v+CgH7/AAAA/wAAAP8AAAD/GB4n/4qx3v+Lst//i7Lf/4uy
3/+Lst//i7Lf/4uy3/+Lst//GB8n/wAAAP8AAAD/AAAA/42NjXL///8A////AP///wD///8A////
AP///wD///8A////AP///wAAAAD/AAAA/wAAAP8AAAD/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/
7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t
6eb/7enm/+3p5v/t6eb/7enm/2lnZv8AAAD/AAAA/wAAAP8BAgL/Y62N/3/dtP9/3bT/f920/3/d
tP9/3bT/f920/3/dtP9/3bT/f920/3/dtP9/3bT/f920/3/dtP9/3bT/f920/3/dtP971q//AAAA
/wAAAP8AAAD/AAAA/2p+9/9ugv//boL//26C//9ugv//boL//26C//9ugv//boL//26C//9ugv//
boL//26C//9ugv//boL//26C//9ugv//VmbI/wEBAv8AAAD/AAAA/wAAAP9oZmX/7enm/+3p5v/t
6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p
5v/t6eb/7enm/+3p5v/t6eb/7enm/9fT0P8EBAP/AAAA/wAAAP8AAAD/b46y/4uy3/+Lst//i7Lf
/4uy3/+Lst//i7Lf/2+Os/8AAAD/AAAA/wAAAP8FBQX66enpFv///wD///8A////AP///wD///8A
////AP///wD///8A////AAAAAP8AAAD/AAAA/wAAAP/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t
6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p
5v/t6eb/7enm/+3p5v/t6eb/4t/c/x4eHf8AAAD/AAAA/wAAAP8WJx//fNiw/3/dtP9/3bT/f920
/3/dtP9/3bT/f920/3/dtP9/3bT/f920/3/dtP9/3bT/f920/3/dtP9/3bT/f920/3/dtP8AAAD/
AAAA/wAAAP8AAAD/boL//26C//9ugv//boL//26C//9ugv//boL//26C//9ugv//boL//26C//9u
gv//boL//26C//9ugv//boL//2t/+f8TFy3/AAAA/wAAAP8AAAD/Hh0d/+Lf3P/t6eb/7enm/+3p
5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm
/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/0dFRP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/
AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/01NTbL///8A////AP///wD///8A////AP///wD/
//8A////AP///wD///8AAAAA/wAAAP8AAAD/AAAA/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p
5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm
/+3p5v/t6eb/7enm/+3p5v/t6eb/rKmn/wAAAP8AAAD/AAAA/wAAAP9AcVz/f920/3/dtP9/3bT/
f920/3/dtP9/3bT/f920/3/dtP9/3bT/f920/3/dtP9/3bT/f920/3/dtP9/3bT/f920/wAAAP8A
AAD/AAAA/wAAAP9ugv//boL//26C//9ugv//boL//26C//9ugv//boL//26C//9ugv//boL//26C
//9ugv//boL//26C//9ugv//OEKD/wAAAP8AAAD/AAAA/wAAAP+rqab/7enm/+3p5v/t6eb/7enm
/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/
7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/oJ2b/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8A
AAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/ra2tUv///wD///8A////AP///wD///8A////AP//
/wD///8A////AP///wAAAAD/AAAA/wAAAP8AAAD/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm
/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/
7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/WFZV/wAAAP8AAAD/AAAA/wMGBf9qupf/f920/3/dtP9/
3bT/f920/3/dtP9/3bT/f920/3/dtP9/3bT/f920/3/dtP9/3bT/f920/3/dtP9/3bT/AAAA/wAA
AP8AAAD/AAAA/26C//9ugv//boL//26C//9ugv//boL//26C//9ugv//boL//26C//9ugv//boL/
/26C//9ugv//boL//1xt1/8DAwf/AAAA/wAAAP8AAAD/V1ZV/+3p5v/t6eb/7enm/+3p5v/t6eb/
7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t
6eb/7enm/+3p5v/t6eb/7enm/+3p5v/n4+D/EREQ/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAA
AP8AAAD/AAAA/wAAAP8AAAD/AAAA/xQUFOv5+fkG////AP///wD///8A////AP///wD///8A////
AP///wD///8A////AAAAAP8AAAD/AAAA/wAAAP/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/
7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t
6eb/7enm/+3p5v/t6eb/7enm/+3p5v/b2NX/FRQU/wAAAP8AAAD/AAAA/x0zKf9+27L/f920/3/d
tP9/3bT/f920/3/dtP9/3bT/f920/3/dtP9/3bT/f920/3/dtP9/3bT/f920/3/dtP8AAAD/AAAA
/wAAAP8AAAD/boL//26C//9ugv//boL//26C//9ugv//boL//26C//9ugv//boL//26C//9ugv//
boL//26C//9tgf3/GR48/wAAAP8AAAD/AAAA/xQUFP/b19T/7enm/+3p5v/t6eb/7enm/+3p5v/t
6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p
5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v9kYmH/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA
/wAAAP8AAAD/AAAA/wAAAP8AAAD/bW1tkv///wD///8A////AP///wD///8A////AP///wD///8A
////AP///wD///8AAAAA/wAAAP8AAAD/AAAA/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t
6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p
5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v+bmJf/AAAA/wAAAP8AAAD/AAAA/0qBaf9/3bT/f920
/3/dtP9/3bT/f920/3/dtP9/3bT/f920/3/dtP9/3bT/f920/3/dtP9/3bT/f920/wAAAP8AAAD/
AAAA/wAAAP9ugv//boL//26C//9ugv//boL//26C//9ugv//boL//26C//9ugv//boL//26C//9u
gv//boL//0BMlf8AAAD/AAAA/wAAAP8AAAD/m5iX/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p
5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm
/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/726t/8AAAD/AAAA/wAAAP8CAwP/fqHK/4uy3/+Lst//
fqHL/wIDBP8AAAD/AAAA/wAAAP/Nzc0y////AP///wD///8A////AP///wD///8A////AP///wD/
//8A////AP///wAAAAD/AAAA/wAAAP8AAAD/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p
5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm
/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+zo5f9HRUX/AAAA/wAAAP8AAAD/BgwJ/3DEn/9/3bT/
f920/3/dtP9/3bT/f920/3/dtP9/3bT/f920/3/dtP9/3bT/f920/3/dtP9/3bT/AAAA/wAAAP8A
AAD/AAAA/26C//9ugv//boL//26C//9ugv//boL//26C//9ugv//boL//26C//9ugv//boL//26C
//9hc+L/BQcN/wAAAP8AAAD/AAAA/zg3Nv/s6OX/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm
/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/
7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7Ojl/ykoJ/8AAAD/AAAA/wAAAP9MYXr/i7Lf/4uy3/9M
Ynv/AAAA/wAAAP8AAAD/AAAA/////wD///8A////AP///wD///8A////AP///wD///8A////AP//
/wD///8A////AAAAAP8AAAD/AAAA/wAAAP/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm
/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/
7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/9LOzP8NDAz/AAAA/wAAAP8AAAD/JUI1/37cs/9/
3bT/f920/3/dtP9/3bT/f920/3/dtP9/3bT/f920/3/dtP9/3bT/f920/3/dtP8AAAD/AAAA/wAA
AP8AAAD/boL//26C//9ugv//boL//26C//9ugv//boL//26C//9ugv//boL//26C//9ugv//boH+
/yAnTP8AAAD/AAAA/wAAAP8AAAD/AwMD/5uYlv/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/
7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t
6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/gn9+/wAAAP8AAAD/AAAA/xgfJ/+Ksd7/i7Lf/xgf
J/8AAAD/AAAA/wAAAP8AAAD/////AP///wD///8A////AP///wD///8A////AP///wD///8A////
AP///wD///8AAAAA/wAAAP8AAAD/AAAA/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/
7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t
6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/4qIhv8AAAD/AAAA/wAAAP8AAAD/U5F2/3/d
tP9/3bT/f920/3/dtP9/3bT/f920/3/dtP9/3bT/f920/3/dtP9/3bT/f920/wAAAP8AAAD/AAAA
/wAAAP9ugv//boL//26C//9ugv//boL//26C//9ugv//boL//26C//9ugv//boL//26C//9HVaf/
AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AwMD/5uYlv/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t
6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p
5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/X09D/BAMD/wAAAP8AAAD/AAAA/2B7mv9ge5v/AAAA
/wAAAP8AAAD/AAAA/wAAAP////8A////AP///wD///8A////AP///wD///8A////AP///wD///8A
////AP///wAAAAD/AAAA/wAAAP8AAAD/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t
6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p
5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/6+fk/zc2Nf8AAAD/AAAA/wAAAP8LEw//dcym
/3/dtP9/3bT/f920/3/dtP9/3bT/f920/3/dtP9/3bT/f920/3/dtP9/3bT/AAAA/wAAAP8AAAD/
AAAA/26C//9ugv//boL//26C//9ugv//boL//26C//9ugv//boL//26C//9ugv//Znjs/wkLFv8A
AAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AwMD/5uYlv/t6eb/7enm/+3p5v/t6eb/7enm/+3p
5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm
/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v9HRkX/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/
AAAA/wAAAP8AAAD/AAAA/////wD///8A////AP///wD///8A////AP///wD///8A////AP///wD/
//8A////AAAAAP8AAAD/AAAA/wAAAP/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p
5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm
/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/x8TB/wYGBv8AAAD/AAAA/wAAAP8uUkL/
f920/3/dtP9/3bT/f920/3/dtP9/3bT/f920/3/dtP9/3bT/f920/3/dtP8AAAD/AAAA/wAAAP8A
AAD/boL//26C//9ugv//boL//26C//9ugv//boL//26C//9ugv//boL//26C//8oMF7/AAAA/wAA
AP8AAAD/BwcG/3t6eP8DAwP/AAAA/wAAAP8AAAD/AwMD/5uYlv/t6eb/7enm/+3p5v/t6eb/7enm
/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/
7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/7Owrf8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8A
AAD/AAAA/wAAAP8AAAD/////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP//
/wD///8AAAAA/wAAAP8AAAD/AAAA/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm
/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/
7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/WlhX/wAAAP8AAAD/AAAA/wAAAP9b
oIL/f920/3/dtP9/3bT/f920/3/dtP9/3bT/f920/3/dtP9/3bT/f920/wAAAP8AAAD/AAAA/wAA
AP9ugv//boL//26C//9ugv//boL//26C//9ugv//boL//26C//9ugv//T165/wAAAP8AAAD/AAAA
/wAAAP95d3b/7enm/5uZl/8DAwP/AAAA/wAAAP8AAAD/AwMD/5uYlv/t6eb/7enm/+3p5v/t6eb/
7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t
6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/3l3df8AAAD/AAAA/wAAAP8AAAD/AAAA/wAA
AP8AAAD/AAAA/wAAAP////8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////
AP///wAAAAD/AAAA/wAAAP8AAAD/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/
7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t
6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/5yYlv8DAwP/AAAA/wAAAP8AAAD/AAAA/xAc
F/9506z/f920/3/dtP9/3bT/f920/3/dtP9/3bT/f920/3/dtP9/3bT/AAAA/wAAAP8AAAD/AAAA
/26C//9ugv//boL//26C//9ugv//boL//26C//9ugv//boL//2l89P8OECD/AAAA/wAAAP8AAAD/
KSko/+jk4f/t6eb/7enm/5uYl/8DAwP/AAAA/wAAAP8AAAD/AwMD/5uYlv/t6eb/7enm/+3p5v/t
6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p
5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/6mmpP89Ozv/CgkJ/wkJCf89PDv/AAAA
/wAAAP8AAAD/AAAA/////wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A
////AAAAAP8AAAD/AAAA/wAAAP/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t
6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p
5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v+cmZj/AwMD/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA
/zdhT/9/3bT/f920/3/dtP9/3bT/f920/3/dtP9/3bT/f920/3/dtP8AAAD/AAAA/wAAAP8AAAD/
boL//26C//9ugv//boL//26C//9ugv//boL//26C//9ugv//MDlx/wAAAP8AAAD/AAAA/wICAv+6
t7T/7enm/+3p5v/t6eb/7enm/5yZmP8DAwP/AAAA/wAAAP8AAAD/AwMD/5uYlv/t6eb/7enm/+3p
5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm
/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v8AAAD/
AAAA/wAAAP8AAAD/////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD/
//8AAAAA/wAAAP8AAAD/AAAA/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p
5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm
/+3p5v/t6eb/7enm/+3p5v/t6eb/nJmY/wMDA/8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/
AQIC/2Otjf9/3bT/f920/3/dtP9/3bT/f920/3/dtP9/3bT/f920/wAAAP8AAAD/AAAA/wAAAP9u
gv//boL//26C//9ugv//boL//26C//9ugv//boL//1Zmyf8BAQP/AAAA/wAAAP8AAAD/aGdl/+3p
5v/t6eb/7enm/+3p5v/t6eb/7enm/5yZmP8DAwP/AAAA/wAAAP8AAAD/AwMD/5uYlv/t6eb/7enm
/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/
7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/wAAAP8A
AAD/AAAA/wAAAP////8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP//
/wAAAAD/AAAA/wAAAP8AAAD/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm
/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/
7enm/+3p5v/t6eb/7enm/5yZl/8DAwP/AAAA/wAAAP8AAAD/AwMD/5GOjP8eHh3/AAAA/wAAAP8A
AAD/Ficf/3zYsP9/3bT/f920/3/dtP9/3bT/f920/3/dtP9/3bT/AAAA/wAAAP8AAAD/AAAA/26C
//9ugv//boL//26C//9ugv//boL//26C//9rf/n/Exct/wAAAP8AAAD/AAAA/x4dHf/i39z/7enm
/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/5yZl/8DAwP/AAAA/wAAAP8AAAD/AwMD/5uYlv/t6eb/
7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t
6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/AAAA/wAA
AP8AAAD/AAAA/////wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////
AAAAAP8AAAD/AAAA/wAAAP/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/
7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t
6eb/7enm/+3p5v+cmZj/AwMD/wAAAP8AAAD/AAAA/wMDA/+bmJb/7enm/6ypp/8AAAD/AAAA/wAA
AP8AAAD/QHFc/3/dtP9/3bT/f920/3/dtP9/3bT/f920/3/dtP8AAAD/AAAA/wAAAP8AAAD/boL/
/26C//9ugv//boL//26C//9ugv//boL//zhCg/8AAAD/AAAA/wAAAP8AAAD/q6mm/+3p5v/t6eb/
7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/5yZmP8DAwP/AAAA/wAAAP8AAAD/AwMD/5uYlv/t
6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p
5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v8AAAD/AAAA
/wAAAP8AAAD/////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A
AAAA/wAAAP8AAAD/AAAA/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t
6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p
5v/t6eb/nJmY/wMDA/8AAAD/AAAA/wAAAP8DAwP/m5iW/+3p5v/t6eb/7enm/1hWVf8AAAD/AAAA
/wAAAP8DBgX/arqX/3/dtP9/3bT/f920/3/dtP9/3bT/f920/wAAAP8AAAD/AAAA/wAAAP9ugv//
boL//26C//9ugv//boL//26C//9cbdf/AwMH/wAAAP8AAAD/AAAA/1dWVf/t6eb/7enm/+3p5v/t
6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/5yZmP8DAwP/AAAA/wAAAP8AAAD/AAAA/wAA
AP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA
/wAAAP8AAAD/AAAA/wAAAP/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/wAAAP8AAAD/
AAAA/wAAAP////8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wAA
AAD/AAAA/wAAAP8AAAD/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p
5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm
/5yZmP8DAwP/AAAA/wAAAP8AAAD/AwMD/5uYlv/t6eb/7enm/+3p5v/t6eb/29jV/xUUFP8AAAD/
AAAA/wAAAP8dMyn/ftuy/3/dtP9/3bT/f920/3/dtP9/3bT/AAAA/wAAAP8AAAD/AAAA/26C//9u
gv//boL//26C//9ugv//bYH9/xkePP8AAAD/AAAA/wAAAP8UFBT/29fU/+3p5v/t6eb/7enm/+3p
5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/5yZmP8DAwP/AAAA/wAAAP8AAAD/AAAA
/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/
AAAA/wAAAP8AAAD/AAAA/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/AAAA/wAAAP8A
AAD/AAAA/////wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AAAA
AP8AAAD/AAAA/wAAAP/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm
/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v+cmZj/
AwMD/wAAAP8AAAD/AAAA/wMDA/+bmJb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/m5mX/wAAAP8A
AAD/AAAA/wAAAP9KgWn/f920/3/dtP9/3bT/f920/3/dtP8AAAD/AAAA/wAAAP8AAAD/boL//26C
//9ugv//boL//26C//9ATJX/AAAA/wAAAP8AAAD/AAAA/5uYl//t6eb/7enm/+3p5v/t6eb/7enm
/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/5yZmP8DAwP/AAAA/wAAAP8AAAD/
AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8A
AAD/AAAA/wAAAP8AAAD/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v8AAAD/AAAA/wAA
AP8AAAD/////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8AAAAA
/wAAAP8AAAD/AAAA/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/
7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/nJmY/wMDA/8A
AAD/AAAA/wAAAP8DAwP/m5iW/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/s6OX/R0ZF/wAA
AP8AAAD/AAAA/wYLCf9wxJ//f920/3/dtP9/3bT/f920/wAAAP8AAAD/AAAA/wAAAP9ugv//boL/
/26C//9ugv//YXPi/wYHDv8AAAD/AAAA/wAAAP9GRUT/7Ojl/+3p5v/t6eb/7enm/+3p5v/t6eb/
7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/5yZmP8DAwP/AAAA/wAAAP8A
AAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAA
AP8AAAD/AAAA/wAAAP/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/wAAAP8AAAD/AAAA
/wAAAP////8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wAAAAD/
AAAA/wAAAP8AAAD/7enm/+3p5v/t6eb/7enm/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8A
AAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAA
AP8AAAD/AwMD/5uYlv/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/Sz8z/DQ0M
/wAAAP8AAAD/AAAA/yVBNf9+3LP/f920/3/dtP9/3bT/AAAA/wAAAP8AAAD/AAAA/26C//9ugv//
boL//26B/v8gJ0z/AAAA/wAAAP8AAAD/DAwM/9LOzP/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t
6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p
5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm
/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/AAAA/wAAAP8AAAD/
AAAA/////wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AAAAAP8A
AAD/AAAA/wAAAP/t6eb/7enm/+3p5v/t6eb/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAA
AP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA
/wMDA/+bmJb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v+LiIb/
AAAA/wAAAP8AAAD/AAAA/1KQdv9/3bT/f920/3/dtP8AAAD/AAAA/wAAAP8AAAD/boL//26C//9u
gv//SFWn/wAAAP8AAAD/AAAA/wAAAP+KiIb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p
5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm
/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/
7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v8AAAD/AAAA/wAAAP8A
AAD/////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8AAAAA/wAA
AP8AAAD/AAAA/+3p5v/t6eb/7enm/+3p5v8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA
/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8DAwP/
m5iW/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+vn5P83
Nzb/AAAA/wAAAP8AAAD/CxMP/3XMpv9/3bT/f920/wAAAP8AAAD/AAAA/wAAAP9ugv//boL//2Z4
7P8JCxb/AAAA/wAAAP8AAAD/NzY1/+vn5P/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm
/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/
7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t
6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/wAAAP8AAAD/AAAA/wAA
AP////8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wAAAAD/AAAA
/wAAAP8AAAD/7enm/+3p5v/t6eb/7enm/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/
AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AwMD/5uYlv/t
6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/8fE
wf8HBgb/AAAA/wAAAP8AAAD/LlFC/3/dtP9/3bT/AAAA/wAAAP8AAAD/AAAA/26C//9ugv//KDBf
/wAAAP8AAAD/AAAA/wYGBv/HxMH/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/
7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t
6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p
5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/AAAA/wAAAP8AAAD/AAAA
/////wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AAAAAP8AAAD/
AAAA/wAAAP/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t
6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p
5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm
/3p4dv8AAAD/AAAA/wAAAP8AAAD/W6CC/3/dtP8AAAD/AAAA/wAAAP8AAAD/boL//09euf8AAAD/
AAAA/wAAAP8AAAD/eXd1/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t
6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/wAAAP8AAAD/AAAA/wAA
AP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/+3p5v/t6eb/7enm/+3p5v8AAAD/AAAA
/wAAAP8AAAD/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v8AAAD/AAAA/wAAAP8AAAD/
////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8AAAAA/wAAAP8A
AAD/AAAA/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p
5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm
/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/
6OTh/yopKf8AAAD/AAAA/wAAAP8QHBf/edOs/wAAAP8AAAD/AAAA/wAAAP9pfPT/DhAh/wAAAP8A
AAD/AAAA/ykpKP/o5OH/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p
5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/AAAA/wAAAP8AAAD/AAAA
/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/7enm/+3p5v/t6eb/7enm/wAAAP8AAAD/
AAAA/wAAAP/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/wAAAP8AAAD/AAAA/wAAAP//
//8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wAAAAD/AAAA/wAA
AP8AAAD/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm
/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/
7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t
6eb/ure1/wICAv8AAAD/AAAA/wAAAP83YU//AAAA/wAAAP8AAAD/AAAA/zA5cf8AAAD/AAAA/wAA
AP8CAgL/ure0/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm
/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v8AAAD/AAAA/wAAAP8AAAD/
AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP/t6eb/7enm/+3p5v/t6eb/AAAA/wAAAP8A
AAD/AAAA/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/AAAA/wAAAP8AAAD/AAAA////
/wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AAAAAP8AAAD/AAAA
/wAAAP/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/
7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t
6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p
5v/t6eb/aWdm/wAAAP8AAAD/AAAA/wECAv8AAAD/AAAA/wAAAP8AAAD/AQEC/wAAAP8AAAD/AAAA
/2hmZf/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/
7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/wAAAP8AAAD/AAAA/wAAAP8A
AAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/+3p5v/t6eb/7enm/+3p5v8AAAD/AAAA/wAA
AP8AAAD/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v8AAAD/AAAA/wAAAP8AAAD/////
AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8AAAAA/wAAAP8AAAD/
AAAA/+3p5v/t6eb/7enm/+3p5v8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8A
AAD/AAAA/wAAAP/t6eb/7enm/+3p5v/t6eb/AAAA/wAAAP8AAAD/AAAA/+3p5v/t6eb/7enm/+3p
5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm
/+3p5v/i39z/Hh4d/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8eHR3/
4t/c/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t
6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p
5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm
/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/wAAAP8AAAD/AAAA/wAAAP////8A
////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wAAAAD/AAAA/wAAAP8A
AAD/7enm/+3p5v/t6eb/7enm/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAA
AP8AAAD/AAAA/+3p5v/t6eb/7enm/+3p5v8AAAD/AAAA/wAAAP8AAAD/7enm/+3p5v/t6eb/7enm
/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/
7enm/+3p5v+sqaf/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/6uppv/t
6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p
5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm
/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/
7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/AAAA/wAAAP8AAAD/AAAA/////wD/
//8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AAAAAP8AAAD/AAAA/wAA
AP/t6eb/7enm/+3p5v/t6eb/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA
/wAAAP8AAAD/7enm/+3p5v/t6eb/7enm/wAAAP8AAAD/AAAA/wAAAP/t6eb/7enm/+3p5v/t6eb/
7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t
6eb/7enm/+3p5v9YVlX/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP9XVlX/7enm/+3p
5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm
/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/
7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t
6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v8AAAD/AAAA/wAAAP8AAAD/////AP//
/wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8AAAAA/wAAAP8AAAD/AAAA
/+3p5v/t6eb/7enm/+3p5v8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/
AAAA/wAAAP/t6eb/7enm/+3p5v/t6eb/AAAA/wAAAP8AAAD/AAAA/+3p5v/t6eb/7enm/+3p5v/t
6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p
5v/t6eb/7enm/9vY1f8VFBT/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/FBQU/9vX1P/t6eb/7enm
/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/
7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t
6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p
5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/wAAAP8AAAD/AAAA/wAAAP////8A////
AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wAAAAD/AAAA/wAAAP8AAAD/
7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t
6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p
5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm
/+3p5v/t6eb/7enm/5uZl/8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP+bmJf/7enm/+3p5v/t6eb/
7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t
6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v8AAAD/AAAA/wAAAP8AAAD/AAAA/wAA
AP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA
/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/AAAA/wAAAP8AAAD/AAAA/////wD///8A
////AP///wD///8A////AP///wD///8A////AP///wD///8A////AAAAAP8AAAD/AAAA/wAAAP/t
6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p
5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm
/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/
7enm/+3p5v/t6eb/7Ojl/0dGRf8AAAD/AAAA/wAAAP8AAAD/RkVE/+zo5f/t6eb/7enm/+3p5v/t
6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p
5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA
/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/
7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v8AAAD/AAAA/wAAAP8AAAD/////AP///wD/
//8A////AP///wD///8A////AP///wD///8A////AP///wD///8AAAAA/wAAAP8AAAD/AAAA/+3p
5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm
/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/
7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t
6eb/7enm/+3p5v/t6eb/0s/M/w0NDP8AAAD/AAAA/wwMDP/Szsz/7enm/+3p5v/t6eb/7enm/+3p
5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm
/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/
AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP/t
6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/wAAAP8AAAD/AAAA/wAAAP////8A////AP//
/wD///8A////AP///wD///8A////AP///wD///8A////AP///wAAAAD/AAAA/wAAAP8AAAD/7enm
/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/
7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t
6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p
5v/t6eb/7enm/+3p5v/t6eb/i4iG/wAAAP8AAAD/ioiG/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm
/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/
7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8A
AAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/+3p
5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/AAAA/wAAAP8AAAD/AAAA/////wD///8A////
AP///wD///8A////AP///wD///8A////AP///wD///8A////AAAAAP8AAAD/AAAA/wAAAP/t6eb/
7enm/+3p5v/t6eb/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8A
AAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP/t6eb/7enm/+3p5v/t6eb/7enm/+3p
5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm
/+3p5v/t6eb/7enm/+3p5v/r5+T/Nzc2/zc2Nf/r5+T/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/
7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t
6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p
5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm
/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v8AAAD/AAAA/wAAAP8AAAD/////AP///wD///8A
////AP///wD///8A////AP///wD///8A////AP///wD///8AAAAA/wAAAP8AAAD/AAAA/+3p5v/t
6eb/7enm/+3p5v8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAA
AP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm
/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/
7enm/+3p5v/t6eb/7enm/+3p5v/HxMH/x8TB/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t
6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p
5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm
/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/
7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/wAAAP8AAAD/AAAA/wAAAP////8A////AP///wD/
//8A////AP///wD///8A////AP///wD///8A////AP///wAAAAD/AAAA/wAAAP8AAAD/7enm/+3p
5v/t6eb/7enm/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA
/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/
7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t
6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p
5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm
/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/
7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t
6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/AAAA/wAAAP8AAAD/AAAA/////wD///8A////AP//
/wD///8A////AP///wD///8A////AP///wD///8A////AAAAAP8AAAD/AAAA/wAAAP/t6eb/7enm
/+3p5v/t6eb/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/
AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t
6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p
5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm
/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/
7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t
6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p
5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v8AAAD/AAAA/wAAAP8AAAD/////AP///wD///8A////
AP///wD///8A////AP///wD///8A////AP///wD///8AAAAA/wAAAP8AAAD/AAAA/+3p5v/t6eb/
7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t
6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p
5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm
/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/
7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t
6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p
5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm
/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/wAAAP8AAAD/AAAA/wAAAP////8A////AP///wD///8A
////AP///wD///8A////AP///wD///8A////AP///wAAAAD/AAAA/wAAAP8AAAD/7enm/+3p5v/t
6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p
5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm
/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/
7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t
6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p
5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm
/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/
7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/AAAA/wAAAP8AAAD/AAAA/////wD///8A////AP///wD/
//8A////AP///wD///8A////AP///wD///8A////AAAAAP8AAAD/AAAA/wAAAP/t6eb/7enm/+3p
5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm
/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/
7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t
6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p
5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm
/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/
7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t
6eb/7enm/+3p5v/t6eb/7enm/+3p5v8AAAD/AAAA/wAAAP8AAAD/////AP///wD///8A////AP//
/wD///8A////AP///wD///8A////AP///wD///8AAAAA/wAAAP8AAAD/AAAA/+3p5v/t6eb/7enm
/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/
7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t
6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p
5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm
/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/
7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t
6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p5v/t6eb/7enm/+3p
5v/t6eb/7enm/+3p5v/t6eb/7enm/wAAAP8AAAD/AAAA/wAAAP////8A////AP///wD///8A////
AP///wD///8A////AP///wDZ2dkmT09PsAwMDPMAAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/
AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8A
AAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAA
AP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA
/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/
AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8A
AAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAA
AP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA
/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wwMDPNQUFCv2dnZJv///wD///8A
////AP///wD///8A2traJREREe4AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8A
AAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAA
AP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA
/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/
AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8A
AAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAA
AP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA
/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/
AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8RERHu2dnZJv///wD/
//8A////AP///wBPT0+wAAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAA
AP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA
/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/
AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8A
AAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAA
AP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA
/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/
AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8A
AAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP9QUFCv////AP//
/wD///8A////AAwMDPMAAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA
/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/
AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8A
AAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAA
AP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA
/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/
AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8A
AAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAA
AP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wwMDPP///8A////
AP///wD///8AAAAA/wAAAP8AAAD/AAAA/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/
2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z
0cz/2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/2dHM/9nR
zP/Z0cz/2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/2dHM
/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/
2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z
0cz/2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/2dHM/9nR
zP/Z0cz/2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/2dHM
/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/AAAA/wAAAP8AAAD/AAAA/////wD///8A
////AP///wAAAAD/AAAA/wAAAP8AAAD/2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z
0cz/2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/2dHM/9nR
zP/Z0cz/2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/2dHM
/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/
2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z
0cz/2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/2dHM/9nR
zP/Z0cz/2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/2dHM
/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/
2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/2dHM/9nRzP8AAAD/AAAA/wAAAP8AAAD/////AP///wD/
//8A////AAAAAP8AAAD/AAAA/wAAAP/Z0cz/2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/2dHM/9nR
zP/Z0cz/2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/2dHM
/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/
2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z
0cz/2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/2dHM/9nR
zP/Z0cz/2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/2dHM
/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/
2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z
0cz/2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/2dHM/wAAAP8AAAD/AAAA/wAAAP////8A////AP//
/wD///8AAAAA/wAAAP8AAAD/AAAA/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/2dHM
/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/
2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z
0cz/2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/2dHM/9nR
zP/Z0cz/2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/2dHM
/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/
2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z
0cz/2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/2dHM/9nR
zP/Z0cz/2dHM/9nRzP/Z0cz/2dHM/9nRzP/Z0cz/AAAA/wAAAP8AAAD/AAAA/////wD///8A////
AP///wAMDAzzAAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/
AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8A
AAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAA
AP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA
/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/
AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8A
AAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAA
AP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA
/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8MDAzz////AP///wD///8A
////AFFRUa4AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8A
AAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAA
AP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA
/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/
AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8A
AAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAA
AP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA
/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/
AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/09PT7D///8A////AP///wD/
//8A2NjYJxAQEO8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAA
AP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA
/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/
AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8A
AAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAA
AP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA
/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/
AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8A
AAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8RERHu2dnZJv///wD///8A////AP//
/wD///8A2NjYJ1BQUK8MDAzzAAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA
/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/
AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8A
AAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAA
AP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA
/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/
AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8A
AAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAA
AP8AAAD/AAAA/wAAAP8AAAD/AAAA/wAAAP8MDAzzT09PsNnZ2Sb///8A////AP///wD///8A////
AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A
////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD/
//8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP//
/wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////
AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A
////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD/
//8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP//
/wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////
AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A
////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD/
//8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP//
/wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////
AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A
////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD/
//8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP//
/wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////
AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8A
////AP///wD///8A////AP///wD///8A////AP///wD///8A////AP///wD///8AAAAAAAAAAAAA
AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA=
"""
icondata = base64.b64decode(icon)
tempFile = "icon.ico"
iconfile = open(tempFile, "wb")
iconfile.write(icondata)
iconfile.close()
show =1

def dtos(dd):
    mult = -1 if dd < 0 else 1
    mnt, sec = divmod(abs(dd) * 3600, 60)
    deg, mnt = divmod(mnt, 60)
    return f"{int(mult * deg)}°{int(mult * mnt)}'{round(mult * sec, 2)}\""
def Reverse(tuples):
    new_tup = tuples[::-1]
    return new_tup
def callback(url):
    webbrowser.open_new(url)
def importfromcad():
    if show == 1:
        print("importfromcad ######################")
    global ox,oy,px,py,oxx,oyy,aa,Filename,Filepath,errror,coco1,coco2,acad
    acad = Autocad(create_if_not_exists=True)
    Filename = acad.doc.Name
    Filepath = acad.doc.path
    ipo = 1
    errror = 0
    for polygond in acad.iter_objects("Polyline"):
        if ipo == 1:
            polygondmain = polygond
        elif ipo == 2:
            polygond4p = polygond
        else:
            messagebox.showerror('خطأ', 'يوجد اكثر من شكلين')
            errror = 1
        ipo += 1
    if show == 1:
        print("الشكل الرئيسي")
        print("الاسم: " + "\n" + str(polygondmain.ObjectName))
        print("الاحداثيات: " + "\n" + str(polygondmain.Coordinates))
        print("المساحة: " + "\n" + str(polygondmain.Area))
    polygond1 = polygondmain
    aa = polygond1.Area
    mainpo1 = polygond1.Coordinates
    mainpo2 = list(mainpo1)
    mainpo3, ox, oy = [], [], []
    if polygond1.ObjectName == "AcDb2dPolyline":
        xx1 = 3
    elif polygond1.ObjectName == "AcDbPolyline":
        xx1 = 2
    n1 = len(mainpo2) / xx1
    for ix in range(0, int(n1)):
        ix1 = ix * xx1
        ix2 = ix * xx1 + 1
        mainpo3.append((mainpo2[ix1], mainpo2[ix2]))
    mainpo4 = list(dict.fromkeys(mainpo3))
    for i in mainpo4:
        no1 = list(i)
        ox.append(no1[0])
        oy.append(no1[1])
    oxx , oyy = [] , []
    oxx= ox.copy()
    oyy = oy.copy()
    ox = [round(x, 4) for x in ox]
    oy = [round(x, 4) for x in oy]
    if show == 1:
        print("قوائم احداثيات الشكل الرئيسي")
        print("السيني:" + "\n" + str(ox))
        print("الصادي:" + "\n" + str(oy))
        print("المساحة:" + "\n" + str(aa))
    # الشكل الثاني
    if show == 1:
        print("الشكل الثانوي")
        print("الاسم: " + "\n" + str(polygond4p.ObjectName))
        print("الاحداثيات: " + "\n" + str(polygond4p.Coordinates))
        print("المساحة: " + "\n" + str(polygond4p.Area))
    polygond2 = polygond4p
    if len(polygond2.Coordinates) != 8:
        messagebox.showerror('خطأ', 'يجب ان يحتوي مضلع الاتجاهات علي 4 نقاط')
        errror = 1
    xx2 = 2
    p4po1 = polygond2.Coordinates
    p4po2 = list(p4po1)
    n2 = 4
    px = [p4po2[0], p4po2[2], p4po2[4], p4po2[6]]
    py = [p4po2[1], p4po2[3], p4po2[5], p4po2[7]]
    for i in range(0, len(px)):
        px[i] = round(px[i], 4)
    for i in range(0, len(py)):
        py[i] = round(py[i], 4)
    if show == 1:
        print("قوائم احداثيات الشكل الثانوي")
        print("السيني:" + "\n" + str(px))
        print("الصادي:" + "\n" + str(py))
    p1, p2 = [], []
    for i in range(0, len(px)):
        p2.append(px[i])
        p2.append(py[i])
    for i in range(0, len(ox)):
        p1.append(ox[i])
        p1.append(oy[i])
    p3 = array.array("d", p1)
    p4 = array.array("d", p2)
    # if polygond1.ObjectName == "AcDb2dPolyline":
    pl = acad.model.AddLightWeightPolyline(p3)
    pl.Closed = True
    pl.Color = 10
    pl2 = acad.model.AddLightWeightPolyline(p4)
    coco = polygondmain.Coordinate(1)
    coco1 = int(coco[0]) + 50
    coco2 = coco[1]
    polygond4p.Delete()
    polygondmain.Delete()
def co1():
    importfromcad()
    if show == 1:
        print("co1 ###############################################")
    global aa,Filename,errror
    global oox
    global ooy
    global ppx
    global ppy
    global seq
    global ld1
    global ld2
    global cord1
    global copyw
    global cord2
    k1 = box3.get()
    k1 = float(k1)
    k2 = box4.get()
    k2 = float(k2)
    oox = oxx.copy()
    ooy = oyy.copy()
    if show ==1:
        print("احداثيات المستخدمة في الطباعة")
        print("oox: "+str(oox))
        print("ooy: " + str(ooy))
    if show ==1:
        print("احداثيات الشكل الرئيسي")
        print("ox: "+str(ox))
        print("oy: " + str(oy))
    if show ==1:
        print("احداثيات الشكل الثانوي")
        print("px: "+str(px))
        print("py: " + str(py))
    ppx = px.copy()
    ppy = py.copy()
    # تم استخراج الاحداثيات الاربعة
    i4 = 0
    ld2 = [0, 0, 0, 0]
    maxp = ox.__len__()
    while i4 < maxp:
        if ox[i4] == px[0] and oy[i4] == py[0]:
            ld2[0] = i4 + 1
        if ox[i4] == px[1] and oy[i4] == py[1]:
            ld2[1] = i4 + 1
        if ox[i4] == px[2] and oy[i4] == py[2]:
            ld2[2] = i4 + 1
        if ox[i4] == px[3] and oy[i4] == py[3]:
            ld2[3] = i4 + 1
        i4 += 1
    ld1 = ld2.copy()
    ld2.sort()
    if show ==1:
        print("ترتيب نقاط الاربعة اتجاهات")
        print("ld1: "+str(ld1))
        print("ld2: " + str(ld2))
    nex,sex,eex,wex=1,1,1,1
    if ld1[0] == ld1[1]:
        eex=0
    if ld1[1] == ld1[2]:
        sex = 0
    if ld1[2] == ld1[3]:
        wex=0
    if ld1[3] == ld1[0]:
        nex=0
    if show ==1:
        print("تحديد وجود اتجاه من عدمه")
        print("nex: " + str(nex))
        print("sex: " + str(sex))
        print("eex: " + str(eex))
        print("wex: " + str(wex))
    # تم تحديد نقاط الاضلاع الرئيسية
    seq = 0
    if ld2[0] == ld1[0] and ld2[1] == ld1[1] and ld2[0] != ld2[1]:
        seq = 1
    elif ld2[0] == ld1[1] and ld2[1] == ld1[2]and ld2[0] != ld2[1]:
        seq = 1
    elif ld2[0] == ld1[2] and ld2[1] == ld1[3]and ld2[0] != ld2[1]:
        seq = 1
    elif ld2[0] == ld1[3] and ld2[1] == ld1[0]and ld2[0] != ld2[1]:
        seq = 1
    elif ld2[1] == ld1[0] and ld2[2] == ld1[1] and ld1[0] != ld1[1]:
        seq = 1
    elif ld2[1] == ld1[1] and ld2[2] == ld1[2]and ld1[1] != ld1[2]:
        seq = 1
    elif ld2[1] == ld1[2] and ld2[2] == ld1[3]and ld1[2] != ld1[3]:
        seq = 1
    elif ld2[1] == ld1[3] and ld2[2] == ld1[0]and ld1[3] != ld1[0]:
        seq = 1
    else:
        seq = 2
    if show ==1:
        print("ترتيب رسم الشكل مع او عكس (1=مع عقارب الساعة)")
        print("seq: "+str(seq))
    # تم تحديد هل اتجاه الرسم مع او عكس عقارب الساعة
    cas1 = 0
    if seq == 1 and ld1[0] == ld2[0]:
        cas1 = 1
    elif seq == 1 and ld1[1] == ld2[0]:
        cas1 = 2
    elif seq == 1 and ld1[2] == ld2[0]:
        cas1 = 3
    elif seq == 1 and ld1[3] == ld2[0]:
        cas1 = 4
    elif seq == 2 and ld1[0] == ld2[0]:
        cas1 = 5
    elif seq == 2 and ld1[1] == ld2[0]:
        cas1 = 6
    elif seq == 2 and ld1[2] == ld2[0]:
        cas1 = 7
    elif seq == 2 and ld1[3] == ld2[0]:
        cas1 = 8
    if show ==1:
        print("تحديد حالة الشكل")
        print("cas1: "+str(cas1))
        #دليل حالة الشكل
        #1 مع عقارب الساعة ويبدأ من النقطة الاولي
        #2 مع عقارب الساعة ويبدأ من النقطة الثانية
        #3 مع عقارب الساعة ويبدأ من النقطة الثالثة
        #4 مع عقارب الساعة ويبدأ من النقطة الرابعة
        #5 عكس عقارب الساعة ويبدأ من النقطة الاولي
        #6 عكس عقارب الساعة ويبدأ من النقطة الثانية
        #7 عكس عقارب الساعة ويبدأ من النقطة الثالثة
        #8 عكس عقارب الساعة ويبدأ من النقطة الرابعة
    # انتهي تحديد نظام الاتجاهات
    w1, w2, w3, w4, t1, t2, t3, t41, t42 = [], [], [], [], [], [], [], [], []
    t1 = range(ld2[0], ld2[1] + 1)
    t2 = range(ld2[1], ld2[2] + 1)
    t3 = range(ld2[2], ld2[3] + 1)
    t41 = range(ld2[3], maxp + 1)
    t42 = range(1, ld2[0] + 1)
    for item in t1:
        w1.append(item)
    for item in t2:
        w2.append(item)
    for item in t3:
        w3.append(item)
    for item in t41:
        w4.append(item)
    for item in t42:
        w4.append(item)
    if show ==1:
        print("تحديد نقاط الاربع اتجاهات بدون ترتيب")
        print("w1: "+str(w1))
        print("w2: " + str(w2))
        print("w3: " + str(w3))
        print("w4: " + str(w4))
    # انتهي جزء التتابع
    ni, si, ei, wi = [], [], [], []
    if cas1 == 1:
        ni = w4.copy()
        ni.reverse()
        si = w2
        ei = w1
        wi = w3.copy()
        wi.reverse()
    elif cas1 == 2:
        ni = w3.copy()
        ni.reverse()
        si = w1
        ei = w4
        wi = w2.copy()
        wi.reverse()
    elif cas1 == 3:
        ni = w2.copy()
        ni.reverse()
        si = w4
        ei = w3
        wi = w1.copy()
        wi.reverse()
    elif cas1 == 4:
        ni = w1.copy()
        ni.reverse()
        si = w3
        ei = w2
        wi = w4.copy()
        wi.reverse()
    elif cas1 == 5:
        ni = w1
        si = w3.copy()
        si.reverse()
        ei = w4.copy()
        ei.reverse()
        wi = w2
    elif cas1 == 6:
        ni = w2
        si = w4.copy()
        si.reverse()
        ei = w1.copy()
        ei.reverse()
        wi = w3
    elif cas1 == 7:
        ni = w3
        si = w1.copy()
        si.reverse()
        ei = w2.copy()
        ei.reverse()
        wi = w4
    elif cas1 == 8:
        ni = w4
        si = w2.copy()
        si.reverse()
        ei = w3.copy()
        ei.reverse()
        wi = w1
    if show == 1:
        print("تحديد نقاط الاربع اتجاهات بترتيب")
        print("ni: " + str(ni))
        print("si: " + str(si))
        print("ei: " + str(ei))
        print("wi: " + str(wi))

    # انتي الترتيب بشكل كامل
    npx, npy, spx, spy, epx, epy, wpx, wpy = [], [], [], [], [], [], [], []
    for item in ni:
        npx.append(ox[item - 1])
        npy.append(oy[item - 1])
    for item in si:
        spx.append(ox[item - 1])
        spy.append(oy[item - 1])
    for item in ei:
        epx.append(ox[item - 1])
        epy.append(oy[item - 1])
    for item in wi:
        wpx.append(ox[item - 1])
        wpy.append(oy[item - 1])
    if show == 1:
        print("مركبات الشمال")
        print("npx: " + str(npx))
        print("npy: " + str(npy))
        print("مركبات الجنوب")
        print("spx: " + str(spx))
        print("spy: " + str(spy))
        print("مركبات الشرق")
        print("epx: " + str(epx))
        print("epy: " + str(epy))
        print("مركبات الغرب")
        print("wpx: " + str(wpx))
        print("wpy: " + str(wpy))
    # تم تحديد احداثيات كل ضلع
    for x in range(0, 3):
        ncx, ncy, scx, scy, ecx, ecy, wcx, wcy = [], [], [], [], [], [], [], []
        p1, p2, p3, p4, p5, p6, p7, p8 = 0, 0, 0, 0, 0, 0, 0, 0
        while p1 < npx.__len__() - 1:
            ncx.append(npx[p1] - npx[p1 + 1])
            p1 += 1
        while p2 < npy.__len__() - 1:
            ncy.append(npy[p2] - npy[p2 + 1])
            p2 += 1
        while p3 < spx.__len__() - 1:
            scx.append(spx[p3] - spx[p3 + 1])
            p3 += 1
        while p4 < spy.__len__() - 1:
            scy.append(spy[p4] - spy[p4 + 1])
            p4 += 1
        while p5 < epx.__len__() - 1:
            ecx.append(epx[p5] - epx[p5 + 1])
            p5 += 1
        while p6 < epy.__len__() - 1:
            ecy.append(epy[p6] - epy[p6 + 1])
            p6 += 1
        while p7 < wpx.__len__() - 1:
            wcx.append(wpx[p7] - wpx[p7 + 1])
            p7 += 1
        while p8 < wpy.__len__() - 1:
            wcy.append(wpy[p8] - wpy[p8 + 1])
            p8 += 1
        # انتهي التغيرات دلتا
        nq, sq, eq, wq = [], [], [], []
        q1, q2, q3, q4 = 0, 0, 0, 0
        while q1 < ncx.__len__():
            if ncx[q1] > 0 and ncy[q1] > 0:
                nq.append(3)
            elif ncx[q1] > 0 and ncy[q1] < 0:
                nq.append(4)
            elif ncx[q1] < 0 and ncy[q1] < 0:
                nq.append(1)
            elif ncx[q1] < 0 and ncy[q1] > 0:
                nq.append(2)
            elif ncx[q1] == 0 and ncy[q1] > 0:
                nq.append(8)
            elif ncx[q1] > 0 and ncy[q1] == 0:
                nq.append(5)
            elif ncx[q1] == 0 and ncy[q1] < 0:
                nq.append(6)
            elif ncx[q1] < 0 and ncy[q1] == 0:
                nq.append(7)
            q1 += 1
        while q2 < scx.__len__():
            if scx[q2] > 0 and scy[q2] > 0:
                sq.append(3)
            elif scx[q2] > 0 and scy[q2] < 0:
                sq.append(4)
            elif scx[q2] < 0 and scy[q2] < 0:
                sq.append(1)
            elif scx[q2] < 0 and scy[q2] > 0:
                sq.append(2)
            elif scx[q2] == 0 and scy[q2] > 0:
                sq.append(8)
            elif scx[q2] > 0 and scy[q2] == 0:
                sq.append(5)
            elif scx[q2] == 0 and scy[q2] < 0:
                sq.append(6)
            elif scx[q2] < 0 and scy[q2] == 0:
                sq.append(7)
            q2 += 1
        while q3 < ecx.__len__():
            if ecx[q3] > 0 and ecy[q3] > 0:
                eq.append(3)
            elif ecx[q3] > 0 and ecy[q3] < 0:
                eq.append(4)
            elif ecx[q3] < 0 and ecy[q3] < 0:
                eq.append(1)
            elif ecx[q3] < 0 and ecy[q3] > 0:
                eq.append(2)
            elif ecx[q3] == 0 and ecy[q3] > 0:
                eq.append(8)
            elif ecx[q3] > 0 and ecy[q3] == 0:
                eq.append(5)
            elif ecx[q3] == 0 and ecy[q3] < 0:
                eq.append(6)
            elif ecx[q3] < 0 and ecy[q3] == 0:
                eq.append(7)
            q3 += 1
        while q4 < wcx.__len__():
            if wcx[q4] > 0 and wcy[q4] > 0:
                wq.append(3)
            elif wcx[q4] > 0 and wcy[q4] < 0:
                wq.append(4)
            elif wcx[q4] < 0 and wcy[q4] < 0:
                wq.append(1)
            elif wcx[q4] < 0 and wcy[q4] > 0:
                wq.append(2)
            elif wcx[q4] == 0 and wcy[q4] > 0:
                wq.append(8)
            elif wcx[q4] > 0 and wcy[q4] == 0:
                wq.append(5)
            elif wcx[q4] == 0 and wcy[q4] < 0:
                wq.append(6)
            elif wcx[q4] < 0 and wcy[q4] == 0:
                wq.append(7)
            q4 += 1
        if show == 1:
            print("الربع لكل ضلع")
            print("nq: " + str(nq))
            print("sq: " + str(sq))
            print("eq: " + str(eq))
            print("wq: " + str(wq))
            #دليل حالة الضلع
            #1 شمال شرقي
            #2 جنوب شرقي
            #3 جنوب غربي
            #4 شمال غربي
            #5 غرب تماما
            #6 شمال تماما
            #7 شرق تماما
            #8 جنوب تماما
        # انت    هي تحديد الربع
        nr, sr, er, wr = [], [], [], []
        e1, e2, e3, e4 = 0, 0, 0, 0
        while e1 < ncx.__len__():
            if nq[e1] == 1:
                nr.append(math.degrees(+math.atan(ncx[e1] / ncy[e1])))
            elif nq[e1] == 2:
                nr.append(math.degrees(+math.atan(ncx[e1] / ncy[e1])) + 180)
            elif nq[e1] == 3:
                nr.append(math.degrees(+math.atan(ncx[e1] / ncy[e1])) + 180)
            elif nq[e1] == 4:
                nr.append(math.degrees(+math.atan(ncx[e1] / ncy[e1])) + 360)
            elif nq[e1] == 5:
                nr.append(270)
            elif nq[e1] == 6:
                nr.append(360)
            elif nq[e1] == 7:
                nr.append(90)
            elif nq[e1] == 8:
                nr.append(180)
            e1 += 1
        while e2 < scx.__len__():
            if sq[e2] == 1:
                sr.append(math.degrees(+math.atan(scx[e2] / scy[e2])))
            elif sq[e2] == 2:
                sr.append(math.degrees(+math.atan(scx[e2] / scy[e2])) + 180)
            elif sq[e2] == 3:
                sr.append(math.degrees(+math.atan(scx[e2] / scy[e2])) + 180)
            elif sq[e2] == 4:
                sr.append(math.degrees(+math.atan(scx[e2] / scy[e2])) + 360)
            elif sq[e2] == 5:
                sr.append(270)
            elif sq[e2] == 6:
                sr.append(360)
            elif sq[e2] == 7:
                sr.append(90)
            elif sq[e2] == 8:
                sr.append(180)
            e2 += 1
        while e3 < ecx.__len__():
            if eq[e3] == 1:
                er.append(math.degrees(+math.atan(ecx[e3] / ecy[e3])))
            elif eq[e3] == 2:
                er.append(math.degrees(+math.atan(ecx[e3] / ecy[e3])) + 180)
            elif eq[e3] == 3:
                er.append(math.degrees(+math.atan(ecx[e3] / ecy[e3])) + 180)
            elif eq[e3] == 4:
                er.append(math.degrees(+math.atan(ecx[e3] / ecy[e3])) + 360)
            elif eq[e3] == 5:
                er.append(270)
            elif eq[e3] == 6:
                er.append(360)
            elif eq[e3] == 7:
                er.append(90)
            elif eq[e3] == 8:
                er.append(180)
            e3 += 1
        while e4 < wcx.__len__():
            if wq[e4] == 1:
                wr.append(math.degrees(+math.atan(wcx[e4] / wcy[e4])))
            elif wq[e4] == 2:
                wr.append(math.degrees(+math.atan(wcx[e4] / wcy[e4])) + 180)
            elif wq[e4] == 3:
                wr.append(math.degrees(+math.atan(wcx[e4] / wcy[e4])) + 180)
            elif wq[e4] == 4:
                wr.append(math.degrees(+math.atan(wcx[e4] / wcy[e4])) + 360)
            elif wq[e4] == 5:
                wr.append(270)
            elif wq[e4] == 6:
                wr.append(360)
            elif wq[e4] == 7:
                wr.append(90)
            elif wq[e4] == 8:
                wr.append(180)
            e4 += 1
        if show == 1:
            print("انحراف لكل ضلع")
            print("nr: " + str(nr))
            print("sr: " + str(sr))
            print("er: " + str(er))
            print("wr: " + str(wr))
        # تم     جزء الانحرافات
        na, sa, ea, wa=[],[],[],[]
        if nex ==0 :
            wa, ea,sa  = [wr[0] - er[0]], [wr[0] - er[0]],[er[-1] - sr[0] + 180]
        elif sex==0:
            na, ea, wa = [nr[0] - er[0]],[nr[0] - er[0]] ,[wr[0] - nr[-1] + 180]
        elif eex==0:
            na, sa, wa = [nr[0] - sr[0]],[nr[0] - sr[0]] ,[wr[0] - nr[-1] + 180]
        elif wex==0:
            na, ea, sa = [nr[0] - er[0]],[nr[0] - er[0]] ,[er[-1] - sr[0] + 180]
        else:
            na, sa, ea, wa = [nr[0] - er[0]], [er[-1] - sr[0] + 180], [nr[0] - er[0]], [wr[0] - nr[-1] + 180]
        a1, a2, a3, a4 = 1, 1, 1, 1

        while a1 < nr.__len__():
            a5 = nr[a1] - nr[a1 - 1] + 180
            if a5 < 0:
                a5 += 360
            elif a5 > 360:
                a5 -= 360
            na.append(a5)
            a1 += 1
        while a2 < sr.__len__():
            a6 = -sr[a2] + sr[a2 - 1] + 180
            if a6 < 0:
                a6 += 360
            elif a6 > 360:
                a6 -= 360
            sa.append(a6)
            a2 += 1
        while a3 < er.__len__():
            a7 = -er[a3] + er[a3 - 1] + 180
            if a7 < 0:
                a7 += 360
            elif a7 > 360:
                a7 -= 360
            ea.append(a7)
            a3 += 1
        while a4 < wr.__len__():
            a8 = wr[a4] - wr[a4 - 1] + 180
            if a8 < 0:
                a8 += 360
            elif a8 > 360:
                a8 -= 360
            wa.append(a8)
            a4 += 1
        if show == 1:
            print("الزوايا الداخلية لكل ضلع")
            print("na: " + str(na))
            print("sa: " + str(sa))
            print("ea: " + str(ea))
            print("wa: " + str(wa))
        # تم     الانتهاء من الزوايا الداخلية
        www1, www2, www3, www4 = na.__len__() - 1, sa.__len__() - 1, ea.__len__() - 1, wa.__len__() - 1
        while www1 >= 0:
            if k1 < na[www1] < k2:
                npx.remove(npx[www1])
                npy.remove(npy[www1])
            www1 -= 1
        while www2 >= 0:
            if k1 < sa[www2] < k2:
                spx.remove(spx[www2])
                spy.remove(spy[www2])
            www2 -= 1
        while www3 >= 0:
            if k1 < ea[www3] < k2:
                epx.remove(epx[www3])
                epy.remove(epy[www3])
            www3 -= 1
        while www4 >= 0:
            if k1 < wa[www4] < k2:
                wpx.remove(wpx[www4])
                wpy.remove(wpy[www4])
            www4 -= 1

    # تم الانتهاء من حذف الغير لازم

    nl, sl, el, wl = [], [], [], []
    l1, l2, l3, l4 = 0, 0, 0, 0

    while l1 < ncx.__len__():
        l5 = math.sqrt(ncx[l1] * ncx[l1] + ncy[l1] * ncy[l1])
        nl.append(l5)
        l1 += 1
    while l2 < scx.__len__():
        l6 = math.sqrt(scx[l2] * scx[l2] + scy[l2] * scy[l2])
        sl.append(l6)
        l2 += 1
    while l3 < ecx.__len__():
        l7 = math.sqrt(ecx[l3] * ecx[l3] + ecy[l3] * ecy[l3])
        el.append(l7)
        l3 += 1
    while l4 < wcx.__len__():
        l8 = math.sqrt(wcx[l4] * wcx[l4] + wcy[l4] * wcy[l4])
        wl.append(l8)
        l4 += 1
    if show == 1:
        print("الطول لكل ضلع")
        print("nl: " + str(nl))
        print("sl: " + str(sl))
        print("el: " + str(el))
        print("wl: " + str(wl))
    # انتهي اطوال الاضلاع
    nw, sw, ew, ww = [0], [0], [0], [0]
    if nex == 1:
        if 0 < nr[0] < 90:
            nw[0] = 1
        if 90 < nr[0] < 180:
            nw[0] = 2
        if 180 < nr[0] < 270:
            nw[0] = 3
        if 270 < nr[0] < 360:
            nw[0] = 4
        if nr[0] == 0 or nr[0] == 360:
            nw[0] = 5
        if nr[0] == 180:
            nw[0] = 6
        if nr[0] == 270:
            nw[0] = 7
    if sex ==1 :
        if 0 < sr[0] < 90:
            sw[0] = 1
        if 90 < sr[0] < 180:
            sw[0] = 2
        if 180 < sr[0] < 270:
            sw[0] = 3
        if 270 < sr[0] < 360:
            sw[0] = 4
        if sr[0] == 0 or sr[0] == 360:
            sw[0] = 5
        if sr[0] == 180:
            sw[0] = 6
        if sr[0] == 270:
            sw[0] = 7
    if eex==1:
        if 0 < er[0] < 90:
            ew[0] = 8
        if 90 < er[0] < 180:
            ew[0] = 9
        if 180 < er[0] < 270:
            ew[0] = 10
        if 270 < er[0] < 360:
            ew[0] = 11
        if er[0] == 0 or er[0] == 360:
            ew[0] = 12
        if er[0] == 180:
            ew[0] = 13
        if er[0] == 270:
            ew[0] = 14
    if wex ==1:
        if 0 < wr[0] < 90:
            ww[0] = 8
        if 90 < wr[0] < 180:
            ww[0] = 9
        if 180 < wr[0] < 270:
            ww[0] = 10
        if 270 < wr[0] < 360:
            ww[0] = 11
        if wr[0] == 0 or wr[0] == 360:
            ww[0] = 12
        if wr[0] == 180:
            ww[0] = 13
        if wr[0] == 270:
            ww[0] = 14
    item = 1
    while item < nr.__len__():
        if 0 < nr[item] < 90:
            nw.append(16)
        if 90 < nr[item] < 180:
            nw.append(17)
        if 180 < nr[item] < 270:
            nw.append(18)
        if 270 < nr[item] < 360:
            nw.append(19)
        if nr[item] == 0 or nr[item] == 360:
            nw.append(20)
        if nr[item] == 90:
            nw.append(21)
        if nr[item] == 180:
            nw.append(22)
        if nr[item] == 270:
            nw.append(23)
        item += 1
    item = 1
    while item < sr.__len__():
        if 0 < sr[item] < 90:
            sw.append(16)
        if 90 < sr[item] < 180:
            sw.append(17)
        if 180 < sr[item] < 270:
            sw.append(18)
        if 270 < sr[item] < 360:
            sw.append(19)
        if sr[item] == 0 or sr[item] == 360:
            sw.append(20)
        if sr[item] == 90:
            sw.append(21)
        if sr[item] == 180:
            sw.append(22)
        if sr[item] == 270:
            sw.append(23)
        item += 1
    item = 1
    while item < er.__len__():
        if 0 < er[item] < 90:
            ew.append(16)
        if 90 < er[item] < 180:
            ew.append(17)
        if 180 < er[item] < 270:
            ew.append(18)
        if 270 < er[item] < 360:
            ew.append(19)
        if er[item] == 0 or er[item] == 360:
            ew.append(20)
        if er[item] == 90:
            ew.append(21)
        if er[item] == 180:
            ew.append(22)
        if er[item] == 270:
            ew.append(23)
        item += 1
    item = 1
    while item < wr.__len__():
        if 0 < wr[item] < 90:
            ww.append(16)
        if 90 < wr[item] < 180:
            ww.append(17)
        if 180 < wr[item] < 270:
            ww.append(18)
        if 270 < wr[item] < 360:
            ww.append(19)
        if wr[item] == 0 or wr[item] == 360:
            ww.append(20)
        if wr[item] == 90:
            ww.append(21)
        if wr[item] == 180:
            ww.append(22)
        if wr[item] == 270:
            ww.append(23)
        item += 1
    i = nw.__len__() - 1
    while i >= 1:
        if nw[i] == nw[i - 1]:
            nw[i] = 15
        i -= 1
    i = sw.__len__() - 1
    while i >= 1:
        if sw[i] == sw[i - 1]:
            sw[i] = 15
        i -= 1
    i = ew.__len__() - 1
    while i >= 1:
        if ew[i] == ew[i - 1]:
            ew[i] = 15
        i -= 1
    i = ww.__len__() - 1
    while i >= 1:
        if ww[i] == ww[i - 1]:
            ww[i] = 15
        i -= 1
    if nw.__len__() > 1:
        if nw[0] == 1 or nw[0] == 8:
            if nw[1] == 16:
                nw[1] = 15
        if nw[0] == 2 or nw[0] == 9:
            if nw[1] == 17:
                nw[1] = 15
        if nw[0] == 3 or nw[0] == 10:
            if nw[1] == 18:
                nw[1] = 15
        if nw[0] == 4 or nw[0] == 11:
            if nw[1] == 19:
                nw[1] = 15
    if sw.__len__() > 1:
        if sw[0] == 1 or sw[0] == 8:
            if sw[1] == 16:
                sw[1] = 15
        if sw[0] == 2 or sw[0] == 9:
            if sw[1] == 17:
                sw[1] = 15
        if sw[0] == 3 or sw[0] == 10:
            if sw[1] == 18:
                sw[1] = 15
        if sw[0] == 4 or sw[0] == 11:
            if sw[1] == 19:
                sw[1] = 15
    if ew.__len__() > 1:
        if ew[0] == 1 or ew[0] == 8:
            if ew[1] == 16:
                ew[1] = 15
        if ew[0] == 2 or ew[0] == 9:
            if ew[1] == 17:
                ew[1] = 15
        if ew[0] == 3 or ew[0] == 10:
            if ew[1] == 18:
                ew[1] = 15
        if ew[0] == 4 or ew[0] == 11:
            if ew[1] == 19:
                ew[1] = 15
    if ww.__len__() > 1:
        if ww[0] == 1 or ww[0] == 8:
            if ww[1] == 16:
                ww[1] = 15
        if ww[0] == 2 or ww[0] == 9:
            if ww[1] == 17:
                ww[1] = 15
        if ww[0] == 3 or ww[0] == 10:
            if ww[1] == 18:
                ww[1] = 15
        if ww[0] == 4 or ww[0] == 11:
            if ww[1] == 19:
                ww[1] = 15
    if show == 1:
        print("رقم الكتابة لكل ضلع")
        print("nw: " + str(nw))
        print("sw: " + str(sw))
        print("ew: " + str(ew))
        print("ww: " + str(ww))
        #دليل رقم الكتابة
        #يبدأ من الشرق الي الشمال الشرقي 1
        #يبدأ من الشرق الي الجنوب الشرقي 2
        #يبدأ من الشرق الي الجنوب الغربي 3
        #يبدأ من الشرق الي الشمال الغربي 4
        #يبدأ من الشرق الي الشمال 5
        #يبدأ من الشرق الي الجنوب 6
        #يبدأ من الشرق الي الغرب 7
        #يبدأ من الشمال الي الشمال الشرقي 8
        #يبدأ من الشمال الي الجنوب الشرقي 9
        #يبدأ من الشمال الي الجنوب الغربي 10
        #يبدأ من الشمال الي الشمال الغربي 11
        #يبدأ من الشمال الي الشرق 12
        #يبدأ من الشمال الي الجنوب 13
        #يبدأ من الشمال الي الغرب 14
        #يستمر في نفس الاتجاه 15
        #ثم ستكسر في اتجاه الشمال الشرقي 16
        #ثم ستكسر في اتجاه الجنوب الشرقي 17
        #ثم ستكسر في اتجاه الجنوب الغربي 18
        #ثم ستكسر في اتجاه الشمال الغربي 19
        #ثم ستكسر في اتجاه الشمال تماما 20
        #ثم ستكسر في اتجاه الشرق تماما 21
        #ثم ستكسر في اتجاه الجنوب تماما 22
        #ثم ستكسر في اتجاه الغرب تماما 23

    # تم الانتهاء من رقم الكتابة

    nl = [round(x, 2) for x in nl]
    na = [round(x) for x in na]
    sl = [round(x, 2) for x in sl]
    sa = [round(x) for x in sa]
    el = [round(x, 2) for x in el]
    ea = [round(x) for x in ea]
    wl = [round(x, 2) for x in wl]
    wa = [round(x) for x in wa]
    # تم تحويل الزوايا والاطوال الي الصيغة المطلوبة
    nwr, swr, ewr, wwr = [], [], [], []
    i = -1
    for item in nw:
        i += 1
        if item == 1:
            nwr.append(f"df]H lK HgaVR HgD HgalhG HgavrD f>H,dm    {na[i]}    ] , f',"
                       f"G qgU        {nl[i]}         L")
        if item == 2:
            nwr.append(f"df]H lK HgavR HgD Hg""{"
                       f"k,F HgavrD f>H,dm    {na[i]}    ] , f',G qgU        {nl[i]}         L")
        if item == 3:
            nwr.append(f"df]H lK HgaVR HgD Hg""{"
                       f"k,F HgyvfD f>H,dm    {na[i]}    ] , f',G qgU        {nl[i]}         L")
        if item == 4:
            nwr.append(f"df]H lK HgaVR HgD HgalhG HgyvfD f>H,dm    "
                       f"{na[i]}    ] , f',G qgU        {nl[i]}         L")
        if item == 5:
            nwr.append(f"df]H lK HgaVR HgD HgalhG f>H,dm    {na[i]}    ] , f',G qgU        {nl[i]}        L")
        if item == 6:
            nwr.append(f"df]H lK HgaVR HgD Hg""{"f"k,F f>H,dm    {na[i]}    ] , f',G qgU        {nl[i]}        L")
        if item == 7:
            nwr.append(f"df]H lK HgaVR HgD HgyvF f>H,dm    {na[i]}    ] , f',G qgU        {nl[i]}        L")
        if item == 8:
            nwr.append(f"df]H lK HgalhG HgD HgalhG HgavrD f>H,dm    "
                       f"{na[i]}    ] , f',G qgU        {nl[i]}         L")
        if item == 9:
            nwr.append(f"df]H lK HgalhG HgD Hg""{"
                       f"k,F HgavrD f>H,dm    {na[i]}    ] , f',G qgU        {nl[i]}         L")
        if item == 10:
            nwr.append(f"df]H lK HgalhG HgD Hg""{"
                       f"k,F HgyvfD f>H,dm    {na[i]}    ] , f',G qgU        {nl[i]}         L")
        if item == 11:
            nwr.append(f"df]H lK HgalhG HgD HgalhG HgyvfD f>H,dm    "
                       f"{na[i]}    ] , f',G qgU        {nl[i]}         L")
        if item == 12:
            nwr.append(f"df]H lK HgalhG HgD HgavR f>H,dm    {na[i]}    ] , f',G qgU        {nl[i]}        L")
        if item == 13:
            nwr.append(f"df]H lK HgalhG HgD Hg""{"
                       f"k,F f>H,dm    {na[i]}    ] , f',G qgU        {nl[i]}        L")
        if item == 14:
            nwr.append(f"df]H lK HgalhG HgD HgyvF f>H,dm    {na[i]}    ] , f',G qgU        {nl[i]}        L")
        if item == 15:
            nwr.append(f"eL dsjlv tD ktS HBj""{"
                       f"hI f>H,dI      {na[i]}      ] , f',G        {nl[i]}        L")
        if item == 16:
            nwr.append(f"eL dk:sv fhj""{"
                       f"hI HgalhG HgavrD f>H,dI      {na[i]}      ] , f',G        {nl[i]}        L")
        if item == 17:
            nwr.append(f"eL dk:sv fhj""{"f"hI Hg""{"
                       f"k,F HgavrD  f>H,dI      {na[i]}      ] , f',G        {nl[i]}        L")
        if item == 18:
            nwr.append(f"eL dk:sv fhj""{"f"hI Hg""{"
                       f"k,F HgyvfD f>H,dI      {na[i]}      ] , f',G        {nl[i]}        L")
        if item == 19:
            nwr.append(f"eL dk:sv fhj""{"
                       f"hI HgalhG HgyvfD f>H,dI      {na[i]}      ] , f',G        {nl[i]}        L")
        if item == 20:
            nwr.append(f"eL dk:sv fhj""{"
                       f"hI HgalhG jlhlh f>H,dI      {na[i]}      ] , f',G        {nl[i]}        L")
        if item == 21:
            nwr.append(f"eL dk:sv fhj""{"
                       f"hI HgavR jlhlh f>H,dI      {na[i]}      ] , f',G        {nl[i]}        L")
        if item == 22:
            nwr.append(f"eL dk:sv fhj""{"f"hI Hg""{"
                       f"k,F jlhlh  f>H,dI      {na[i]}      ] , f',G        {nl[i]}        L")
        if item == 23:
            nwr.append(f"eL dk:sv fhj""{"
                       f"hI HgyvF jlhlh f>H,dI      {na[i]}      ] , f',G        {nl[i]}        L")
    i = -1
    for item in sw:
        i += 1
        if item == 1:
            swr.append(f"df]H lK HgaVR HgD HgalhG HgavrD f>H,dm    {sa[i]}    ] , f',"
                       f"G qgU        {sl[i]}         L")
        if item == 2:
            swr.append(f"df]H lK HgavR HgD Hg""{"
                       f"k,F HgavrD f>H,dm    {sa[i]}    ] , f',G qgU        {sl[i]}         L")
        if item == 3:
            swr.append(f"df]H lK HgaVR HgD Hg""{"
                       f"k,F HgyvfD f>H,dm    {sa[i]}    ] , f',G qgU        {sl[i]}         L")
        if item == 4:
            swr.append(f"df]H lK HgaVR HgD HgalhG HgyvfD f>H,dm    "
                       f"{sa[i]}    ] , f',G qgU        {sl[i]}         L")
        if item == 5:
            swr.append(f"df]H lK HgaVR HgD HgalhG f>H,dm    {sa[i]}    ] , f',G qgU        {sl[i]}        L")
        if item == 6:
            swr.append(f"df]H lK HgaVR HgD Hg""{"f"k,F f>H,dm    {sa[i]}    ] , f',G qgU        {sl[i]}        L")
        if item == 7:
            swr.append(f"df]H lK HgaVR HgD HgyvF f>H,dm    {sa[i]}    ] , f',G qgU        {sl[i]}        L")
        if item == 8:
            swr.append(f"df]H lK HgalhG HgD HgalhG HgavrD f>H,dm    "
                       f"{sa[i]}    ] , f',G qgU        {sl[i]}         L")
        if item == 9:
            swr.append(f"df]H lK HgalhG HgD Hg""{"
                       f"k,F HgavrD f>H,dm    {sa[i]}    ] , f',G qgU        {sl[i]}         L")
        if item == 10:
            swr.append(f"df]H lK HgalhG HgD Hg""{"
                       f"k,F HgyvfD f>H,dm    {sa[i]}    ] , f',G qgU        {sl[i]}         L")
        if item == 11:
            swr.append(f"df]H lK HgalhG HgD HgalhG HgyvfD f>H,dm    "
                       f"{sa[i]}    ] , f',G qgU        {sl[i]}         L")
        if item == 12:
            swr.append(f"df]H lK HgalhG HgD HgavR f>H,dm    {sa[i]}    ] , f',G qgU        {sl[i]}        L")
        if item == 13:
            swr.append(f"df]H lK HgalhG HgD Hg""{"
                       f"k,F f>H,dm    {sa[i]}    ] , f',G qgU        {sl[i]}        L")
        if item == 14:
            swr.append(f"df]H lK HgalhG HgD HgyvF f>H,dm    {sa[i]}    ] , f',G qgU        {sl[i]}        L")
        if item == 15:
            swr.append(f"eL dsjlv tD ktS HBj""{"
                       f"hI f>H,dI      {sa[i]}      ] , f',G        {sl[i]}        L")
        if item == 16:
            swr.append(f"eL dk:sv fhj""{"
                       f"hI HgalhG HgavrD f>H,dI      {sa[i]}      ] , f',G        {sl[i]}        L")
        if item == 17:
            swr.append(f"eL dk:sv fhj""{"f"hI Hg""{"
                       f"k,F HgavrD  f>H,dI      {sa[i]}      ] , f',G        {sl[i]}        L")
        if item == 18:
            swr.append(f"eL dk:sv fhj""{"f"hI Hg""{"
                       f"k,F HgyvfD f>H,dI      {sa[i]}      ] , f',G        {sl[i]}        L")
        if item == 19:
            swr.append(f"eL dk:sv fhj""{"
                       f"hI HgalhG HgyvfD f>H,dI      {sa[i]}      ] , f',G        {sl[i]}        L")
        if item == 20:
            swr.append(f"eL dk:sv fhj""{"
                       f"hI HgalhG jlhlh f>H,dI      {sa[i]}      ] , f',G        {sl[i]}        L")
        if item == 21:
            swr.append(f"eL dk:sv fhj""{"
                       f"hI HgavR jlhlh f>H,dI      {sa[i]}      ] , f',G        {sl[i]}        L")
        if item == 22:
            swr.append(f"eL dk:sv fhj""{"f"hI Hg""{"
                       f"k,F jlhlh  f>H,dI      {sa[i]}      ] , f',G        {sl[i]}        L")
        if item == 23:
            swr.append(f"eL dk:sv fhj""{"
                       f"hI HgyvF jlhlh f>H,dI      {sa[i]}      ] , f',G        {sl[i]}        L")
    i = -1
    for item in ew:
        i += 1
        if item == 1:
            ewr.append(f"df]H lK HgaVR HgD HgalhG HgavrD f>H,dm    {ea[i]}    ] , f',"
                       f"G qgU        {el[i]}         L")
        if item == 2:
            ewr.append(f"df]H lK HgavR HgD Hg""{"
                       f"k,F HgavrD f>H,dm    {ea[i]}    ] , f',G qgU        {el[i]}         L")
        if item == 3:
            ewr.append(f"df]H lK HgaVR HgD Hg""{"
                       f"k,F HgyvfD f>H,dm    {ea[i]}    ] , f',G qgU        {el[i]}         L")
        if item == 4:
            ewr.append(f"df]H lK HgaVR HgD HgalhG HgyvfD f>H,dm    "
                       f"{ea[i]}    ] , f',G qgU        {el[i]}         L")
        if item == 5:
            ewr.append(f"df]H lK HgaVR HgD HgalhG f>H,dm    {ea[i]}    ] , f',G qgU        {el[i]}        L")
        if item == 6:
            ewr.append(f"df]H lK HgaVR HgD Hg""{"f"k,F f>H,dm    {ea[i]}    ] , f',G qgU        {el[i]}        L")
        if item == 7:
            ewr.append(f"df]H lK HgaVR HgD HgyvF f>H,dm    {ea[i]}    ] , f',G qgU        {el[i]}        L")
        if item == 8:
            ewr.append(f"df]H lK HgalhG HgD HgalhG HgavrD f>H,dm    "
                       f"{ea[i]}    ] , f',G qgU        {el[i]}         L")
        if item == 9:
            ewr.append(f"df]H lK HgalhG HgD Hg""{"
                       f"k,F HgavrD f>H,dm    {ea[i]}    ] , f',G qgU        {el[i]}         L")
        if item == 10:
            ewr.append(f"df]H lK HgalhG HgD Hg""{"
                       f"k,F HgyvfD f>H,dm    {ea[i]}    ] , f',G qgU        {el[i]}         L")
        if item == 11:
            ewr.append(f"df]H lK HgalhG HgD HgalhG HgyvfD f>H,dm    "
                       f"{ea[i]}    ] , f',G qgU        {el[i]}         L")
        if item == 12:
            ewr.append(f"df]H lK HgalhG HgD HgavR f>H,dm    {ea[i]}    ] , f',G qgU        {el[i]}        L")
        if item == 13:
            ewr.append(f"df]H lK HgalhG HgD Hg""{"
                       f"k,F f>H,dm    {ea[i]}    ] , f',G qgU        {el[i]}        L")
        if item == 14:
            ewr.append(f"df]H lK HgalhG HgD HgyvF f>H,dm    {ea[i]}    ] , f',G qgU        {el[i]}        L")
        if item == 15:
            ewr.append(f"eL dsjlv tD ktS HBj""{"
                       f"hI f>H,dI      {ea[i]}      ] , f',G        {el[i]}        L")
        if item == 16:
            ewr.append(f"eL dk:sv fhj""{"
                       f"hI HgalhG HgavrD f>H,dI      {ea[i]}      ] , f',G        {el[i]}        L")
        if item == 17:
            ewr.append(f"eL dk:sv fhj""{"f"hI Hg""{"
                       f"k,F HgavrD  f>H,dI      {ea[i]}      ] , f',G        {el[i]}        L")
        if item == 18:
            ewr.append(f"eL dk:sv fhj""{"f"hI Hg""{"
                       f"k,F HgyvfD f>H,dI      {ea[i]}      ] , f',G        {el[i]}        L")
        if item == 19:
            ewr.append(f"eL dk:sv fhj""{"
                       f"hI HgalhG HgyvfD f>H,dI      {ea[i]}      ] , f',G        {el[i]}        L")
        if item == 20:
            ewr.append(f"eL dk:sv fhj""{"
                       f"hI HgalhG jlhlh f>H,dI      {ea[i]}      ] , f',G        {el[i]}        L")
        if item == 21:
            ewr.append(f"eL dk:sv fhj""{"
                       f"hI HgavR jlhlh f>H,dI      {ea[i]}      ] , f',G        {el[i]}        L")
        if item == 22:
            ewr.append(f"eL dk:sv fhj""{"f"hI Hg""{"
                       f"k,F jlhlh  f>H,dI      {ea[i]}      ] , f',G        {el[i]}        L")
        if item == 23:
            ewr.append(f"eL dk:sv fhj""{"
                       f"hI HgyvF jlhlh f>H,dI      {ea[i]}      ] , f',G        {el[i]}        L")
    i = -1
    for item in ww:
        i += 1
        if item == 1:
            wwr.append(f"df]H lK HgaVR HgD HgalhG HgavrD f>H,dm    {wa[i]}    ] , f',"
                       f"G qgU        {wl[i]}         L")
        if item == 2:
            wwr.append(f"df]H lK HgavR HgD Hg""{"
                       f"k,F HgavrD f>H,dm    {wa[i]}    ] , f',G qgU        {wl[i]}         L")
        if item == 3:
            wwr.append(f"df]H lK HgaVR HgD Hg""{"
                       f"k,F HgyvfD f>H,dm    {wa[i]}    ] , f',G qgU        {wl[i]}         L")
        if item == 4:
            wwr.append(f"df]H lK HgaVR HgD HgalhG HgyvfD f>H,dm    "
                       f"{wa[i]}    ] , f',G qgU        {wl[i]}         L")
        if item == 5:
            wwr.append(f"df]H lK HgaVR HgD HgalhG f>H,dm    {wa[i]}    ] , f',G qgU        {wl[i]}        L")
        if item == 6:
            wwr.append(f"df]H lK HgaVR HgD Hg""{"f"k,F f>H,dm    {wa[i]}    ] , f',G qgU        {wl[i]}        L")
        if item == 7:
            wwr.append(f"df]H lK HgaVR HgD HgyvF f>H,dm    {wa[i]}    ] , f',G qgU        {wl[i]}        L")
        if item == 8:
            wwr.append(f"df]H lK HgalhG HgD HgalhG HgavrD f>H,dm    "
                       f"{wa[i]}    ] , f',G qgU        {wl[i]}         L")
        if item == 9:
            wwr.append(f"df]H lK HgalhG HgD Hg""{"
                       f"k,F HgavrD f>H,dm    {wa[i]}    ] , f',G qgU        {wl[i]}         L")
        if item == 10:
            wwr.append(f"df]H lK HgalhG HgD Hg""{"
                       f"k,F HgyvfD f>H,dm    {wa[i]}    ] , f',G qgU        {wl[i]}         L")
        if item == 11:
            wwr.append(f"df]H lK HgalhG HgD HgalhG HgyvfD f>H,dm    "
                       f"{wa[i]}    ] , f',G qgU        {wl[i]}         L")
        if item == 12:
            wwr.append(f"df]H lK HgalhG HgD HgavR f>H,dm    {wa[i]}    ] , f',G qgU        {wl[i]}        L")
        if item == 13:
            wwr.append(f"df]H lK HgalhG HgD Hg""{"
                       f"k,F f>H,dm    {wa[i]}    ] , f',G qgU        {wl[i]}        L")
        if item == 14:
            wwr.append(f"df]H lK HgalhG HgD HgyvF f>H,dm    {wa[i]}    ] , f',G qgU        {wl[i]}        L")
        if item == 15:
            wwr.append(f"eL dsjlv tD ktS HBj""{"
                       f"hI f>H,dI      {wa[i]}      ] , f',G        {wl[i]}        L")
        if item == 16:
            wwr.append(f"eL dk:sv fhj""{"
                       f"hI HgalhG HgavrD f>H,dI      {wa[i]}      ] , f',G        {wl[i]}        L")
        if item == 17:
            wwr.append(f"eL dk:sv fhj""{"f"hI Hg""{"
                       f"k,F HgavrD  f>H,dI      {wa[i]}      ] , f',G        {wl[i]}        L")
        if item == 18:
            wwr.append(f"eL dk:sv fhj""{"f"hI Hg""{"
                       f"k,F HgyvfD f>H,dI      {wa[i]}      ] , f',G        {wl[i]}        L")
        if item == 19:
            wwr.append(f"eL dk:sv fhj""{"
                       f"hI HgalhG HgyvfD f>H,dI      {wa[i]}      ] , f',G        {wl[i]}        L")
        if item == 20:
            wwr.append(f"eL dk:sv fhj""{"
                       f"hI HgalhG jlhlh f>H,dI      {wa[i]}      ] , f',G        {wl[i]}        L")
        if item == 21:
            wwr.append(f"eL dk:sv fhj""{"
                       f"hI HgavR jlhlh f>H,dI      {wa[i]}      ] , f',G        {wl[i]}        L")
        if item == 22:
            wwr.append(f"eL dk:sv fhj""{"f"hI Hg""{"
                       f"k,F jlhlh  f>H,dI      {wa[i]}      ] , f',G        {wl[i]}        L")
        if item == 23:
            wwr.append(f"eL dk:sv fhj""{"
                       f"hI HgyvF jlhlh f>H,dI      {wa[i]}      ] , f',G        {wl[i]}        L")
    if show == 1:
        print("الكلام الاجمالي")
        print("nwr: " + str(nwr))
        print("swr: " + str(swr))
        print("ewr: " + str(ewr))
        print("wwr: " + str(wwr))
    ###### انتهي جزء الكتابة للاضلاع

    sumn = format(round(sum(nl), 2), '.2f')
    sums = format(round(sum(sl), 2), '.2f')
    sume = format(round(sum(el), 2), '.2f')
    sumw = format(round(sum(wl), 2), '.2f')
    if show == 1:
        print("مجموع اطوال الاتجاهات الاربعة")
        print("sumn: " + str(sumn))
        print("sums: " + str(sums))
        print("sume: " + str(sume))
        print("sumw: " + str(sumw))
    # مجموع الاربع نواحي

    if nex ==1:
        won = "H""{"f"lhgD ',G HgqgU         {sumn}          ljv"
    if sex==1:
        wos = "H""{"f"lhgD ',G HgqgU         {sums}          ljv"
    if eex==1:
        woe = "H""{"f"lhgD ',G HgqgU         {sume}          ljv"
    if wex==1:
        wow = "H""{"f"lhgD ',G HgqgU         {sumw}          ljv"
    # كتابة الاربع نواحي
    #ax, ay = [], []

    #i = 0
    #while i < ox.__len__():
    #    ax.append(ox[i - 1] * oy[i])
    #    ay.append(ox[i] * oy[i - 1])
    #    i += 1
    #aa = 0.5 * abs(sum(ax) - sum(ay))
    aa = round(aa, 2)
    if show == 1:
        print("مساحة الشكل")
        print("aa: " + str(aa))
    aar = f"Hglshp_m HB""{"f"lhgdm     =           {aa}           L2"
    # تم جزء حساب المساحة
    cord3, cord2, orx, ory, cord4, ppxl, ppyl, ppxl1, ppyl1, prx, pry = [], [], [], [], [], [], [], [], [], [], []
    i = 0
    while i < oox.__len__():
        orx.append(round(oox[i]))
        ory.append(round(ooy[i]))
        i += 1
    ranga = int(box1.get())
    rangw = box2.get()
    i = 0
    while i < orx.__len__():
        cord3.append(utm.to_latlon(orx[i], ory[i], ranga, rangw))
        i += 1
    i = 0
    cord3.append(cord3[0])
    while i < cord3.__len__():
        cord2.append(Reverse(cord3[i]))
        i += 1
    i = 0
    while i < ppx.__len__():
        prx.append(round(ppx[i]))
        pry.append(round(ppy[i]))
        i += 1
    i = 0
    while i < prx.__len__():
        cord4.append(utm.to_latlon(prx[i], pry[i], ranga, rangw))
        i += 1
    i = 0
    while i < cord4.__len__():
        ii1 = cord4[i]
        ppxl1.append(ii1[0])
        ppyl1.append(ii1[1])
        i += 1
    i = 0
    while i < 4:
        e1 = dtos(ppxl1[i])
        ppxl.append(f"{e1}N")
        e2 = dtos(ppyl1[i])
        ppyl.append(f"{e2}E")
        i += 1

    # جزئة الاحداثيات

    ppx1 = []
    ppy1 = []
    for i in ppx:
        ppx1.append(f"x={i}")
    for i in ppy:
        ppy1.append(f"y={i}")
    if show == 1:
        print("الاحداثيات المطبوعة")
        print("ppx1: " + str(ppx1))
        print("ppy1: " + str(ppy1))
        print("ppxl: " + str(ppxl))
        print("ppyl: " + str(ppyl))
    # cord1 = f"{ppx1[0]}	{ppxl[0]} \n{ppy1[0]}	{ppyl[0]}\n\n{ppx1[1]}	{ppxl[1]} \n" \
    #        f"{ppy1[1]}	{ppyl[1]}\n\n{ppx1[2]}	{ppxl[2]} \n{ppy1[2]}	{ppyl[2]}\n\n" \
    #        f"{ppx1[3]}	{ppxl[3]} \n{ppy1[3]}	{ppyl[3]}"


    cordy1 = f"{ppx1[0]}\n{ppy1[0]}\n\n{ppx1[1]}\n{ppy1[1]}\n\n{ppx1[2]}\n{ppy1[2]}\n\n{ppx1[3]}\n{ppy1[3]}\n\n\n" \
            f"{ppxl[0]}\n{ppyl[0]}\n\n{ppxl[1]}\n{ppyl[1]}\n\n{ppxl[2]}\n{ppyl[2]}\n\n{ppxl[3]}\n{ppyl[3]}"
    cordy2 = f"{ppx1[0]}\n{ppy1[0]}\n\n{ppx1[1]}\n{ppy1[1]}\n\n{ppx1[2]}\n{ppy1[2]}\n\n{ppx1[3]}\n{ppy1[3]}"
    if var1.get() == 1 :
        cord1 = cordy1
    elif var1.get()==0:
        cord1 = cordy2
    # انتهي طباعة الاحداثيات
    xxx = aa
    xxx1 = '{0:.2f}'.format(float(xxx))
    xxx2 = xxx1.zfill(12)
    d1 = xxx2[11]
    d2 = xxx2[10]
    f1 = xxx2[8]
    f2 = xxx2[7]
    f3 = xxx2[6]
    s1 = xxx2[5]
    s2 = xxx2[4]
    s3 = xxx2[3]
    m1 = xxx2[2]
    m2 = xxx2[1]
    m3 = xxx2[0]

    dm1, dm2, sm1, sm2, sm3, mm1, mm2, mm3, dpre, dwor = "", "", "", "", "", "", "", "", "", ""
    if d1 != "0":
        if d1 == "1" and d2 != "1":
            dm1 = ",Hp]"
        elif d1 == '1' and d2 == '1':
            dm1 = "Hp]"
        elif d1 == '2' and d2 != '1':
            dm1 = "HekhK"
        elif d1 == '2' and d2 == '1':
            dm1 = "Hekh"
        elif d1 == "3":
            dm1 = "ebem"
        elif d1 == "4":
            dm1 = "Hvfum"
        elif d1 == "5":
            dm1 = "olsm"
        elif d1 == "6":
            dm1 = "sjm"
        elif d1 == "7":
            dm1 = "sfum"
        elif d1 == "8":
            dm1 = "elhkdm"
        elif d1 == "9":
            dm1 = "jsum"
    if d1 == "0":
        dm1 = ""
    if d2 != "0":
        if d2 == "1" and d1 == "0":
            dm2 = "uavM"
        elif d2 == "1" and d1 != "0":
            dm2 = "uav"
        elif d2 == "2":
            dm2 = "uav,K"
        elif d2 == "3":
            dm2 = "ebe,K"
        elif d2 == "4":
            dm2 = "Hvfu,K"
        elif d2 == "5":
            dm2 = "ols,K"
        elif d2 == "6":
            dm2 = "sj,K"
        elif d2 == "7":
            dm2 = "sfu,K"
        elif d2 == "8":
            dm2 = "elhk,K"
        elif d2 == "9":
            dm2 = "jsu,K"
    if d2 == "0":
        dm2 = ""
    if f1 != "0":
        if f1 == "1" and f2 != "1":
            fm1 = ",Hp]"
        elif f1 == '1' and f2 == '1':
            fm1 = "Hp]"
        elif f1 == '2' and f2 != '1':
            fm1 = "HekhK"
        elif f1 == '2' and f2 == '1':
            fm1 = "Hekh"
        elif f1 == "3":
            fm1 = "ebem"
        elif f1 == "4":
            fm1 = "Hvfum"
        elif f1 == "5":
            fm1 = "olsm"
        elif f1 == "6":
            fm1 = "sjm"
        elif f1 == "7":
            fm1 = "sfum"
        elif f1 == "8":
            fm1 = "elhkdm"
        elif f1 == "9":
            fm1 = "jsum"
    if f1 == "0":
        fm1 = ""
    if f2 != "0":
        if f2 == "1" and f1 == "0":
            fm2 = "uavM"
        elif f2 == "1" and f1 != "0":
            fm2 = "uav"
        elif f2 == "2":
            fm2 = "uav,K"
        elif f2 == "3":
            fm2 = "ebe,K"
        elif f2 == "4":
            fm2 = "Hvfu,K"
        elif f2 == "5":
            fm2 = "ols,K"
        elif f2 == "6":
            fm2 = "sj,K"
        elif f2 == "7":
            fm2 = "sfu,K"
        elif f2 == "8":
            fm2 = "elhk,K"
        elif f2 == "9":
            fm2 = "jsu,K"
    if f2 == "0":
        fm2 = ""
    if f3 != "0":
        if f3 == "1":
            fm3 = "lhzm"
        elif f3 == "2":
            fm3 = "lzjhK"
        elif f3 == "3":
            fm3 = "ebE lhzm"
        elif f3 == "4":
            fm3 = "HvfU lhzm"
        elif f3 == "5":
            fm3 = "olS lhzm"
        elif f3 == "6":
            fm3 = "sJ lhzm"
        elif f3 == "7":
            fm3 = "sfU lhzm"
        elif f3 == "8":
            fm3 = "elhK lhzm"
        elif f3 == "9":
            fm3 = "jsU lhzm"
    if f3 == "0":
        fm3 = ""
    if s1 != "0":
        if s1 == "1" and s2 != "1" and s2 != "0":
            sm1 = ",Hp]"
        elif s1 == "1" and s2 == 1:
            sm1 = "Hp]"
        elif s1 == "2" and s2 != "1" and s2 != "0":
            sm1 = "HekhK"
        elif s1 == "2" and s2 == "1":
            sm1 = "Hekh"
        elif s1 == "1" and s2 == "0" and s3 == "0":
            sm1 = ""
        elif s1 == "2" and s2 == "0" and s3 == "0":
            sm1 = ""
        elif s1 == "3":
            sm1 = "ebem"
        elif s1 == "4":
            sm1 = "Hvfum"
        elif s1 == "5":
            sm1 = "olsm"
        elif s1 == "6":
            sm1 = "sjm"
        elif s1 == "7":
            sm1 = "sfum"
        elif s1 == "8":
            sm1 = "elhkdm"
        elif s1 == "9":
            sm1 = "jsum"
    if s1 == "0":
        sm1 = ""
    if s2 != "0":
        if s2 == "1" and s1 == "0":
            sm2 = "uavM"
        elif s2 == "1":
            sm2 = "uav"
        elif s2 == "2":
            sm2 = "uav,K"
        elif s2 == "3":
            sm2 = "ebe,K"
        elif s2 == "4":
            sm2 = "Hvfu,K"
        elif s2 == "5":
            sm2 = "ols,K"
        elif s2 == "6":
            sm2 = "sj,K"
        elif s2 == "7":
            sm2 = "sfu,K"
        elif s2 == "8":
            sm2 = "elhk,K"
        elif s2 == "9":
            sm2 = "jsu,K"
    if s2 == "0":
        sm2 = ""
    if s3 != "0":
        if s3 == "1":
            sm3 = "lhzm"
        elif s3 == "2":
            sm3 = "lzjhK"
        elif s3 == "3":
            sm3 = "ebE lhzm"
        elif s3 == "4":
            sm3 = "HvfU lhzm"
        elif s3 == "5":
            sm3 = "olS lhzm"
        elif s3 == "6":
            sm3 = "sJ lhzm"
        elif s3 == "7":
            sm3 = "sfU lhzm"
        elif s3 == "8":
            sm3 = "elhK lhzm"
        elif s3 == "9":
            sm3 = "jsU lhzm"
    if s3 == "0":
        sm3 = ""
    if m1 != "0":
        if m1 == "1" and m2 != "1" and m2 != "0":
            mm1 = ",Hp]"
        elif m1 == "1" and m2 == 1:
            mm1 = "Hp]"
        elif m1 == "2" and m2 != "1" and m2 != "0":
            mm1 = "HekhK"
        elif m1 == "2" and m2 == "1":
            mm1 = "Hekh"
        elif m1 == "1" and m2 == "0" and m3 == "0":
            mm1 = ""
        elif m1 == "2" and m2 == "0" and m3 == "0":
            mm1 = ""
        elif m1 == "3":
            mm1 = "ebem"
        elif m1 == "4":
            mm1 = "Hvfum"
        elif m1 == "5":
            mm1 = "olsm"
        elif m1 == "6":
            mm1 = "sjm"
        elif m1 == "7":
            mm1 = "sfum"
        elif m1 == "8":
            mm1 = "elhkdm"
        elif m1 == "9":
            mm1 = "jsum"
    if m1 == "0":
        mm1 = ""
    if m2 != "0":
        if m2 == "1" and m1 == "0":
            mm2 = "uavM"
        elif m2 == "1":
            mm2 = "uav"
        elif m2 == "2":
            mm2 = "uav,K"
        elif m2 == "3":
            mm2 = "ebe,K"
        elif m2 == "4":
            mm2 = "Hvfu,K"
        elif m2 == "5":
            mm2 = "ols,K"
        elif m2 == "6":
            mm2 = "sj,K"
        elif m2 == "7":
            mm2 = "sfu,K"
        elif m2 == "8":
            mm2 = "elhk,K"
        elif m2 == "9":
            mm2 = "jsu,K"
    if m2 == "0":
        mm2 = ""
    if m3 != "0":
        if m3 == "1":
            mm3 = "lhzm"
        elif m3 == "2":
            mm3 = "lzjhK"
        elif m3 == "3":
            mm3 = "ebE lhzm"
        elif m3 == "4":
            mm3 = "HvfU lhzm"
        elif m3 == "5":
            mm3 = "olS lhzm"
        elif m3 == "6":
            mm3 = "sJ lhzm"
        elif m3 == "7":
            mm3 = "sfU lhzm"
        elif m3 == "8":
            mm3 = "elhK lhzm"
        elif m3 == "9":
            mm3 = "jsU lhzm"
    if m3 == "0":
        mm3 = ""
    ashr = int(d1)+int(d2)
    if xxx < 1:
        dpre = "skjdljvH lvfuh"
    elif ashr ==0 :
        dpre=""
    else:
        dpre = "skjdljvH"

    wowd = ""
    if int(d1) > 0 and int(d2) > 1:
        wowd = ","
    dwor = f"{dm1}   {wowd}   {dm2}   {dpre}"
    dwor = re.sub(' +', ' ', dwor)

    wowf1 = ""
    if f3 != "0":
        wowf1 = ","
        if f2 == "0" and f1 == "0":
            wowf1 = ""
    if f2 == "1" or f2 == "0" or f1 == "0":
        wowf2 = ""
    else:
        wowf2 = ","
    fwor = f"{fm3} {wowf1} {fm1} {wowf2} {fm2}"
    fwor = re.sub(' +', ' ', fwor)
    wows1 = ""
    if s3 != "0":
        wows1 = ","
        if s2 == "0" and s1 == "0":
            wows1 = ""
    if s2 == "1" or s2 == "0" or s1 == "0":
        wows2 = ""
    else:
        wows2 = ","
    if fwor == " ":
        fwor = ""

    if s2 == "0" and int(s1) > 2:
        alf = "HBT"
    elif s1 == "1" and s2 == "0" and s3 == "0" and fwor == "":
        alf = "HgT"
    elif s1 == "1" and s2 == "0" and s3 == "0":
        alf = "Hgth"
    elif s1 == "2" and s2 == "0" and s3 == "0":
        alf = "HgthK"
    elif s1 == "0" and s2 == "1":
        alf = "HBT"
    elif fwor == "":
        alf = "HgT"
    elif s1 == "0" and s2 == "0" and s3 == "0":
        alf = ""
    else:
        alf = "Hgth"
    swor = f"{sm3} {wows1} {sm1} {wows2} {sm2}  {alf}"
    swor = re.sub(' +', ' ', swor)
    wowm1 = ""
    if m3 != "0":
        wowm1 = ","
        if m2 == "0" and m1 == "0":
            wowm1 = ""
    if m2 == "1" or m2 == "0" or m1 == "0":
        wowm2 = ""
    else:
        wowm2 = ","
    if swor == " ":
        swor = ""
    if m2 == "0" and int(m1) > 2:
        mel = "lbddK"
    elif m1 == "1" and m2 == "0" and m3 == "0" and swor == "":
        mel = "lgd,K"
    elif m1 == "1" and m2 == "0" and m3 == "0":
        mel = "lgd,kh"
    elif m1 == "2" and m2 == "0" and m3 == "0":
        mel = "lgd,khK"
    elif m1 == "0" and m2 == "1":
        mel = "lbddK"
    elif m1 == "0" and m2 == "0" and m3 == "0":
        mel = ""
    elif swor == "":
        mel = "lgd,K"
    else:
        mel = "lgd,kh"
    mwor = f"{mm3} {wowm1} {mm1} {wowm2} {mm2}  {mel}"
    mwor = re.sub(' +', ' ', mwor)
    if mwor == " ":
        mwor = ""
    if dwor == " ":
        dwor = ""

    metr = ""
    if mwor != "" or swor != "" or fwor != "":
        metr = "ljvH lvfuh"
    wowa1 = ""
    if mwor != "":
        if swor != "" or fwor != "":
            wowa1 = ","
    wowa2 = ""
    if mwor != "" or swor != "":
        if fwor != "":
            wowa2 = ","
    if swor != "" and fwor != "":
        wowa2 = ","
    wowa3 = ""
    if metr != "" and dwor != "":
        wowa3 = ","
    words = f"{mwor}  {wowa1}   {swor}   {wowa2}   {fwor}  {metr} {wowa3}  {dwor} "
    words = re.sub(' +', ' ', words)
    words = re.sub(', +', ',', words)
    # انتهي من كتابة المساحة كلام
    all_in_one = []
    if nex==1:
        for k in nwr:
            all_in_one.append(k)
        all_in_one.append("")
        all_in_one.append(won)
        all_in_one.append("")
    if sex==1:
        for k1 in swr:
            all_in_one.append(k1)
        all_in_one.append("")
        all_in_one.append(wos)
        all_in_one.append("")
    if eex==1:
        for k2 in ewr:
            all_in_one.append(k2)
        all_in_one.append("")
        all_in_one.append(woe)
        all_in_one.append("")
    if wex==1:
        for k3 in wwr:
            all_in_one.append(k3)
        all_in_one.append("")
        all_in_one.append(wow)
        all_in_one.append("")
    all_in_one.append("")
    all_in_one.append(aar)
    all_in_one.append(words)

    copyw = ""
    for i in all_in_one:
        copyw = copyw + i + "\n"
    # تم تجهيز الكلام للنسخ

    if errror == 0 :
        Aco6()
        Aco3()
        pyperclip.copy(copyw)
        box5.configure(state='normal')
        box5.delete(0, END)
        box5.insert(0, f'{Filename}')
        box5.configure(state='disabled')



def co2():
    #pyperclip.copy(copyw)
    pass


def close_top():
    global info

    info.destroy()
    info = None


def Aco3():
    mt1 = acad.model.AddMText(APoint(coco1, coco2), 100, f"{cord1}")
    mt1.Height = 25
    #pyperclip.copy(cord1)


def co4():
    pass


def co5():
    global info
    tempFile = "icon.ico"
    iconfile = open(tempFile, "wb")
    iconfile.write(icondata)
    iconfile.close()
    if info is None:
        info = Toplevel()
        info.title("حول البرنامج")
        info.iconbitmap(tempFile)
        li1 = Label(info, text="هذا البرنامج صنع خصيصا لتسهيل العمل للمهندسيين في توصيف الاراضي")
        li1.pack()
        li2 = Label(info, text="يقوم البرنامج بحساب كل شئ وحتي كتابة الصيغة الكتابية كما يتقبلها الكاد")
        li2.pack()
        li3 = Label(info, text="كما يقوم بعمل ملف لرسم حدود القطعة علي جوجل ايرث")
        li3.pack()
        li5 = Label(info, text="تم برمجته بواسطة المهندس: عمر صلاح الخولي")
        li5.pack()
        li6 = Label(info, text="اصدار البرنامج 27")
        li6.pack()
        li4 = Label(info, text="الصفحة الشخصية للتواصل اضغط هنا", fg="blue")
        li4.pack()
        li4.bind("<Button-1>", lambda e: callback("https://t.me/OS_programming_bot"))
        info.resizable(False, False)
        info.protocol("WM_DELETE_WINDOW", close_top)
        os.remove(tempFile)
        info.mainloop()


def Aco6():
    global Filepath,Filename
    kml = Kml()
    line = kml.newlinestring(name="", coords=cord2)
    line.style.linestyle.color = 'ff0000ff'
    line.style.linestyle.width = 5
    date = datetime.now().strftime("%Y_%m_%d-%I_%M_%S_%p")
    aaa = F"{Filepath}/{Filename}{date}.kml"
    kml.save(aaa)


def co6():
    root.geometry("540x150")
def co7():
    root.geometry("360x150")
info = None

root = Tk()
pixelVirtual = tk.PhotoImage(width=1, height=1)
root.geometry("360x150")
root.title("برنامج التوصيف")
root.iconbitmap(tempFile)
root.config(background="#006aff",bg="#eeeee4")

box1 = Entry(root, width=30)
box1.place(x=360, y=0, height=30, width=60)
box1.insert(0,"38")

box2 = Entry(root, width=30)
box2.place(x=360, y=30, height=30, width=60)
box2.insert(0,"S")


box3 = Entry(root, width=10)
box3.place(x=360, y=60, height=30, width=60)
box3.insert(0, "178")

box4 = Entry(root)
box4.place(x=360, y=90, height=30, width=60)
box4.insert(0, "182")

box5 = Entry(root)
box5.place(x=80, y=0, height=60, width=160)
box5.configure(state='disabled')

bu1 = Button(root, text="احسب", command=co1)
bu1.place(x=0, y=60, width=240, height=90)

#bu2 = Button(root, text="نسخ الكلام", command=co2)
#bu2.place(x=0, y=120, width=80, height=30)

#bu3 = Button(root, text="نسخ الاحداثيات", command=co3)
#bu3.place(x=80, y=120, width=80, height=30)

#bu4 = Button(root, text="حذف الكل", command=co4)
#bu4.place(x=240, y=0, width=100, height=90)

bu5 = Button(root, text="حول", command=co5)
bu5.place(x=240, y=0, width=100, height=60)

bu6 = Button(root, text=">", command=co6)
bu6.place(x=340, y=0, width=20, height=150)

bu7 = Button(root, text="<", command=co7)
bu7.place(x=520, y=0, width=20, height=150)

btn_Close = Button(root, text="إغلاق", command=exit)
btn_Close.place(x=240, y=60, width=100, height=90)

lab1 = Label(root, text="بيانات")
lab1.place(x=420, y=0, width=100, height=30)

lab2 = Label(root, text="المنطقة")
lab2.place(x=420, y=30, width=100, height=30)

lab3 = Label(root, text="أقل زاوية")
lab3.place(x=420, y=60, width=100, height=30)

lab4 = Label(root, text="اكبر زاوية")
lab4.place(x=420, y=90, width=100, height=30)

lab5 = Label(root, text="اسم الملف")
lab5.place(x=0, y=0, width=80, height=60)

var1 = IntVar()
c1 = Checkbutton(root, text='اضافة الاجداثيات',variable=var1, onvalue=1, offvalue=0)
c1.place(x=420, y=120, width=100, height=30)
#bu2["state"] = "disabled"
#bu3["state"] = "disabled"
#bu6["state"] = "disabled"
os.remove(tempFile)
root.resizable(False, False)

root.mainloop()
