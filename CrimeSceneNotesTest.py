import re

from docx import Document
from pdfminer.high_level import extract_pages , extract_text

text = extract_text("CSI_Notes_First_Page_Templatev2 (1).pdf")
#print(text)

InitialSerial = re.search(r"Initials / Serial #(.*)" , text)
SceneSummary = re.search(r"Scene Summary\s*(.*)\s*(.*)", text )
CaseNumber = re.search(r"Case #:(.*)" , text)
BookingLocation = re.search(r"Booked to: (.*)" , text)
ID = re.search(r"ID/DL #: (.*)" , text)

Court = re.search(r"Court:\s*(.*)\s*(.*)" , text)
"""
if InitialSerial:
    print("Found:", InitialSerial.group(1))

if SceneSummary:
    print("Found" , SceneSummary.group() )
else:
    print("No match on Scene Summary")

if Court:
     print("Found" , Court.group())
else:
    print("No match on court")
"""

def printSummary(InitialSerial , SceneSummary , CaseNumber , BookingLocation , ID , Court):
    print(f"{InitialSerial.group()}"
          f"\n{SceneSummary.group()}"
          f"\n{CaseNumber.group()}"
          f"\n{BookingLocation.group()}"
          f"\n{ID.group()}"
          f"\n{Court.group()}")

printSummary(InitialSerial, SceneSummary, CaseNumber , BookingLocation , ID , Court)