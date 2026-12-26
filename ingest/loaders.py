from langchain_community.document_loaders import PyPDFLoader, Docx2txtLoader
import os

def load_documents(path: str):
    """Load every .pdf and .docx file in `path` (extension case ignored)."""
    docs = []
    for file in os.listdir(path):
        full_path = os.path.join(path, file)
        ext = os.path.splitext(file)[1].lower()
        if ext == ".pdf":
            docs.extend(PyPDFLoader(full_path).load())
        elif ext == ".docx":
            docs.extend(Docx2txtLoader(full_path).load())
    return docs
