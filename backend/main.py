import os
import shutil

from fastapi import (
    FastAPI,
    UploadFile,
    File,
    Form
)

from fastapi.middleware.cors import (
    CORSMiddleware
)

from backend.rag_pipeline import (
    process_document,
    ask_question
)


app = FastAPI()

UPLOAD_DIR = "data/uploads"

os.makedirs(
    UPLOAD_DIR,
    exist_ok=True
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def home():

    return {
        "message":
        "Document Intelligence System Running"
    }


@app.post("/upload")
async def upload_document(
    file: UploadFile = File(...)
):

    path = os.path.join(
        UPLOAD_DIR,
        file.filename
    )

    with open(
        path,
        "wb"
    ) as buffer:

        shutil.copyfileobj(
            file.file,
            buffer
        )

    result = process_document(path)

    return result


@app.post("/ask")
async def ask_question_api(
    query: str = Form(...)
):

    result = ask_question(query)

    return result