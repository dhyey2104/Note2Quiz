from langchain_community.document_loaders import (
    PyPDFLoader,
    TextLoader,
    Docx2txtLoader
)

# -----------------------------------
# LOAD DOCUMENT FUNCTION
# -----------------------------------

def load_document(file_path):

    # PDF
    if file_path.endswith(".pdf"):
        loader = PyPDFLoader(file_path)

    # TXT
    elif file_path.endswith(".txt"):
        loader = TextLoader(file_path)

    # DOCX
    elif file_path.endswith(".docx",".doc"):
        loader = Docx2txtLoader(file_path)

    else:
        raise ValueError("Unsupported file format")

    documents = loader.load()

    return documents