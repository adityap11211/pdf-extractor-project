import fitz
from openpyxl import Workbook

pdf_path = "sample.pdf"
doc = fitz.open(pdf_path)

wb = Workbook()
ws = wb.active
ws.title = "PDF Data"

row = 1

for page in doc:
    text = page.get_text()

    for line in text.split("\n"):
        ws.cell(row=row, column=1, value=line)
        row += 1

wb.save("output.xlsx")

print("PDF converted to Excel successfully!")