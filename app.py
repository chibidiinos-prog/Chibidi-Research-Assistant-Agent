import streamlit as st
from document_tools import load_document
from agent import ask_research_agent

st.set_page_config(page_title="Research Assistant", layout="wide")

st.title("📘 Research Assistant AI Agent")

# Sidebar menu
st.sidebar.title("🔍 Choose an Action")
mode = st.sidebar.radio(
    "Select what you want to do:",
    ("Ask a Research Question", "Upload a PDF for Summarization")
)

# ---------------------------------------------------------
# MODE 1: Ask a Research Question
# ---------------------------------------------------------
if mode == "Ask a Research Question":
    st.subheader("💬 Ask a Research Question")

    user_question = st.text_input("Type your question here:")

    if st.button("Get Answer"):
        if user_question.strip() == "":
            st.warning("Please enter a question.")
        else:
            with st.spinner("Thinking..."):
                answer = ask_research_agent(user_question)
            st.subheader("🧠 Answer")
            st.write(answer)

# ---------------------------------------------------------
# MODE 2: Upload PDF for Summarization
# ---------------------------------------------------------
elif mode == "Upload a PDF for Summarization":
    st.subheader("📄 Upload a Document for Summarization")

    uploaded_file = st.file_uploader(
        "Upload a PDF, DOCX, or TXT file",
        type=["pdf", "docx", "txt"]
    )

    if uploaded_file is not None:
        # Save uploaded file temporarily
        temp_path = f"temp_{uploaded_file.name}"
        with open(temp_path, "wb") as f:
            f.write(uploaded_file.read())

        st.info("Processing document...")

        # Load and summarize
        chunks = load_document(temp_path)

        summaries = []
        for chunk in chunks:
            response = ask_research_agent(
                f"Summarize the following text:\n\n{chunk.page_content}"
            )
            summaries.append(response)

        final_summary = ask_research_agent(
            "Combine the following summaries into a single, coherent summary:\n\n"
            + "\n\n".join(summaries)
        )

        st.subheader("📝 Summary")
        st.write(final_summary)

        # Download button
        st.download_button(
            label="Download Summary",
            data=final_summary,
            file_name="summary.txt",
            mime="text/plain"
        )
