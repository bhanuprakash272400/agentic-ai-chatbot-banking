"""
app.py
======
Streamlit Chat UI for Loan Claims Chatbot
Run: streamlit run app.py
"""

import streamlit as st
from chatbot import LoanChatbot

# ─────────────────────────────────────────────────────────────
# PAGE CONFIG
# ─────────────────────────────────────────────────────────────

st.set_page_config(
    page_title = "🏦 Loan Claims Assistant",
    page_icon  = "🏦",
    layout     = "wide"
)

# ─────────────────────────────────────────────────────────────
# CUSTOM CSS
# ─────────────────────────────────────────────────────────────

st.markdown("""
<style>
    .main-header {
        background: linear-gradient(90deg, #1a237e, #0d47a1);
        padding: 20px;
        border-radius: 12px;
        color: white;
        text-align: center;
        margin-bottom: 20px;
    }
    .chat-user {
        background-color: #e3f2fd;
        padding: 12px 16px;
        border-radius: 15px 15px 3px 15px;
        margin: 8px 0;
        margin-left: 20%;
        color: #1a237e;
        font-size: 14px;
    }
    .chat-bot {
        background-color: #f5f5f5;
        padding: 12px 16px;
        border-radius: 15px 15px 15px 3px;
        margin: 8px 0;
        margin-right: 20%;
        color: #333;
        font-size: 14px;
        border-left: 4px solid #1565c0;
    }
    .source-tag {
        background-color: #e8eaf6;
        color: #3949ab;
        padding: 2px 8px;
        border-radius: 12px;
        font-size: 11px;
        margin-right: 4px;
    }
    .metric-card {
        background: #e8f5e9;
        padding: 10px;
        border-radius: 8px;
        text-align: center;
    }
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────
# HEADER
# ─────────────────────────────────────────────────────────────

st.markdown("""
<div class="main-header">
    <h1>🏦 Loan Claims Assistant</h1>
    <p>Powered by Groq Llama3 | HuggingFace | Pinecone RAG | LangChain</p>
</div>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────
# SIDEBAR
# ─────────────────────────────────────────────────────────────

with st.sidebar:
    st.markdown("### 🏦 Loan Claims Chatbot")
    st.markdown("---")

    st.markdown("**💡 Sample Questions:**")
    sample_questions = [
        "Am I eligible for home loan with Rs. 35,000 salary?",
        "What is minimum CIBIL score for home loan?",
        "What documents do I need for personal loan?",
        "How do I check my loan claim status?",
        "My ARN is LN2024001. What is the process?",
        "Why was my loan rejected?",
        "How is EMI calculated for Rs. 10 lakh loan?",
        "Can I prepay my home loan?",
        "What happens if I miss EMI payment?",
        "How do I escalate a grievance?"
    ]

    for q in sample_questions:
        if st.button(q, key=q, use_container_width=True):
            st.session_state.pending_question = q

    st.markdown("---")

    if st.button("🔄 Clear Conversation", use_container_width=True):
        st.session_state.messages = []
        if "chatbot" in st.session_state:
            st.session_state.chatbot.reset_memory()
        st.success("Conversation cleared!")

    st.markdown("---")
    st.markdown("""
    **🔍 Powered by:**
    - 🤖 Groq Llama3 (FREE)
    - 🔗 HuggingFace Embeddings (FREE)
    - 📦 Pinecone Vector DB (FREE)
    - 🦜 LangChain RAG
    - 🎨 Streamlit UI
    """)

    st.markdown("---")
    st.markdown("""
    **📊 Knowledge Base:**
    - 40 banking documents
    - 211 chunks in Pinecone
    - 8 loan types covered
    """)

# ─────────────────────────────────────────────────────────────
# INITIALIZE CHATBOT
# ─────────────────────────────────────────────────────────────

@st.cache_resource
def get_chatbot():
    return LoanChatbot()

if "chatbot" not in st.session_state:
    with st.spinner("🔄 Loading chatbot... Please wait..."):
        st.session_state.chatbot = get_chatbot()

# ─────────────────────────────────────────────────────────────
# CHAT STATE
# ─────────────────────────────────────────────────────────────

if "messages" not in st.session_state:
    st.session_state.messages = []
    st.session_state.messages.append({
        "role":    "assistant",
        "content": """👋 Hello! I am your **Loan Claims Assistant**.

I can help you with:
- 🏠 **Home Loan** — eligibility, documents, process
- 💳 **Personal Loan** — instant approval, requirements
- 🚗 **Car Loan** — new and used vehicle loans
- 🎓 **Education Loan** — study in India and abroad
- 🥇 **Gold Loan** — instant funds against gold
- 🏢 **Business Loan** — MSME and startup loans
- 📋 **Claim Status** — track your application
- 💰 **EMI Calculator** — plan your repayments

How can I assist you today?""",
        "sources": []
    })

# ─────────────────────────────────────────────────────────────
# DISPLAY CHAT HISTORY
# ─────────────────────────────────────────────────────────────

for msg in st.session_state.messages:
    if msg["role"] == "user":
        st.markdown(
            f'<div class="chat-user">👤 {msg["content"]}</div>',
            unsafe_allow_html=True
        )
    else:
        sources_html = ""
        if msg.get("sources"):
            sources_html = "<br><small>📚 Sources: " + " ".join(
                [f'<span class="source-tag">{s.replace("_", " ").title()}</span>'
                 for s in msg["sources"]]
            ) + "</small>"

        st.markdown(
            f'<div class="chat-bot">🤖 {msg["content"]}{sources_html}</div>',
            unsafe_allow_html=True
        )

# ─────────────────────────────────────────────────────────────
# HANDLE SIDEBAR BUTTON CLICK
# ─────────────────────────────────────────────────────────────

if "pending_question" in st.session_state:
    pending = st.session_state.pop("pending_question")
    st.session_state.messages.append({
        "role":    "user",
        "content": pending
    })

    with st.spinner("🔍 Searching loan policies..."):
        result = st.session_state.chatbot.chat(pending)
        st.session_state.messages.append({
            "role":    "assistant",
            "content": result["answer"],
            "sources": result.get("sources", [])
        })
    st.rerun()

# ─────────────────────────────────────────────────────────────
# CHAT INPUT
# ─────────────────────────────────────────────────────────────

user_input = st.chat_input("Ask about your loan claim, eligibility, documents...")

if user_input:
    st.session_state.messages.append({
        "role":    "user",
        "content": user_input
    })

    with st.spinner("🔍 Searching loan policies and generating response..."):
        result = st.session_state.chatbot.chat(user_input)
        st.session_state.messages.append({
            "role":    "assistant",
            "content": result["answer"],
            "sources": result.get("sources", [])
        })

    st.rerun()