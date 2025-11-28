import pdfplumber

# Open the PDF file
with pdfplumber.open("Aditi_DA.pdf.pdf") as pdf:
    text = ""
    for page in pdf.pages:
        text += page.extract_text() + "\n"

print(text)
