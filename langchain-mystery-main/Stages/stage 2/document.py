import os
from langchain_community.document_loaders import PyPDFLoader, Docx2txtLoader


INPUT_DIR = "../../Resources"
OUTPUT_DIR = "txt_output"


def ensure_dirs():
    os.makedirs(OUTPUT_DIR, exist_ok=True)


def convert_pdf(file_path):
    loader = PyPDFLoader(file_path)
    docs = loader.load()

    text = "\n\n".join(doc.page_content for doc in docs)
    return text


def convert_docx(file_path):
    loader = Docx2txtLoader(file_path)
    docs = loader.load()

    text = "\n\n".join(doc.page_content for doc in docs)
    return text


def save_txt(filename, text):
    txt_path = os.path.join(OUTPUT_DIR, filename)
    with open(txt_path, "w", encoding="utf-8") as f:
        f.write(text)


def main():
    ensure_dirs()

    for file in os.listdir(INPUT_DIR):
        file_path = os.path.join(INPUT_DIR, file)

        if file.lower().endswith(".pdf"):
            print(f"Processing PDF: {file}")
            text = convert_pdf(file_path)
            save_txt(file.replace(".pdf", ".txt"), text)

        elif file.lower().endswith(".docx"):
            print(f"Processing DOCX: {file}")
            text = convert_docx(file_path)
            save_txt(file.replace(".docx", ".txt"), text)

        else:
            print(f"Skipping unsupported file: {file}")


if __name__ == "__main__":
    main()
