from prompts.prompt_templates import build_prompt

def build_rag_pipeline(llm, vectordb):
    """
    Sets up the retrieval and generation pipeline.
    """
    retriever = vectordb.as_retriever(search_type="similarity", k=3)

    def custom_query_fn(question: str):
        
        docs = retriever.invoke(question)
        
        
        context = "\n\n".join(doc.page_content for doc in docs)
        
        
        prompt = build_prompt(context, question)
        
        
        response = llm.invoke([{"role": "user", "content": prompt}])
        
        return response.content

    return custom_query_fn
