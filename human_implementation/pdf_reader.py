from pypdf import PdfReader

def read_pdf(file_path):
    reader = PdfReader(file_path)

    text = ""

    for page in reader.pages:
        text += page.extract_text() or ""

    return text
if __name__ == "__main__":
    result = read_pdf("../dataset/experimental_documents/clean/vpn_access.pdf")
    print(result)