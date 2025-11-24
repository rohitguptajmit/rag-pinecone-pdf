# 📚 RAG with Pinecone & PDFs — Complete Beginner Guide

This README explains **step-by-step** how to set up and run a **Retrieval-Augmented Generation (RAG)** project that stores PDF content in **Pinecone** and lets you query answers using **OpenAI**.

✅ No Pinecone experience required   
✅ Just follow the steps in order  

---

## ✅ 0. What This Project Does

By the end, you will be able to:

- Upload PDFs
- Store their content in Pinecone as vectors
- Ask questions and get answers based ONLY on your PDFs

This is the core of a RAG workflow.

---

## ✅ 1. Requirements

- Python 3.9+
- OpenAI account
- Pinecone account

No ML or vector database experience needed.

---

## ✅ 2. Download the Project

1. Go to the GitHub repository
2. Click **Code → Download ZIP**
3. Extract it anywhere on your system
4. Open the extracted folder (example: `rag-pinecone-pdf`)

---

## ✅ 3. Create & Activate Virtual Environment

Open a terminal/PowerShell **inside the project folder**.

### Create virtual environment

    python -m venv .venv

### Activate it

**PowerShell**

    .venv\Scripts\Activate.ps1

**Command Prompt**

    .venv\Scripts\activate

You should now see:

    (.venv)

✅ This confirms the environment is active.

---

## ✅ 4. Install Dependencies

With the virtual environment active:

    pip install -r requirements.txt

This installs needed packages such as Pinecone, OpenAI, and PDF tools.

---

## ✅ 5. Create a Pinecone Account & Get Keys

### ✅ Step 1 — Sign Up

1. Go to https://app.pinecone.io
2. Click **Sign Up**
3. Create a free account

### ✅ Step 2 — Understand Projects

After login, you will see a **Default Project** (or you can create a new one). This project will contain:

- Your indexes
- Your API keys
- Your environment settings

### ✅ Step 3 — Get Your Pinecone API Key

1. Left Sidebar → **API Keys**
2. Locate the default key or create a new one
3. Copy the **API Key**

⚠️ Keep this private.

### ✅ Step 4 — Find Cloud & Region

These values define where your Pinecone index runs.

#### Method A — Index Details (Recommended)

When you click an index, you will see labels like:

    Cloud: AWS
    Region: us-east-1

Then you will use:

    PINECONE_CLOUD=aws
    PINECONE_REGION=us-east-1

#### Method B — Environment Field

On the API Keys page, you may see something like:

    Environment: gcp-us-central1

This means:

    PINECONE_CLOUD=gcp
    PINECONE_REGION=us-central1

✅ Cloud must be lowercase (`aws`, `gcp`, `azure`)  
✅ Region must match exactly

If you haven’t created an index yet, don’t worry — these values will still be shown in your environment settings.

---

## ✅ 6. Create an OpenAI API Key

### Step 1

Go to https://platform.openai.com

### Step 2

Log in → Go to **API Keys**

### Step 3

Click **Create new secret key**

Copy your key.

⚠️ Never post or upload it publicly.

---

## ✅ 7. Create a `.env` File

Inside the project folder, create a file named:

    .env

Add:

    OPENAI_API_KEY=your_openai_key_here
    PINECONE_API_KEY=your_pinecone_key_here
    PINECONE_INDEX_NAME=pdf-rag-index
    PINECONE_CLOUD=your_cloud_here
    PINECONE_REGION=your_region_here
    EMBEDDING_MODEL=text-embedding-3-small
    CHAT_MODEL=gpt-4.1-mini

Replace the values with your actual keys, cloud, and region.


---

## ✅ 8. Add Your PDFs

Locate the folder:

    data/

Place one or more PDF files inside it, for example:

    data/
    ├─ report.pdf
    ├─ manual.pdf

These documents will become searchable through RAG.

---

## ✅ 9. Create Your Pinecone Index (One Time Only)

In your terminal:

    python create_index.py

What you may see:

- `Index created.` ✅
- or `Index already exists.` ✅

If you get an error about region or cloud, re-check your `.env` values.

This step only needs to be run once unless you delete the index.

---

## ✅ 10. Ingest PDFs into Pinecone

This step:

- Extracts text from PDFs
- Splits text into chunks
- Creates vector embeddings
- Uploads them to Pinecone

Run:

    python ingest.py

Expected messages include:

- Reading PDFs
- Embedding chunks
- Uploading vectors
- Ingestion complete

You only need to run this again if you add new PDFs.

---

## ✅ 11. Query Your Documents

Run:

    python query.py

Then type a question, such as:

    What is the main topic of the report?

The system will:

- Convert your question into an embedding
- Retrieve relevant chunks from Pinecone
- Generate an answer based only on your PDFs

To exit:

    exit

---

## ✅ 12. How the RAG Workflow Works

1️⃣ PDFs → Text extraction  
2️⃣ Text → Chunking  
3️⃣ Chunks → Embeddings  
4️⃣ Embeddings → Stored in Pinecone  
5️⃣ User query → Embedding  
6️⃣ Pinecone retrieves similar chunks  
7️⃣ OpenAI model answers using retrieved context  

✅ Answers come from **your documents**, not the model’s memory.

---

## ✅ 13. Common Issues & Fixes

### ❌ Wrong Region/Cloud
Double-check the Pinecone dashboard.

### ❌ Missing API Keys
Ensure the `.env` file exists and is correctly filled.

### ❌ Wrong Pinecone Package Installed
If you see errors mentioning `pinecone-client`, uninstall it and reinstall `pinecone`.

---

## ✅ 14. Optional Next Steps

- Add Streamlit UI
- Support more file types (Word, TXT)
- Add metadata filters
- Deploy as a web app

---

You’re now ready to explore RAG 🚀
```markdown
