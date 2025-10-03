from PyPDF2 import PdfMerger

pdfs = ["Pdf1.pdf" , "pdf2.pdf"]

merger = PdfMerger()

for pdf in pdfs:
    merger.append(pdf)

merger.write("merged.pdf")
merger.close()

