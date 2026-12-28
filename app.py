
"""Premium Streamlit UI for Pakistan Law RAG Assistant."""
import textwrap
import streamlit as st
from ingest import main as ingest_documents
from rag import PakistanLawRAG
from config import TOP_K
from vector_store import get_collection

@st.cache_resource
def get_assistant():
    return PakistanLawRAG()


@st.cache_data(ttl=600)
def get_indexed_count():
    return get_collection().count()

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="PakLaw AI | Legal Assistant",
    page_icon="⚖️",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.set_page_config(
    page_title="PakLaw AI | Legal Assistant",
    page_icon="⚖️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -------- AUTOMATIC DATABASE INITIALIZATION --------

try:
    collection = get_collection()

    if collection.count() == 0:
        with st.spinner("Building Pakistan Law Knowledge Base..."):
            ingest_documents()

    st.success("Legal Knowledge Base is ready!")

except Exception as e:
    st.error(f"Knowledge Base Initialization Failed: {e}")
    st.stop()
# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>

/* Main background */
.stApp {
    background: linear-gradient(135deg, #07111f 0%, #101c30 55%, #14243b 100%);
    color: #f1f5f9;
}

/* Hide only Streamlit menu and footer */
#MainMenu, footer {
    visibility: hidden;
}

/* Keep header visible for sidebar toggle */
header {
    visibility: visible;
    background: transparent;
}
/* Main content */
.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
    max-width: 1250px;
}

/* Main title */
.main-title {
    font-size: 38px;
    font-weight: 800;
    color: #f8fafc;
    letter-spacing: -1px;
    margin-bottom: 5px;
}

.gold {
    color: #d6ad60;
}

.subtitle {
    color: #9eafc4;
    font-size: 15px;
    margin-bottom: 30px;
}

