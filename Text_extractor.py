from PyPDF2 import PdfReader

def text_extraction(pdf_file):

    reader = PdfReader(pdf_file)

    text = ""

    for page in reader.pages:
      page_text = page.extract_text()
    if page_text:
        text += page_text + "\n"

    # Save text to a file
    with open("resume_text.txt", "w", encoding="utf-8") as file:
     file.write(text)

    return text
file1='SamplePDF.pdf'
print(text_extraction(file1))