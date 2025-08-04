
from fastembed import TextEmbedding
from langchain_community.vectorstores import FAISS
from langchain.embeddings.base import Embeddings

class FastEmbedWrapper(Embeddings):
    def __init__(self, model_name="BAAI/bge-base-en"):  
        self.embedder = TextEmbedding(model_name=model_name)

    def embed_documents(self, texts):
        return list(self.embedder.embed(texts))

    def embed_query(self, text):
        
        return list(self.embedder.embed([text]))[0]

def embed_and_store(docs):
    """
    after chunking
    create embeddings using FastEmbed and store the embeddings in FAISS vector database.
    """
    embeddings = FastEmbedWrapper()
    vectordb = FAISS.from_documents(docs, embeddings)
    return vectordb
