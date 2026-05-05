from reportlab.pdfgen import canvas

c = canvas.Canvas("sample.pdf")
c.drawString(100, 750, "Name: Aditya")
c.drawString(100, 730, "Age: 22")
c.drawString(100, 710, "Python Automation Project")
c.save()

print("PDF created!")