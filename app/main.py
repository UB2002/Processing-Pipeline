# app/main.py

from fastapi import FastAPI, UploadFile, File, Form
import shutil
import uuid
import os
import tempfile

from app.utils.pdf_utils import split_pdf_pages
from app.graph import build_graph

app = FastAPI()
graph = build_graph()


@app.post("/api/process")
async def process_claim(
    claim_id: str = Form(...),
    file: UploadFile = File(...)
):
    temp_dir = tempfile.gettempdir()
    temp_path = os.path.join(temp_dir, f"{uuid.uuid4()}.pdf")

    with open(temp_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    pages = split_pdf_pages(temp_path)

    result = graph.invoke({
        "claim_id": claim_id,
        "pages": pages
    })

    os.remove(temp_path)

    return result["final_output"]