from langchain_community.document_loaders import PyPDFLoader, Docx2txtLoader, TextLoader 
from langchain_text_splitters import RecursiveCharacterTextSplitter
def load_document(file_path: str): 
    """Load a document (PDF, DOCX, or TXT) and return a list of text chunks.""" 
    if file_path.lower().endswith(".pdf"): 
        loader = PyPDFLoader(file_path) 
    elif file_path.lower().endswith(".docx"): 
        loader = Docx2txtLoader(file_path) 
    elif file_path.lower().endswith(".txt"): 
        loader = TextLoader(file_path) 
    else: 
        raise ValueError("Unsupported file type. Use PDF, DOCX, or TXT.") 
    
    documents = loader.load() 
    splitter = RecursiveCharacterTextSplitter( 
        chunk_size=1500, 
        chunk_overlap=200 
    ) 
    return splitter.split_documents(documents)
