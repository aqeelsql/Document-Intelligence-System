from dotenv import load_dotenv

from langchain_text_splitters import (
    RecursiveCharacterTextSplitter
)

from langchain.chains import RetrievalQA

from langchain_groq import ChatGroq

from backend.document_loader import (
    load_document
)

from backend.vector_store import (
    get_vector_store,
    add_documents
)

load_dotenv()


def process_document(file_path):

    docs = load_document(file_path)

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )

    chunks = splitter.split_documents(docs)

    add_documents(chunks)

    return {
        "message": "Document processed successfully",
        "chunks": len(chunks)
    }


def ask_question(question):

    db = get_vector_store()

    retriever = db.as_retriever(
        search_kwargs={"k": 3}
    )

    llm = ChatGroq(
    model="llama-3.1-8b-instant",
    temperature=0
    )

    qa_chain = RetrievalQA.from_chain_type(
        llm=llm,
        retriever=retriever,
        chain_type="stuff",
        return_source_documents=True
    )

    result = qa_chain.invoke({
        "query": question
    })

    return {
        "answer": result["result"]
    }