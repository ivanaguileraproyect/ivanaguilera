import sys
from PyPDF2 import PdfReader

pdf_path = r"C:\\Proyectos\\Portafolio\\portafolio v4\\CV_Ivan_Aguilera ATS mode.pdf"
reader = PdfReader(pdf_path)
text = []
for page in reader.pages:
    txt = page.extract_text()
    if txt:
        text.append(txt)
print('\n'.join(text))
