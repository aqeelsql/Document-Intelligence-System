from langchain_chroma import Chroma
from langchain_community.embeddings import (
    HuggingFaceEmbeddings
)

CHROMA_PATH = "chroma_db"


def get_embedding_model():

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    return embeddings


def get_vector_store():

    embeddings = get_embedding_model()

    db = Chroma(
        persist_directory=CHROMA_PATH,
        embedding_function=embeddings
    )

    return db


def add_documents(chunks):

    db = get_vector_store()

    db.add_documents(chunks)

    # persist() removed in newer versions
    # Chroma auto-saves now

    return db