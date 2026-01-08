import streamlit as st
from document_tools import load_document
from agent import ask_research_agent

st.title("📘 Research Assistant – PDF Summarizer")

uploaded_file = st.file_uploader("Upload a PDF, DOCX, or TXT file", type=["pdf", "docx", "txt"])

if uploaded_file is not None:
    # Save uploaded file temporarily
    temp_path = f"temp_{uploaded_file.name}"
    with open(temp_path, "wb") as f:
        f.write(uploaded_file.read())

    st.write("Processing document...")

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

    st.subheader("📄 Summary")
    st.write(final_summary)

    # Download button
    st.download_button(
        label="Download Summary",
        data=final_summary,
        file_name="summary.txt",
        mime="text/plain"
    )
