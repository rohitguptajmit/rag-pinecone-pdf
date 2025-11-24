import os
from dotenv import load_dotenv
from pinecone import Pinecone
from openai import OpenAI

load_dotenv()

PINECONE_API_KEY = os.environ["PINECONE_API_KEY"]
PINECONE_INDEX_NAME = os.environ.get("PINECONE_INDEX_NAME", "pdf-rag-index")
EMBEDDING_MODEL = os.environ.get("EMBEDDING_MODEL", "text-embedding-3-small")
CHAT_MODEL = os.environ.get("CHAT_MODEL", "gpt-4.1-mini")

pc = Pinecone(api_key=PINECONE_API_KEY)
index = pc.Index(PINECONE_INDEX_NAME)

client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])


def embed_query(query: str):
    resp = client.embeddings.create(
        model=EMBEDDING_MODEL,
        input=[query]
    )
    return resp.data[0].embedding


def retrieve(query: str, top_k: int = 5):
    query_emb = embed_query(query)
    res = index.query(
        vector=query_emb,
        top_k=top_k,
        include_metadata=True
    )
    return res.matches


def build_context(matches):
    texts = []
    for m in matches:
        meta = m.metadata or {}
        source = meta.get("source", "unknown")
        text = meta.get("text", "")
        chunk_id = meta.get("chunk_id", "n/a")
        texts.append(f"[{source} – chunk {chunk_id}]\n{text}")
    return "\n\n---\n\n".join(texts)


def answer_question(query: str):
    matches = retrieve(query, top_k=5)
    if not matches:
        return "I couldn't find any relevant information in the documents."

    context = build_context(matches)

    system_prompt = (
        "You are a helpful assistant that answers questions only using the provided context. "
        "If the answer is not in the context, say you don't know."
    )

    user_content = f"Context:\n{context}\n\nQuestion: {query}"

    completion = client.chat.completions.create(
        model=CHAT_MODEL,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_content},
        ],
        temperature=0.1,
    )

    return completion.choices[0].message.content


if __name__ == "__main__":
    while True:
        q = input("\nAsk a question (or 'exit'): ")
        if q.lower() in {"exit", "quit"}:
            break
        ans = answer_question(q)
        print("\nAnswer:")
        print(ans)
