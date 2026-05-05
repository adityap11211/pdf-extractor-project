import fitz
from openpyxl import Workbook

doc = fitz.open("sample.pdf")

wb = Workbook()
ws = wb.active

row = 1

for page in doc:
    for line in page.get_text().split("\n"):
        parts = line.split(":")
        
        if len(parts) == 2:
            ws.cell(row=row, column=1).value = parts[0]
            ws.cell(row=row, column=2).value = parts[1]
            row += 1

wb.save("output.xlsx")

print("Done")