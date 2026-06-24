import os

import streamlit as st
from PIL import Image

from config import DATA_DIR, TOP_K
from utils.agent_router import coordinator, get_llm
from utils.chunker import chunk_documents
from utils.image_analyzer import analyze_image
from utils.loader import load_pdf
from utils.retriever import (
    build_vector_store,
    load_vector_store,
    vector_store_exists,
)

st.set_page_config(
    page_title="Multi-RAG + Image Analyzer",
    page_icon="📚",
    layout="wide",
)

# Create required folders
os.makedirs(DATA_DIR, exist_ok=True)

# ---------------- Sidebar ----------------

st.sidebar.header("⚙ Settings")

_language = st.sidebar.selectbox(
    "Language",
    ["English", "Telugu"],
)

top_k = st.sidebar.slider("Top K chunks", 1, 10, TOP_K)

validate_answers = st.sidebar.checkbox(
    "Enable Validation",
    value=False,
)

st.sidebar.divider()

if vector_store_exists():
    st.sidebar.success("Vector Store Ready ✅")
else:
    st.sidebar.warning("No Vector Store Found ⚠️")

# ---------------- Main ----------------

st.title("📚 Multi-RAG + Image Analyzer (Ollama)")

tab1, tab2 = st.tabs(
    ["📥 Index PDF", "💬 Chat & Image Analysis"],
)

# ==================================================
# TAB 1 - PDF INDEXING
# ==================================================

with tab1:
    uploaded_pdf = st.file_uploader(
        "Upload PDF",
        type=["pdf"],
    )

    if uploaded_pdf:
        file_path = os.path.join(
            DATA_DIR,
            uploaded_pdf.name,
        )

        with open(file_path, "wb") as f:
            f.write(uploaded_pdf.getbuffer())

        st.success("PDF Uploaded Successfully")

        if st.button("Build Index"):
            with st.spinner("Building Vector Store..."):
                pages = load_pdf(file_path)
                chunks = chunk_documents(pages)
                build_vector_store(chunks)

            st.success("Index Built Successfully ✅")

# ==================================================
# TAB 2 - IMAGE ANALYZER + CHAT
# ==================================================

with tab2:
    st.subheader("🖼 Image Analyzer")

    uploaded_image = st.file_uploader(
        "Upload Image",
        type=["jpg", "jpeg", "png"],
    )

    if uploaded_image:
        image = Image.open(uploaded_image)

        st.image(
            image,
            caption="Uploaded Image",
            use_container_width=True,
        )

        image_path = os.path.join(
            DATA_DIR,
            uploaded_image.name,
        )

        with open(image_path, "wb") as f:
            f.write(uploaded_image.getbuffer())

        if st.button("Analyze Image"):
            try:
                with st.spinner("Analyzing Image..."):
                    result = analyze_image(image_path)

                st.success("Analysis Complete ✅")
                st.write(result)

            except Exception as e:
                st.error(f"Error: {e}")

    st.divider()

    # ==========================================
    # DOCUMENT CHAT
    # ==========================================

    st.subheader("💬 Document Chat")

    if not vector_store_exists():
        st.info("Upload and index a PDF first.")

    else:
        if "history" not in st.session_state:
            st.session_state.history = []

        query = st.chat_input(
            "Ask a question about your document...",
        )

        if query:
            try:
                vectordb = load_vector_store()
                llm = get_llm("Ollama")

                result = coordinator(
                    vectordb,
                    llm,
                    query,
                    k=top_k,
                    validate=validate_answers,
                )

                st.session_state.history.append(
                    (query, result),
                )

            except Exception as e:
                st.error(f"Error: {e}")

        for q, result in reversed(st.session_state.history):
            with st.chat_message("user"):
                st.write(q)

            with st.chat_message("assistant"):
                st.write(result["answer"])

                if result.get("validation"):
                    st.caption(result["validation"])

                with st.expander("Sources"):
                    for source in result["sources"]:
                        st.write(
                            f"Page {source['page']}",
                        )
                        st.write(source["snippet"])
                        st.divider()
