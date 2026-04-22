import csv
from fpdf import FPDF

file_path = r"C:\Users\Pritam\students.csv"

students = []

with open(file_path, "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        print("Reading:", row)  # DEBUG (important)

        maths = int(row["Maths"])
        science = int(row["Science"])
        english = int(row["English"])

        total = maths + science + english
        average = total / 3

        students.append({
            "Name": row["Name"],
            "Total": total,
            "Average": round(average, 2)
        })

print("Final students list:", students)  # DEBUG

pdf = FPDF()
pdf.add_page()
pdf.set_font("Arial", "B", 16)
pdf.cell(0, 10, "Student Performance Report", ln=True, align="C")
pdf.ln(10)

pdf.set_font("Arial", size=12)

for s in students:
    pdf.cell(0, 8, f"Name: {s['Name']}", ln=True)
    pdf.cell(0, 8, f"Total: {s['Total']}", ln=True)
    pdf.cell(0, 8, f"Average: {s['Average']}", ln=True)
    pdf.ln(5)

pdf.output("report.pdf")

print("Report generated successfully!")
