import os

import streamlit as st

from rag.loader import load_document
from rag.custom_splitter import split_qa_documents
from rag.embeddings import get_embedding_model
from rag.vectorstore import create_vectorstore
from rag.retriever import create_retriever
from rag.quiz_generator import generate_quiz

# -----------------------------------
# PAGE CONFIG
# -----------------------------------

st.set_page_config(
    page_title="QuizEase",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -----------------------------------
# CUSTOM CSS
# -----------------------------------

st.markdown("""
<style>

.main {
    padding-top: 1rem;
}

.block-container {
    padding-top: 2rem;
}

.quiz-card {
    background-color: #1e1e1e;
    padding: 20px;
    border-radius: 15px;
    margin-bottom: 20px;
    border: 1px solid #333;
}

.title {
    text-align: center;
    font-size: 42px;
    font-weight: bold;
    color: #4CAF50;
}

.subtitle {
    text-align: center;
    color: gray;
    margin-bottom: 30px;
}

</style>
""", unsafe_allow_html=True)

# -----------------------------------
# APP HEADER
# -----------------------------------

st.markdown(
    '<div class="title">🧠 QuizEase</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Generate AI quizzes from your notes instantly</div>',
    unsafe_allow_html=True
)

# -----------------------------------
# SIDEBAR
# -----------------------------------

st.sidebar.title("⚙️ Quiz Settings")

# -----------------------------------
# API KEY INPUT
# -----------------------------------

api_key = st.sidebar.text_input(
    "🔑 Enter Google Gemini API Key",
    type="password"
)

if api_key:
    os.environ["GOOGLE_API_KEY"] = api_key

uploaded_file = st.sidebar.file_uploader(
    "📁 Choose a file",
    type=["pdf", "txt", "docx"]
)

st.sidebar.caption("Supported formats: PDF, TXT, DOCX")


question_type = st.sidebar.selectbox(
    "Question Type",
    [
        "MCQ Only",
        "Numeric Only",
        "Mixed"
    ]
)

num_questions = st.sidebar.number_input(
    "Number of Questions",
    min_value=1,
    max_value=20,
    value=3
)

# -----------------------------------
# DEVELOPER MODE
# -----------------------------------

developer_mode = st.sidebar.checkbox(
    "🛠 Developer Mode"
)

# -----------------------------------
# API KEY VALIDATION
# -----------------------------------

if not api_key:

    st.warning(
        "⚠️ Please enter your Google API Key in the sidebar."
    )

    st.stop()

# -----------------------------------
# SESSION STATE
# -----------------------------------

if "generated_quiz" not in st.session_state:
    st.session_state.generated_quiz = None

if "retrieved_docs" not in st.session_state:
    st.session_state.retrieved_docs = None

if "chunks" not in st.session_state:
    st.session_state.chunks = None

# -----------------------------------
# FILE HANDLING
# -----------------------------------

if uploaded_file is not None:

    # Create uploads folder
    os.makedirs("uploads", exist_ok=True)

    # Save uploaded file
    file_path = os.path.join(
        "uploads",
        uploaded_file.name
    )

    with open(file_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    st.success(
        f"✅ File uploaded successfully: {uploaded_file.name}"
    )

    # -----------------------------------
    # LOAD DOCUMENT
    # -----------------------------------

    documents = load_document(file_path)

    # -----------------------------------
    # SPLIT DOCUMENTS
    # -----------------------------------

    chunks = split_qa_documents(documents)

    st.session_state.chunks = chunks

    # -----------------------------------
    # LOAD EMBEDDINGS
    # -----------------------------------

    embedding_model = get_embedding_model()

    # -----------------------------------
    # CREATE VECTORSTORE
    # -----------------------------------

    vectorstore = create_vectorstore(
        chunks,
        embedding_model
    )

    # -----------------------------------
    # CREATE RETRIEVER
    # -----------------------------------

    retriever = create_retriever(
        vectorstore
    )

    # -----------------------------------
    # QUERY + BUTTON
    # -----------------------------------

    col1, col2 = st.columns([4, 1])

    with col1:

        query = st.text_input(
            "Enter topic for quiz generation"
        )

    with col2:

        st.write("")

        generate_btn = st.button(
            "🚀 Generate",
            use_container_width=True
        )

    # -----------------------------------
    # GENERATE QUIZ
    # -----------------------------------

    if generate_btn:

        if not query.strip():

            st.warning(
                "Please enter a topic."
            )

        else:

            # -----------------------------------
            # RETRIEVE DOCUMENTS
            # -----------------------------------

            with st.spinner(
                "Retrieving relevant content..."
            ):

                retrieved_docs = retriever.invoke(
                    query
                )

                st.session_state.retrieved_docs = (
                    retrieved_docs
                )

                # -----------------------------------
                # DEBUG TERMINAL LOGS
                # -----------------------------------

                print("\n" + "="*80)
                print(f"USER QUERY: {query}")
                print("="*80)

                for i, doc in enumerate(
                    retrieved_docs
                ):

                    print(
                        f"\nRETRIEVED CHUNK {i+1}"
                    )

                    print("-"*80)

                    print(
                        doc.page_content[:1000]
                    )

                    print("-"*80)

            # -----------------------------------
            # GENERATE QUIZ
            # -----------------------------------

            with st.spinner(
                "Generating AI Quiz..."
            ):

                quiz = generate_quiz(
                    retrieved_docs,
                    num_questions,
                    question_type,
                    api_key
                )

                st.session_state.generated_quiz = (
                    quiz
                )

            st.success(
                "✅ Quiz Generated Successfully!"
            )

    # -----------------------------------
    # DEVELOPER MODE SECTION
    # -----------------------------------

    if developer_mode:

        st.divider()

        st.subheader(
            "🛠 Developer Information"
        )

        # -----------------------------------
        # DOCUMENT INFO
        # -----------------------------------

        with st.expander(
            "📄 Document Information"
        ):

            st.write(
                f"Total Sections: {len(documents)}"
            )

            st.write(
                f"Total Chunks: {len(chunks)}"
            )

        # -----------------------------------
        # SAMPLE CHUNK
        # -----------------------------------

        with st.expander(
            "🧩 Sample Chunk"
        ):

            st.text_area(
                label="Sample Chunk",
                value=chunks[0].page_content,
                height=250,
                label_visibility="collapsed"
            )

        # -----------------------------------
        # RETRIEVED CHUNKS
        # -----------------------------------

        if st.session_state.retrieved_docs:

            with st.expander(
                "📄 Retrieved Chunks"
            ):

                for i, doc in enumerate(
                    st.session_state.retrieved_docs
                ):

                    st.markdown(
                        f"### Chunk {i+1}"
                    )

                    st.text_area(
                        label=f"Retrieved Chunk {i+1}",
                        value=doc.page_content,
                        height=250,
                        key=f"retrieved_chunk_{i}",
                        label_visibility="collapsed"
                    )

    # -----------------------------------
    # DISPLAY QUIZ
    # -----------------------------------

    if st.session_state.generated_quiz:

        st.divider()

        st.subheader("🧠 Generated Quiz")

        questions = (
            st.session_state.generated_quiz.split(
                "--------------------------------------------------"
            )
        )

        for index, question in enumerate(
            questions
        ):

            question = question.strip()

            if not question:
                continue

            st.markdown(
                f"""
                <div class="quiz-card">
                <h3>Question {index+1}</h3>
                </div>
                """,
                unsafe_allow_html=True
            )

            st.text_area(
                label=f"Question {index+1}",
                value=question,
                height=250,
                key=f"question_{index}",
                label_visibility="collapsed"
            )
