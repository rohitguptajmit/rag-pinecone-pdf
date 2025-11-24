import os
import uuid
from dotenv import load_dotenv
from pinecone import Pinecone
from pypdf import PdfReader
from openai import OpenAI

load_dotenv()

PINECONE_API_KEY = os.environ["PINECONE_API_KEY"]
PINECONE_INDEX_NAME = os.environ.get("PINECONE_INDEX_NAME", "pdf-rag-index")
EMBEDDING_MODEL = os.environ.get("EMBEDDING_MODEL", "text-embedding-3-small")

pc = Pinecone(api_key=PINECONE_API_KEY)
index = pc.Index(PINECONE_INDEX_NAME)

client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])

DATA_DIR = "data"


def read_pdf_text(pdf_path: str) -> str:
    reader = PdfReader(pdf_path)
    pages = []
    for page in reader.pages:
        text = page.extract_text() or ""
        pages.append(text)
    return "\n\n".join(pages)


def chunk_text(text: str, chunk_size: int = 800, overlap: int = 200):
    text = " ".join(text.split())  # normalize whitespace
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end]
        chunks.append(chunk)
        start = end - overlap
        if start < 0:
            start = 0
    return chunks


def embed_texts(texts):
    response = client.embeddings.create(
        model=EMBEDDING_MODEL,
        input=texts
    )
    return [item.embedding for item in response.data]


def ingest_pdfs():
    all_chunks = []
    metadata_list = []

    for filename in os.listdir(DATA_DIR):
        if not filename.lower().endswith(".pdf"):
            continue
        path = os.path.join(DATA_DIR, filename)
        print(f"Reading {path}...")
        text = read_pdf_text(path)
        chunks = chunk_text(text, chunk_size=800, overlap=200)

        for i, chunk in enumerate(chunks):
            all_chunks.append(chunk)
            metadata_list.append({
                "source": filename,
                "chunk_id": i,
            })

    if not all_chunks:
        print("No PDFs found in 'data/' or PDFs had no text.")
        return

    print(f"Total chunks to embed: {len(all_chunks)}")

    batch_size = 50
    for i in range(0, len(all_chunks), batch_size):
        batch_texts = all_chunks[i:i + batch_size]
        batch_meta = metadata_list[i:i + batch_size]
        print(f"Embedding batch {i} to {i + len(batch_texts) - 1}...")
        embeddings = embed_texts(batch_texts)

        vectors = []
        for text, emb, meta in zip(batch_texts, embeddings, batch_meta):
            vec_id = str(uuid.uuid4())
            vectors.append({
                "id": vec_id,
                "values": emb,
                "metadata": {
                    "text": text,
                    **meta
                }
            })

        index.upsert(vectors=vectors)
        print(f"Upserted {len(vectors)} vectors to Pinecone.")

    print("Ingestion complete.")


if __name__ == "__main__":
    ingest_pdfs()
