import PyPDF2

def extract_text(file):
    text = ""

    if file.filename.endswith('.pdf'):
        reader = PyPDF2.PdfReader(file)

        for page in reader.pages:
            text += page.extract_text()

    elif file.filename.endswith('.txt'):
        text = file.read().decode('utf-8')

    return text
