import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq  

load_dotenv()

def get_groq_llm():
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise ValueError("GROQ_API_KEY not found in environment variables.")
    
    return ChatGroq(model="llama3-70b-8192", api_key=api_key)
