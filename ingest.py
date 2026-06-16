"""
ingest.py
=========
RAG Pipeline — 100% FREE using HuggingFace Embeddings
No OpenAI credits needed for embeddings!

Steps:
1. Load banking documents
2. Clean the data
3. Chunk the documents
4. Generate embeddings (HuggingFace - FREE)
5. Store in Pinecone vector database

Run: python ingest.py
"""

import os
import re
import sys
import json
import time
from dotenv import load_dotenv
from tqdm import tqdm

# LangChain
from langchain_core.documents import Document
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_pinecone import PineconeVectorStore
from langchain_text_splitters import RecursiveCharacterTextSplitter

# Pinecone
from pinecone import Pinecone, ServerlessSpec

# Load environment variables
load_dotenv(override=True)

PINECONE_API_KEY = os.getenv("PINECONE_API_KEY")
INDEX_NAME       = os.getenv("PINECONE_INDEX_NAME", "loan-claims-index")

# HuggingFace model — FREE, no API key needed
HF_MODEL_NAME    = "sentence-transformers/all-MiniLM-L6-v2"
EMBEDDING_DIM    = 384  # dimension for all-MiniLM-L6-v2

# ─────────────────────────────────────────────────────────────
# STEP 1 — LOAD DOCUMENTS
# ─────────────────────────────────────────────────────────────

def load_documents():
    print("\n" + "="*55)
    print("  STEP 1 — LOADING BANKING DOCUMENTS")
    print("="*55)

    sys.path.append("data")
    from banking_data import BANKING_DOCUMENTS
    from banking_data_extended import EXTENDED_BANKING_DOCUMENTS

    all_docs = BANKING_DOCUMENTS + EXTENDED_BANKING_DOCUMENTS
    print(f"  ✅ Core documents loaded       : {len(BANKING_DOCUMENTS)}")
    print(f"  ✅ Extended documents loaded   : {len(EXTENDED_BANKING_DOCUMENTS)}")
    print(f"  ✅ Total documents             : {len(all_docs)}")
    return all_docs


# ─────────────────────────────────────────────────────────────
# STEP 2 — CLEAN THE DATA
# ─────────────────────────────────────────────────────────────

def clean_text(text):
    text = re.sub(r'\n{3,}', '\n\n', text)
    text = re.sub(r' {2,}', ' ', text)
    text = re.sub(r'[^\w\s\.\,\:\;\-\(\)\%\/\+\@\#\•]', '', text)
    text = text.strip()
    return text

def clean_documents(raw_docs):
    print("\n" + "="*55)
    print("  STEP 2 — CLEANING DOCUMENTS")
    print("="*55)

    cleaned = []
    skipped = 0

    for doc in raw_docs:
        text = clean_text(doc["text"])
        if len(text.split()) < 50:
            skipped += 1
            continue
        cleaned.append({
            "id":       doc["id"],
            "text":     text,
            "metadata": doc["metadata"]
        })

    print(f"  ✅ Documents cleaned           : {len(cleaned)}")
    print(f"  ⚠️  Documents skipped           : {skipped}")
    print(f"  ✅ Avg words per doc           : {sum(len(d['text'].split()) for d in cleaned) // len(cleaned)}")
    return cleaned


# ─────────────────────────────────────────────────────────────
# STEP 3 — CHUNK THE DOCUMENTS
# ─────────────────────────────────────────────────────────────

def chunk_documents(cleaned_docs):
    print("\n" + "="*55)
    print("  STEP 3 — CHUNKING DOCUMENTS")
    print("="*55)

    splitter = RecursiveCharacterTextSplitter(
        chunk_size      = 500,
        chunk_overlap   = 50,
        length_function = len,
        separators      = ["\n\n", "\n", ".", " "]
    )

    langchain_docs = []
    for doc in cleaned_docs:
        chunks = splitter.create_documents(
            texts     = [doc["text"]],
            metadatas = [{**doc["metadata"], "doc_id": doc["id"], "source": doc["id"]}]
        )
        langchain_docs.extend(chunks)

    print(f"  ✅ Total chunks created        : {len(langchain_docs)}")
    print(f"  ✅ Avg chunk size (chars)      : {sum(len(d.page_content) for d in langchain_docs) // len(langchain_docs)}")
    print(f"\n  Sample chunk preview:")
    print(f"  {langchain_docs[0].page_content[:200]}...")
    return langchain_docs


# ─────────────────────────────────────────────────────────────
# STEP 4 — LOAD HUGGINGFACE EMBEDDINGS (FREE!)
# ─────────────────────────────────────────────────────────────

def load_embeddings():
    print("\n" + "="*55)
    print("  STEP 4 — LOADING HUGGINGFACE EMBEDDINGS (FREE)")
    print("="*55)

    print(f"  ⏳ Downloading model: {HF_MODEL_NAME}")
    print(f"  ⏳ First time takes 1-2 minutes to download...")

    embeddings = HuggingFaceEmbeddings(
        model_name      = HF_MODEL_NAME,
        model_kwargs    = {"device": "cpu"},
        encode_kwargs   = {"normalize_embeddings": True}
    )

    print(f"  ✅ Embedding model             : {HF_MODEL_NAME}")
    print(f"  ✅ Embedding dimensions        : {EMBEDDING_DIM}")
    print(f"  ✅ Cost                        : FREE 🎉")
    return embeddings


# ─────────────────────────────────────────────────────────────
# STEP 5A — CREATE PINECONE INDEX
# ─────────────────────────────────────────────────────────────

