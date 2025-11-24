import os
from dotenv import load_dotenv
from pinecone import Pinecone, ServerlessSpec

load_dotenv()

pc = Pinecone(api_key=os.environ["PINECONE_API_KEY"])
index_name = os.environ.get("PINECONE_INDEX_NAME", "pdf-rag-index")

existing = [idx["name"] for idx in pc.list_indexes()]

if index_name in existing:
    print(f"Index '{index_name}' already exists.")
else:
    print(f"Creating index '{index_name}'...")
    pc.create_index(
        name=index_name,
        dimension=1536,  # text-embedding-3-small => 1536
        metric="cosine",
        spec=ServerlessSpec(
            cloud=os.environ.get("PINECONE_CLOUD", "aws"),
            region=os.environ.get("PINECONE_REGION", "us-east-1"),
        ),
    )
    print("Index created. It may take a minute to become ready.")
