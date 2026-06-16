"""
chatbot.py
==========
Core RAG Chatbot Logic - New LangChain Style (No deprecated chains)
- HuggingFace Embeddings (FREE)
- Pinecone Vector Search
- Groq Llama3 (FREE chat AI)
"""

import os
from dotenv import load_dotenv
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_pinecone import PineconeVectorStore
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.messages import HumanMessage, AIMessage
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

load_dotenv(override=True)

PINECONE_API_KEY = os.getenv("PINECONE_API_KEY")
INDEX_NAME       = os.getenv("PINECONE_INDEX_NAME", "loan-claims-index")
GROQ_API_KEY     = os.getenv("GROQ_API_KEY")
GROQ_MODEL       = os.getenv("GROQ_MODEL", "llama3-70b-8192")
HF_MODEL_NAME    = os.getenv("EMBEDDING_MODEL", "sentence-transformers/all-MiniLM-L6-v2")


# ─────────────────────────────────────────────────────────────
# LOAD VECTOR STORE
# ─────────────────────────────────────────────────────────────

def load_vectorstore():
    print("  🔗 Loading HuggingFace embeddings...")
    embeddings = HuggingFaceEmbeddings(
        model_name    = HF_MODEL_NAME,
        model_kwargs  = {"device": "cpu"},
        encode_kwargs = {"normalize_embeddings": True}
    )
    print(f"  🔗 Connecting to Pinecone: {INDEX_NAME}")
    vectorstore = PineconeVectorStore(
        index_name       = INDEX_NAME,
        embedding        = embeddings,
        pinecone_api_key = PINECONE_API_KEY
    )
    return vectorstore


# ─────────────────────────────────────────────────────────────
# LOAN CHATBOT CLASS
# ─────────────────────────────────────────────────────────────

class LoanChatbot:

    def __init__(self):
        print("\n" + "="*50)
        print("  🏦 LOAN CLAIMS CHATBOT INITIALIZING...")
        print("="*50)

        # Load vectorstore
        self.vectorstore = load_vectorstore()
        self.retriever   = self.vectorstore.as_retriever(
            search_type   = "similarity",
            search_kwargs = {"k": 4}
        )

        # Load Groq LLM
        print(f"  🤖 Loading Groq: {GROQ_MODEL}")
        self.llm = ChatGroq(
            groq_api_key = GROQ_API_KEY,
            model_name   = GROQ_MODEL,
            temperature  = 0.2,
            max_tokens   = 1000
        )

        # Conversation history
        self.chat_history = []

        # Prompt
        self.prompt = ChatPromptTemplate.from_messages([
            ("system", """You are an expert Loan Claims Assistant for a banking institution.
Help customers with loan eligibility, claim status, documents, EMI, CIBIL score,
grievances, and all banking loan queries.
Use the context below from our loan policy documents to answer accurately.
Be professional, empathetic, and helpful.

Context from loan documents:
{context}"""),
            MessagesPlaceholder(variable_name="chat_history"),
            ("human", "{question}")
        ])

        print("  ✅ Chatbot ready!\n")

    def _format_docs(self, docs):
        return "\n\n".join(doc.page_content for doc in docs)

    def chat(self, user_message: str) -> dict:
        try:
            # Retrieve relevant docs
            docs = self.retriever.invoke(user_message)
            context = self._format_docs(docs)

            # Get sources
            sources = []
            for doc in docs:
                cat = doc.metadata.get("category", "general")
                if cat not in sources:
                    sources.append(cat)

            # Build prompt
            messages = self.prompt.format_messages(
                context      = context,
                chat_history = self.chat_history,
                question     = user_message
            )

            # Get answer from Groq
            response = self.llm.invoke(messages)
            answer   = response.content

            # Update history (keep last 5 exchanges)
            self.chat_history.append(HumanMessage(content=user_message))
            self.chat_history.append(AIMessage(content=answer))
            if len(self.chat_history) > 10:
                self.chat_history = self.chat_history[-10:]

            return {
                "answer":  answer,
                "sources": sources,
                "success": True
            }

        except Exception as e:
            return {
                "answer":  f"Sorry, error: {str(e)}. Please try again.",
                "sources": [],
                "success": False
            }

    def reset_memory(self):
        self.chat_history = []
        return "Conversation history cleared!"


# ─────────────────────────────────────────────────────────────
# TEST
# ─────────────────────────────────────────────────────────────

if __name__ == "__main__":
    chatbot = LoanChatbot()

    test_questions = [
        "What is the minimum CIBIL score for a home loan?",
        "Am I eligible for a personal loan with Rs. 30,000 salary?",
        "What documents do I need for a car loan?",
        "How can I check my loan claim status?",
        "What happens if I miss an EMI payment?"
    ]

    print("\n" + "="*50)
    print("  🧪 TESTING CHATBOT")
    print("="*50)

    for i, question in enumerate(test_questions, 1):
        print(f"\n  Q{i}: {question}")
        result = chatbot.chat(question)
        print(f"  A{i}: {result['answer'][:300]}...")
        print(f"  Sources: {result['sources']}")
        print("-"*50)

    print("\n  ✅ Chatbot test complete!")
    print("  🚀 Next step: streamlit run app.py")