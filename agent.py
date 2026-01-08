import os 
from dotenv import load_dotenv 
from langchain_openai import ChatOpenAI 
from langchain_core.prompts import ChatPromptTemplate
from document_tools import load_document
# Load API key 
load_dotenv() 
# Initialize the model 
model = ChatOpenAI( 
model=os.getenv("MODEL_NAME"), 
api_key=os.getenv("OPENAI_API_KEY"), 
temperature=0.2 
) 
# Create a reusable prompt template 
prompt = ChatPromptTemplate.from_messages([ 
("system", 
"You are a highly skilled research assistant. " 
"Your job is to help the user analyze academic topics, summarize papers, " "explain concepts clearly, and provide citations when appropriate."), ("user", "{question}") 
]) 
def ask_research_agent(question: str): 
    """Send a question to the research assistant agent.""" 
    chain = prompt | model 
    response = chain.invoke({"question": question}) 
    return response.content 


def summarize_document(file_path: str): 
    """Load a document and summarize it using the research assistant model.""" 
    
    chunks = load_document(file_path) 
    summaries = [] 
    for chunk in chunks: 
        response = ask_research_agent( 
            f"Summarize the following text:\n\n{chunk.page_content}" 
        ) 
        summaries.append(response) # Combine chunk summaries into a final summary 
    final_summary = ask_research_agent( 
        "Combine the following summaries into a single, coherent summary:\n\n" 
        + "\n\n".join(summaries) 
    ) 
    return final_summary


def save_summary_to_file(summary: str, output_path: str):
    """Save the summary to a text file"""
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(summary)


if __name__ == "__main__": 
 print("=== Research Assistant Agent ===") 
 while True: 
    print("\nOptions:") 
    print("1. Ask a research question") 
    print("2. Summarize a document") 
    print("3. Exit") 

    choice = input("\nChoose an option: ") 
    if choice == "1": 
        user_input = input("\nEnter your question: ") 
        answer = ask_research_agent(user_input) 
        print("\n--- Agent Response ---") 
        print(answer) 
    elif choice == "2":
        file_path = input("\nEnter the path to your document: ")
        summary = summarize_document(file_path)
        print("\n--- Document Summary ---")
        print(summary)
        save_choice = input("\nSave summary to a text file? (yes/no): ").lower()
        if save_choice == "yes":
            output_path = input("Enter output filename (e.g., summary.txt): ")
            save_summary_to_file(summary, output_path)
            print(f"Summary saved to {output_path}")

    elif choice == "3": 
        print("Goodbye.") 
        break 
    else: 
        print("Invalid choice. Try again.")

#if __name__ == "__main__": 
  #  print("=== Research Assistant Agent ===") 
  #  while True: 
  #      user_input = input("\nAsk a research question (or type 'exit'): ") 
  #      if user_input.lower() == "exit": 
  #          print("Goodbye.") 
  #          break 
  #      answer = ask_research_agent(user_input) 
   #     print("\n--- Agent Response ---") 
  #      print(answer)
