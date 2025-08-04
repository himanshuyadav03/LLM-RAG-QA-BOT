from loaders.data_loader import load_documents
from vectorstore.vectorizer import embed_and_store
from rag.rag_pipeline import build_rag_pipeline
from prompts.prompt_templates import build_prompt
from llms.groq_llm import get_groq_llm  

def main():
    # Set file paths to load
    files = ["data/DL.docx", "data/ML.docx"]
    
    print("Loading and chunking documents...")
    chunks = load_documents(files)  

    print("Embedding and storing chunks...")
    vectordb = embed_and_store(chunks)

    print("Configuring the LLM...")
    llm = get_groq_llm()

    print("Building the RAG pipeline...")
    rag_pipeline = build_rag_pipeline(llm, vectordb)

    print("\nSystem is ready. Type your question below!")
    while True:
        query = input("\nAsk a question (or type 'exit'): ")
        if query.lower() == 'exit':
            break
        answer = rag_pipeline(query)
        print("\nAnswer:", answer)

if __name__ == "__main__":
    main()
