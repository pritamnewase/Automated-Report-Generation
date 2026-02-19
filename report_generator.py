import csv
from fpdf import FPDF

students = []

with open("students.csv", "r") as file:
    reader = csv.DictReader(file)
    for row in reader:
        total = int(row["Maths"]) + int(row["Science"]) + int(row["English"])
        average = total / 3
        row["Total"] = total
        row["Average"] = round(average, 2)
        students.append(row)

pdf = FPDF()
pdf.set_auto_page_break(auto=True, margin=10)
pdf.add_page()

pdf.set_font("Arial", "B", 16)
pdf.cell(0, 10, "Student Performance Report", ln=True, align="C")
pdf.ln(10)

pdf.set_font("Arial", size=12)

for student in students:
    pdf.cell(0, 8, f"Name: {student['Name']}", ln=True)
    pdf.cell(0, 8, f"Total Marks: {student['Total']}", ln=True)
    pdf.cell(0, 8, f"Average Marks: {student['Average']}", ln=True)
    pdf.ln(5)

pdf.output("report.pdf")

print("Report generated successfully!")
