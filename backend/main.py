import os
import shutil

from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from rag.pdf_to_text import pdf_to_text
from rag.chunking import chunk_text
from rag.embed_store import build_and_save_index, load_index
from rag.rag_answer import retrieve, generate_answer

app = FastAPI()

@app.get("/health")
def health_check():
    return {
        "status": "healthy",
    }


# -----------------------------
# CORS
# -----------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # later restrict in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# -----------------------------
# Paths
# -----------------------------
DATA_DIR = os.path.join(os.path.dirname(__file__), "data")

PDF_PATH = os.path.join(DATA_DIR, "knowledge.pdf")
INDEX_PATH = os.path.join(DATA_DIR, "index.faiss")
META_PATH = os.path.join(DATA_DIR, "chunks.json")

# -----------------------------
# Global Variables
# -----------------------------
index = None
chunks = None

# -----------------------------
# Request Model
# -----------------------------
class ChatIn(BaseModel):
    message: str


# -----------------------------
# Upload PDF + Ingest
# -----------------------------
@app.post("/upload")
def upload_pdf(file: UploadFile = File(...)):
    global index, chunks

    # Save uploaded PDF
    with open(PDF_PATH, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # Extract text
    #text = pdf_to_text(PDF_PATH)

    text = pdf_to_text(PDF_PATH)

    print("\n" + "=" * 80)
    print("STEP 1 : PDF TEXT")
    print("=" * 80)

    print(text[:2000])

    print(f"\nTotal Characters : {len(text)}")

   # print("TEXT LENGTH:", len(text))

    # Chunk text
    chunks = chunk_text(text)

    print("\n" + "=" * 80)
    print("STEP 2 : CHUNKING")
    print("=" * 80)

    print(f"Total Chunks : {len(chunks)}")

    for i, chunk in enumerate(chunks[:3]):
        print(f"\nChunk {i+1}\n")
        print(chunk)
        print("-" * 60)

    # Build vector DB
    build_and_save_index(chunks, INDEX_PATH, META_PATH)

    # Reload index
    index, chunks = load_index(INDEX_PATH, META_PATH)

    return {
        "status": "success",
        "filename": file.filename,
        "chunks": len(chunks)
    }


# -----------------------------
# Manual Ingest Endpoint
# -----------------------------
@app.post("/ingest")
def ingest():
    global index, chunks

    text = pdf_to_text(PDF_PATH)

    chunks = chunk_text(text)

    build_and_save_index(chunks, INDEX_PATH, META_PATH)

    index, chunks = load_index(INDEX_PATH, META_PATH)

    return {
        "status": "ok",
        "chunks": len(chunks)
    }


# -----------------------------
# Chat Endpoint
# -----------------------------
@app.post("/chat")
def chat(payload: ChatIn):
    global index, chunks

    if index is None or chunks is None:

        if os.path.exists(INDEX_PATH) and os.path.exists(META_PATH):
            index, chunks = load_index(INDEX_PATH, META_PATH)

        else:
            return {
                "answer": "Knowledge base not ingested yet."
            }

    hits = retrieve(payload.message, index, chunks)

    answer = generate_answer(payload.message, hits)

    return {
        "answer": answer
    }

#########Adding health check point here 