def create_pinecone_index():
    print("\n" + "="*55)
    print("  STEP 5A — SETTING UP PINECONE INDEX")
    print("="*55)

    pc = Pinecone(api_key=PINECONE_API_KEY)
    existing_indexes = [i.name for i in pc.list_indexes()]

    if INDEX_NAME in existing_indexes:
        print(f"  🗑️  Deleting old index: {INDEX_NAME}")
        pc.delete_index(INDEX_NAME)
        time.sleep(5)
        print(f"  ✅ Old index deleted!")

    print(f"  Creating new index : {INDEX_NAME}")
    print(f"  Dimension          : {EMBEDDING_DIM}")
    pc.create_index(
        name      = INDEX_NAME,
        dimension = EMBEDDING_DIM,
        metric    = "cosine",
        spec      = ServerlessSpec(cloud="aws", region="us-east-1")
    )
    print(f"  ⏳ Waiting for index to be ready...")
    time.sleep(10)
    print(f"  ✅ Index created successfully!")
    return pc


# ─────────────────────────────────────────────────────────────
# STEP 5B — STORE IN PINECONE
# ─────────────────────────────────────────────────────────────

def store_in_pinecone(chunks, embeddings):
    print("\n" + "="*55)
    print("  STEP 5B — STORING EMBEDDINGS IN PINECONE")
    print("="*55)

    batch_size    = 50
    total_batches = (len(chunks) + batch_size - 1) // batch_size

    print(f"  Total chunks to upload : {len(chunks)}")
    print(f"  Batch size             : {batch_size}")
    print(f"  Total batches          : {total_batches}\n")

    vectorstore = None

    for i in tqdm(range(0, len(chunks), batch_size), desc="  Uploading to Pinecone"):
        batch = chunks[i:i + batch_size]
        if vectorstore is None:
            vectorstore = PineconeVectorStore.from_documents(
                documents        = batch,
                embedding        = embeddings,
                index_name       = INDEX_NAME,
                pinecone_api_key = PINECONE_API_KEY
            )
        else:
            vectorstore.add_documents(batch)
        time.sleep(0.5)

    print(f"\n  ✅ Successfully uploaded {len(chunks)} chunks to Pinecone!")
    return vectorstore


# ─────────────────────────────────────────────────────────────
# STEP 6 — VERIFY UPLOAD
# ─────────────────────────────────────────────────────────────

def verify_upload(vectorstore):
    print("\n" + "="*55)
    print("  STEP 6 — VERIFYING UPLOAD")
    print("="*55)

    test_queries = [
        "home loan eligibility criteria",
        "personal loan interest rate",
        "CIBIL score requirement",
        "loan claim status",
        "EMI calculation"
    ]

    print("  Running test queries against Pinecone...\n")
    for query in test_queries:
        results = vectorstore.similarity_search(query, k=2)
        print(f"  Query : '{query}'")
        print(f"  Result: {results[0].page_content[:100]}...")
        print(f"  Source: {results[0].metadata.get('category', 'N/A')}\n")

    print("  ✅ Pinecone is working correctly!")


# ─────────────────────────────────────────────────────────────
# SAVE METADATA
# ─────────────────────────────────────────────────────────────

def save_metadata(raw_docs, cleaned_docs, chunks):
    metadata = {
        "total_raw_documents"    : len(raw_docs),
        "total_cleaned_documents": len(cleaned_docs),
        "total_chunks"           : len(chunks),
        "embedding_model"        : HF_MODEL_NAME,
        "embedding_dimensions"   : EMBEDDING_DIM,
        "embedding_cost"         : "FREE - HuggingFace",
        "chunk_size"             : 500,
        "chunk_overlap"          : 50,
        "pinecone_index"         : INDEX_NAME,
        "pinecone_metric"        : "cosine",
        "categories"             : list(set(d["metadata"]["category"] for d in cleaned_docs)),
        "loan_types"             : list(set(d["metadata"]["loan_type"] for d in cleaned_docs)),
    }

    os.makedirs("models", exist_ok=True)
    with open("models/rag_metadata.json", "w") as f:
        json.dump(metadata, f, indent=2)

    print("\n  ✅ Metadata saved → models/rag_metadata.json")


# ─────────────────────────────────────────────────────────────
# MAIN
# ─────────────────────────────────────────────────────────────

def main():
    print("\n" + "🏦 " * 18)
    print("  LOAN CLAIMS CHATBOT — RAG INGESTION PIPELINE")
    print("  Embeddings: HuggingFace (FREE) 🎉")
    print("🏦 " * 18)

    if not PINECONE_API_KEY:
        print("❌ ERROR: PINECONE_API_KEY not found in .env file!")
        return

    print(f"\n  ✅ Pinecone key found")
    print(f"  ✅ Embedding model : {HF_MODEL_NAME} (FREE)")
    print(f"  ✅ Pinecone index  : {INDEX_NAME}")

    raw_docs     = load_documents()
    cleaned_docs = clean_documents(raw_docs)
    chunks       = chunk_documents(cleaned_docs)
    embeddings   = load_embeddings()
    create_pinecone_index()
    vectorstore  = store_in_pinecone(chunks, embeddings)
    verify_upload(vectorstore)
    save_metadata(raw_docs, cleaned_docs, chunks)

    print("\n" + "="*55)
    print("  ✅ INGESTION COMPLETE!")
    print("="*55)
    print(f"  Documents loaded   : {len(raw_docs)}")
    print(f"  Documents cleaned  : {len(cleaned_docs)}")
    print(f"  Chunks in Pinecone : {len(chunks)}")
    print(f"  Index name         : {INDEX_NAME}")
    print(f"  Embedding cost     : FREE 🎉")
    print("\n  🚀 Next step: streamlit run app.py")
    print("="*55 + "\n")


if __name__ == "__main__":
    main()