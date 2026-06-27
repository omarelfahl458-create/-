from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4

def generate_pdf(text, filename):
    c = canvas.Canvas(filename, pagesize=A4)

    width, height = A4
    y = height - 60

    c.setFont("Helvetica-Bold", 16)
    c.drawString(180, y, "CONTRACT AGREEMENT")
    y -= 40

    c.setFont("Helvetica", 11)

    for line in text.split("\n"):
        c.drawString(50, y, line)
        y -= 18

        if y < 50:
            c.showPage()
            c.setFont("Helvetica", 11)
            y = height - 60

    c.save()