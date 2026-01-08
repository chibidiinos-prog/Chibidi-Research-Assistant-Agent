# 📘 Research Assistant AI Agent

The **Research Assistant AI Agent** is an intelligent tool designed to streamline research, document analysis, and information retrieval. It provides a clean and intuitive **Streamlit web interface** where users can:

- Ask natural‑language research questions  
- Upload PDF, DOCX, or TXT files for automated summarization  
- Download the summarized text instantly  

This project demonstrates practical applications of agentic AI, document parsing, and workflow automation — making it useful for students, researchers, analysts, and anyone working with large volumes of information.

-----------------------------------------------------------

## ✨ Features

### 🔍 Ask Research Questions
Type any question into the Streamlit interface and receive an AI‑generated answer powered by a Large Language Model (LLM).

### 📄 Upload Documents for Summarization
Upload **PDF**, **DOCX**, or **TXT** files. The agent automatically:
- Extracts text  
- Splits the content into manageable chunks  
- Summarizes each chunk  
- Combines them into a clean, coherent final summary  

### 💾 Download Summaries
After summarization, users can download the final summary as a `.txt` file.

### 🧭 Sidebar Navigation
A simple sidebar lets users choose between:
- **Ask a Research Question**
- **Upload a Document for Summarization**

---

## 🧠 How It Works

1. **User selects a mode** from the sidebar.  
2. **For Q&A:**  
   - The question is sent to the AI agent.  
   - The model generates a clear, helpful answer.  

3. **For Document Summarization:**  
   - The uploaded file is processed using PDF/DOCX/TXT loaders.  
   - Text is chunked and summarized using the LLM.  
   - Summaries are merged into a final output.  

4. **Output is displayed** in the Streamlit UI and can be downloaded.

---

## 🛠️ Tech Stack

- **Python**
- **Streamlit** (UI)
- **LangChain** (agent logic)
- **OpenAI API** (LLM responses)
- **PyPDF2 / pdfplumber** (PDF parsing)
- **docx2txt** (DOCX parsing)
- **tiktoken** (token management)
- **python-dotenv** (environment variables)

------------------------------------------------

## 📦 Installation

Clone the repository:
''bash
git clone https://github.com/chibidiinos-prog/Chibidi-Research-Assistant-Agent
cd C:\Users\User\Documents\BUAN6333\Agentic AI\Research Assistant

## Install dependencies:
pip install -r requirements.txt

## Create a .env file in the project root:
OPENAI_API_KEY=your_api_key_here

## Run the Streamlit app:
streamlit run app.py


📄** Usage**
🔍 **Ask a Research Question**
Open the app in your browser.

Select Ask a Research Question from the sidebar.

Type your question and click Get Answer.

**📄 Summarize a Document**
-Select Upload a PDF for Summarization from the sidebar.
-Upload a PDF, DOCX, or TXT file.
-Wait for the agent to process the document.
-View the summary.
-Click Download Summary to save it.

**##🚀 Future Improvements**
-Support for additional file formats (HTML, EPUB, etc.)
-More advanced summarization models
-Citation extraction and reference generation
-Web deployment (Streamlit Cloud / Azure)
-Vector database integration for long‑term memory

👤** Author***
Inos Chibidi 
AI Enthusiast • Researcher • Developer

