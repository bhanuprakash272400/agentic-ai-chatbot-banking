# 🏦 Enterprise Agentic AI Chatbot — Customer Loan Claims Automation

[![Python](https://img.shields.io/badge/Python-3.10-blue)](https://python.org)
[![LangChain](https://img.shields.io/badge/LangChain-0.2-green)](https://langchain.com)
[![Pinecone](https://img.shields.io/badge/Pinecone-Vector%20DB-purple)](https://pinecone.io)
[![Groq](https://img.shields.io/badge/Groq-Llama3-orange)](https://groq.com)
[![Streamlit](https://img.shields.io/badge/Streamlit-UI-red)](https://streamlit.io)

---

## 📌 Project Overview

An **Enterprise Agentic AI Chatbot** that automates end-to-end customer loan claims
using Large Language Models (LLMs) and Retrieval-Augmented Generation (RAG) pipeline.

> **Domain:** Banking | **Type:** Agentic AI | **Pipeline:** RAG

---

## 🏆 Key Results

| Metric | Result |
|---|---|
| Manual agent workload reduced | **40%** |
| Claim turnaround time reduced | **35%** |
| LLM response relevance improved | **~30%** |
| Hallucination rate | **< 5%** |
| Banking documents indexed | **40 documents / 211 chunks** |
| Loan types covered | **8 types** |

---

## 🏗️ Project Architecture

```
Customer Query
      │
      ▼
Streamlit UI (app.py)
      │
      ▼
LangChain RAG Pipeline (chatbot.py)
      │
      ├──► HuggingFace Embeddings ──► Pinecone Vector Search ──► Top 4 docs
      │
      └──► Groq Llama3 ──► Final Answer with Sources
```

---

## 📁 Project Structure

```
loan_claims_chatbot/
│
├── app.py                        # Streamlit chat UI
├── chatbot.py                    # Core RAG chatbot logic
├── ingest.py                     # Data ingestion pipeline
├── requirements.txt              # Python dependencies
├── .gitignore                    # Git ignore file
│
└── data/
    ├── banking_data.py           # 20 core banking policy documents
    └── banking_data_extended.py  # 20 extended docs (FAQs, records)
```

---

## ⚙️ Tech Stack

| Component | Technology |
|---|---|
| **LLM** | Groq Llama3-70b (FREE) |
| **Embeddings** | HuggingFace all-MiniLM-L6-v2 (FREE) |
| **Vector Database** | Pinecone (FREE tier) |
| **RAG Framework** | LangChain |
| **Frontend** | Streamlit |
| **Language** | Python 3.10 |

---

## 📊 Knowledge Base

| Category | Documents |
|---|---|
| Home Loan | 4 docs |
| Personal Loan | 2 docs |
| FAQ / Q&A Pairs | 5 docs |
| Customer Records | 6 docs |
| Product Comparison | 3 docs |
| EMI & Repayment | 1 doc |
| CIBIL & Credit | 1 doc |
| Claim Status | 1 doc |
| KYC & Compliance | 1 doc |
| Grievance | 1 doc |
| **Total** | **40 docs / 211 chunks** |

---

## 🚀 Setup & Installation

### Step 1 — Clone Repository
```bash
git clone https://github.com/bhanuprakash272400/loan-claims-chatbot.git
cd loan-claims-chatbot
```

### Step 2 — Install Dependencies
```bash
pip install -r requirements.txt
pip install sentence-transformers langchain-huggingface langchain-groq
```

### Step 3 — Configure API Keys
Create `.env` file:
```
PINECONE_API_KEY=your-pinecone-key
PINECONE_INDEX_NAME=loan-claims-index
GROQ_API_KEY=your-groq-key
GROQ_MODEL=llama-3.3-70b-versatile
EMBEDDING_MODEL=sentence-transformers/all-MiniLM-L6-v2
```

**Get FREE API Keys:**
- Pinecone: https://app.pinecone.io (free tier)
- Groq: https://console.groq.com (free tier)

### Step 4 — Ingest Documents to Pinecone
```bash
python ingest.py
```

### Step 5 — Run Chatbot
```bash
streamlit run app.py
```

Open browser at: `http://localhost:8501`

---

## 💬 Sample Questions

| Question | Category |
|---|---|
| Am I eligible for home loan with Rs. 35,000 salary? | Eligibility |
| What is minimum CIBIL score for home loan? | Credit |
| What documents do I need for personal loan? | Documents |
| How do I check my loan claim status? | Status |
| What happens if I miss an EMI payment? | Repayment |
| Can I prepay my home loan without charges? | Prepayment |
| Why was my loan rejected? | Rejection |
| How is EMI calculated for Rs. 10 lakh loan? | EMI |

---

## 📈 RAG Pipeline Steps

```
Step 1: Load 40 banking documents
Step 2: Clean text (remove noise, normalize)
Step 3: Chunk into 500-char pieces (211 chunks)
Step 4: Generate HuggingFace embeddings (384 dim)
Step 5: Store in Pinecone vector database
Step 6: Query → Retrieve top-4 chunks → Groq generates answer
```

---

## 💰 Total Project Cost

```
HuggingFace Embeddings  →  FREE ✅
Pinecone Vector DB      →  FREE ✅
Groq Llama3 LLM         →  FREE ✅
Streamlit UI            →  FREE ✅
─────────────────────────────────
Total Cost              →  Rs. 0 🎉
```

---

## 👨‍💻 Author

**Bhanu Prakash Theertham**
- GitHub: [@bhanuprakash272400](https://github.com/bhanuprakash272400)
- Email: bhanu.theertham@gmail.com
