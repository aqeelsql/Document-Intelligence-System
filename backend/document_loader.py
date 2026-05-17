import os
from langchain_community.document_loaders import (
    PyPDFLoader,
    TextLoader,
    Docx2txtLoader
)


def load_document(file_path):
    ext = os.path.splitext(file_path)[1].lower()

    if ext == ".pdf":
        loader = PyPDFLoader(file_path)

    elif ext == ".txt":
        loader = TextLoader(
            file_path,
            encoding="utf-8"
        )

    elif ext == ".docx":
        loader = Docx2txtLoader(file_path)

    else:
        raise ValueError(
            "Unsupported file format"
        )

    return loader.load()