/* Header card */
.hero {
    background: linear-gradient(120deg, #172b43, #203b56);
    border: 1px solid rgba(214,173,96,0.35);
    padding: 28px;
    border-radius: 18px;
    margin-bottom: 25px;
    box-shadow: 0 10px 35px rgba(0,0,0,0.20);
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: #091525;
    border-right: 1px solid #24374d;
}

section[data-testid="stSidebar"] * {
    color: #e2e8f0;
}

/* Metric card */
div[data-testid="stMetric"] {
    background: #14263b;
    padding: 18px;
    border-radius: 13px;
    border: 1px solid #30445c;
}

div[data-testid="stMetric"] label {
    color: #aabbd0 !important;
}

div[data-testid="stMetricValue"] {
    color: #e5bd70 !important;
}

/* Chat messages */
div[data-testid="stChatMessage"] {
    background: rgba(24, 43, 65, 0.85);
    border: 1px solid #30445c;
    border-radius: 15px;
    padding: 18px;
    margin-bottom: 15px;
}

/* Chat input */
div[data-testid="stChatInput"] {
    background: #14263b;
    border: 1px solid #52667d;
    border-radius: 15px;
}

/* Buttons */
.stButton > button {
    background: linear-gradient(90deg, #bd9149, #e0bd79);
    color: #101827 !important;
    border: none;
    border-radius: 10px;
    font-weight: 700;
    padding: 10px 18px;
    transition: 0.3s ease;
}

.stButton > button:hover {
    background: #f0d394;
    transform: translateY(-2px);
}

/* Expanders */
div[data-testid="stExpander"] {
    background: #12243a;
    border: 1px solid #344b63;
    border-radius: 12px;
}

/* Divider */
hr {
    border-color: #30445c;
}

/* Footer */
.footer {
    text-align: center;
    color: #8497ad;
    font-size: 12px;
    padding: 25px 0 10px;
}

</style>
""", unsafe_allow_html=True)


# ---------------- SIDEBAR ----------------

with st.sidebar:

    st.markdown(
        "<h1 style='color:#d6ad60;'>⚖️ PakLaw AI</h1>",
        unsafe_allow_html=True
    )

    st.caption("Your Intelligent Pakistan Law Assistant")

    st.divider()

    st.markdown("### 📚 Knowledge Base")

    try:
        count = get_collection().count()
        st.metric("Indexed Legal Chunks", count)
    except Exception:
        st.warning("Vector database is not ready.")

    st.divider()

    st.markdown("### 📄 Indexed Documents")

    st.markdown("""
    **01.** Legal Practitioners & Bar Councils Act, 1973

    **02.** Pakistan Legal Practitioners & Bar Councils Rules, 1976
    """)

    st.divider()

    st.markdown("### ⚙️ System Information")

    st.caption("AI Engine: Groq")
    st.caption("Architecture: Retrieval Augmented Generation")
    st.caption(f"Retrieval Results: Top {TOP_K}")

    st.divider()

    if st.button("🗑️ Clear Conversation", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    st.markdown(
        "<p style='color:#8193a8;font-size:12px;'>"
        "PakLaw AI • Legal Research Assistant"
        "</p>",
        unsafe_allow_html=True
    )






# ---------------- HERO SECTION ----------------

st.markdown(
    "<h1 style='color:#f8fafc;font-size:38px;'>"
    "Pakistan <span style='color:#d6ad60;'>Law</span> Assistant"
    "</h1>",
    unsafe_allow_html=True
)

st.markdown(
    "Ask legal questions and explore your indexed Pakistan law documents."
)





# ---------------- SESSION STATE ----------------

if "messages" not in st.session_state:
    st.session_state.messages = []


# ---------------- WELCOME SCREEN ----------------

if not st.session_state.messages:

    st.markdown("### 👋 Welcome! How can I help you?")

    st.markdown(
        "<p style='color:#9eafc4;'>"
        "Ask a question about the available legal documents."
        "</p>",
        unsafe_allow_html=True
    )

    col1, col2 = st.columns(2)

    with col1:
        st.info("📘 **Acts & Legislation**\n\nExplore provisions of the 1973 Act.")

    with col2:
        st.info("⚖️ **Legal Rules**\n\nExplore the 1976 Bar Councils Rules.")


# ---------------- CHAT HISTORY ----------------

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

        if message.get("sources"):

            with st.expander("📚 View Retrieved Legal Sources"):

                for index, source in enumerate(message["sources"], 1):

                    st.markdown(
                        f"**[{index}] {source['source']} — Page {source['page']}**"
                    )

                    st.write(source["text"])
                    st.divider()


# ---------------- USER INPUT ----------------

question = st.chat_input(
    "💬 Ask your legal question here..."
)


# ---------------- PROCESS QUESTION ----------------

if question:

    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):

        try:

            with st.spinner("⚖️ Searching legal documents..."):

                assistant = PakistanLawRAG()

                answer, passages = assistant.ask(
                    question,
                    top_k=TOP_K
                )

            st.markdown(answer)

            with st.expander("📚 View Retrieved Legal Sources"):

                for index, source in enumerate(passages, 1):

                    st.markdown(
                        f"**[{index}] {source['source']} — Page {source['page']}**"
                    )

                    st.write(source["text"])
                    st.divider()

            st.session_state.messages.append({
                "role": "assistant",
                "content": answer,
                "sources": passages
            })

        except Exception as error:

            error_message = f"Something went wrong: {error}"

            st.error(error_message)

            st.info(
                "Please check your Groq API key, installed libraries, "
                "and whether you have run python ingest.py."
            )

            st.session_state.messages.append({
                "role": "assistant",
                "content": error_message
            })


# ---------------- FOOTER ----------------

st.markdown("""
<div class="footer">
    ⚖️ PakLaw AI | Built with Python, Streamlit, ChromaDB & Groq
    <br>
    AI-generated legal information should be verified against official law.
</div>
""", unsafe_allow_html=True)
