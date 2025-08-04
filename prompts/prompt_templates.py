# prompt.py
def build_prompt(context: str, question: str) -> str:
    """
    Constructs the prompt for the LLM based on the retrieved context and user query.
    """
    return f"""You are an intelligent assistant that provides accurate and concise answers based on the given documents.
    
Context:
{context}

Question:
{question}

Answer:"""

