import streamlit as st

from chatbot import generate_answer
from rag_pipeline import (
    build_faiss_index,
    extract_text_from_pdf,
    make_chunks,
    retrieve_relevant_context,
)


st.set_page_config(
    page_title="AI Support Assistant",
    page_icon="logo.png",
    layout="wide"
)

st.image("logo.png", width=90)

st.markdown(
    """
    <style>
    .stApp {
        background: linear-gradient(135deg, #050611, #140a22, #241034);
        color: white;
    }

    .hero {
        padding: 48px;
        border-radius: 28px;
        background: linear-gradient(135deg, rgba(255,255,255,0.09), rgba(255,255,255,0.03));
        border: 1px solid rgba(255,255,255,0.15);
        box-shadow: 0 20px 60px rgba(0,0,0,0.35);
        margin: 35px 0 30px 0;
    }

    .badge {
        display: inline-block;
        padding: 10px 22px;
        border-radius: 999px;
        background: linear-gradient(90deg, #ff4fd8, #7c5cff);
        color: white;
        font-weight: 700;
        margin-bottom: 22px;
    }

    .hero h1 {
        font-size: 58px;
        font-weight: 850;
        margin-bottom: 18px;
    }

    .hero p {
        font-size: 20px;
        color: #d8d4e8;
        line-height: 1.7;
    }

    .chat-card {
        padding: 18px 20px;
        border-radius: 18px;
        margin-bottom: 16px;
        border: 1px solid rgba(255,255,255,0.1);
    }

    .user-card {
        background: rgba(124, 92, 255, 0.25);
    }

    .assistant-card {
        background: rgba(255,255,255,0.08);
    }

    section[data-testid="stSidebar"] {
        background: #0d0d18;
    }
    </style>
    """,
    unsafe_allow_html=True
)


st.markdown(
    """
    <div class="hero">
        <div class="badge">RAG Customer Support System</div>
        <h1>AI Support Assistant</h1>
        <p>
            A smart LLM-powered chatbot that retrieves information from support documents,
            understands user intent, remembers conversation context, resolves common issues,
            and escalates complex queries.
        </p>
    </div>
    """,
    unsafe_allow_html=True
)


if "messages" not in st.session_state:
    st.session_state.messages = []

if "chunks" not in st.session_state:
    st.session_state.chunks = []

if "index" not in st.session_state:
    st.session_state.index = None


with st.sidebar:
    st.title("Knowledge Base")

    uploaded_file = st.file_uploader(
        "Upload a support document",
        type=["pdf"]
    )

    if uploaded_file:
        with st.spinner("Reading document and building RAG knowledge base..."):
            text = extract_text_from_pdf(uploaded_file)
            chunks = make_chunks(text)
            index = build_faiss_index(chunks)

            st.session_state.chunks = chunks
            st.session_state.index = index

        st.success("Knowledge base is ready.")

    st.markdown("---")
    st.caption("Upload a PDF like refund policy, product manual, FAQ document, or troubleshooting guide.")


for message in st.session_state.messages:
    role = message["role"]
    content = message["content"]

    css_class = "user-card" if role == "user" else "assistant-card"
    title = "You" if role == "user" else "Assistant"

    st.markdown(
        f"""
        <div class="chat-card {css_class}">
            <b>{title}</b><br><br>
            {content}
        </div>
        """,
        unsafe_allow_html=True
    )


user_question = st.chat_input("Ask your support question...")

if user_question:
    st.session_state.messages.append(
        {
            "role": "user",
            "content": user_question
        }
    )

    if st.session_state.index is None:
        answer = "Please upload a support document first so I can retrieve information before answering."
    else:
        with st.spinner("Retrieving context and generating answer..."):
            context = retrieve_relevant_context(
                user_question,
                st.session_state.chunks,
                st.session_state.index
            )

            api_key = st.secrets.get("GROQ_API_KEY", None)

            answer = generate_answer(
                user_question,
                context,
                api_key=api_key
            )

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer
        }
    )

    st.rerun()